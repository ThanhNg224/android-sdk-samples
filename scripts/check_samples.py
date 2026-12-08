"""Check Android sample wrapper metadata and optional SDK paths without a network."""
import argparse
import re
from pathlib import Path

PLATFORMS = {
    "CallPushNotificationSample": 32,
    "ChatSample": 34,
    "Kotlin-OneToOneCallSample": 34,
    "OneToOneCallSample": 34,
    "VideoCallSample": 32,
    "VideoConferenceSample": 34,
    "WidgetSample": 33,
    "Softphone": 27,
}
LEGACY = "Softphone"


def wrapper_properties(path):
    values = {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith(("#", "!")):
            continue
        key, separator, value = line.partition("=")
        if separator:
            key = key.strip()
            if key in ("distributionUrl", "distributionSha256Sum") and key in values:
                raise ValueError(f"duplicate {key}")
            values[key] = value.strip().replace(r"\:", ":")
    return values


def check_sample(root, name, sdk_root=None):
    sample = root / name
    if not (sample / "gradlew").is_file():
        raise ValueError("gradlew is missing")
    metadata = wrapper_properties(sample / "gradle/wrapper/gradle-wrapper.properties")
    match = re.fullmatch(
        r"https://services\.gradle\.org/distributions/gradle-([\d.]+)-(bin|all)\.zip",
        metadata.get("distributionUrl", ""),
    )
    if not match:
        raise ValueError("expected an official HTTPS Gradle distribution")
    digest = metadata.get("distributionSha256Sum")
    if (digest is not None or name != LEGACY) and not re.fullmatch(r"[0-9a-fA-F]{64}", digest or ""):
        raise ValueError("expected a 64-character Gradle distribution SHA-256")
    if sdk_root is not None and not (sdk_root / f"platforms/android-{PLATFORMS[name]}/android.jar").is_file():
        raise ValueError(f"Android SDK platform {PLATFORMS[name]} is missing")
    return match.group(1), digest is not None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sample", choices=PLATFORMS, help="Check one sample instead of all eight")
    parser.add_argument("--sdk-root", type=Path, help="Also verify the expected platform android.jar")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    failed = False
    for name in [args.sample] if args.sample else PLATFORMS:
        try:
            gradle, pinned = check_sample(root, name, args.sdk_root)
        except (OSError, ValueError) as error:
            print(f"FAIL {name}: {error}")
            failed = True
            continue
        note = "checksum present" if pinned else "legacy: checksum not pinned"
        print(f"OK {name}: Gradle {gradle}; SDK {PLATFORMS[name]}; {note}")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
