import tempfile
import unittest
from pathlib import Path

from check_samples import check_sample


class SampleChecks(unittest.TestCase):
    def fixture(self, root, sample, digest="a" * 64):
        path = root / sample / "gradle" / "wrapper" / "gradle-wrapper.properties"
        path.parent.mkdir(parents=True)
        (root / sample / "gradlew").touch()
        url = r"distributionUrl=https\://services.gradle.org/distributions/gradle-8.4-bin.zip"
        checksum = "" if digest is None else f"\ndistributionSha256Sum={digest}"
        path.write_text(url + checksum)

    def test_valid_sample_and_optional_android_jar(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.fixture(root, "ChatSample")
            self.assertEqual(check_sample(root, "ChatSample"), ("8.4", True))
            with self.assertRaisesRegex(ValueError, "platform 34"):
                check_sample(root, "ChatSample", root / "sdk")
            platform = root / "sdk/platforms/android-34"
            platform.mkdir(parents=True)
            (platform / "android.jar").touch()
            self.assertEqual(check_sample(root, "ChatSample", root / "sdk"), ("8.4", True))

    def test_regular_sample_requires_a_valid_digest(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.fixture(root, "WidgetSample", "not-a-hash")
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                check_sample(root, "WidgetSample")

    def test_historical_softphone_is_explicitly_exempt(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.fixture(root, "Softphone", None)
            self.assertEqual(check_sample(root, "Softphone"), ("8.4", False))


if __name__ == "__main__":
    unittest.main()
