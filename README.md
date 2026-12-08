# Stringee Android SDK Samples

A collection of eight standalone Android Studio projects for exploring Stringee voice calls, video calls, conferencing, chat, push notifications, and widgets. Pick the sample closest to your integration; there is no root Gradle project.

## Choose a sample

| Sample | What to explore | Android SDK platform | Gradle | JDK |
| --- | --- | ---: | ---: | ---: |
| [One-to-one call](OneToOneCallSample/) | One-to-one calling in Java | 34 | 8.4 | 17 |
| [One-to-one call (Kotlin)](Kotlin-OneToOneCallSample/) | Kotlin call setup, permissions, and call state | 34 | 8.4 | 17 |
| [Video call](VideoCallSample/) | One-to-one video calling | 32 | 7.3.3 | 11 |
| [Video conference](VideoConferenceSample/) | Conference room flow | 34 | 8.2 | 17 |
| [Chat](ChatSample/) | Messaging with the Stringee SDK | 34 | 8.2 | 17 |
| [Call push notifications](CallPushNotificationSample/) | Incoming-call push handling | 32 | 7.3.3 | 11 |
| [Widgets](WidgetSample/) | Stringee widget integration | 33 | 7.4 | 11 |
| [Softphone](Softphone/) | Historical softphone reference | 27 | 5.4.1 | 8 |

## Build and try a sample

1. Install the Android SDK platform listed above. Open the **sample directory** in Android Studio and set its Gradle JDK to the version in the table.
2. From that directory, assemble its debug APK:

   ```sh
   bash ./gradlew :app:assembleDebug
   ```

3. For live calls or chat, use your own Stringee test project and short-lived tokens issued by a test backend. For push examples, configure the matching Firebase Android app. Keep service credentials out of source control.

## Offline preflight

Run `python3 scripts/check_samples.py` to inspect all eight wrapper files; use `--sample ChatSample --sdk-root /path/to/android-sdk` to also check a sample’s SDK platform. This checks local metadata and path availability, not a Gradle download or an APK build.

```sh
python3 -m unittest discover -s scripts -v
```

## Scope

The seven non-legacy wrappers pin their Gradle distribution checksums. The bundled Stringee libraries remain at their checked-in versions. Softphone still references JCenter and may not resolve its original dependencies. Wrapper script checks do not establish that Android builds or live calls, chat, and push delivery work today. Use an authorized test project and device to verify those flows.

Stringee owns its SDK and service; these projects are integration examples, not production authentication guidance.
