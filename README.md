# Stringee Android SDK Samples

Independent Android Studio projects demonstrating the Stringee Android SDK. Open the sample directory, not the repository root.

| Sample | Android compile SDK | Gradle | Gradle JDK |
| --- | ---: | --- | --- |
| `CallPushNotificationSample` | 32 | 7.3.3 | 11 |
| `ChatSample` | 34 | 8.2 | 17 |
| `Kotlin-OneToOneCallSample` | 34 | 8.4 | 17 |
| `OneToOneCallSample` | 34 | 8.4 | 17 |
| `Softphone` | 27 | 5.4.1 | 8 |
| `VideoCallSample` | 32 | 7.3.3 | 11 |
| `VideoConferenceSample` | 34 | 8.2 | 17 |
| `WidgetSample` | 33 | 7.4 | 11 |

Install the corresponding Android SDK platform and set Android Studio's Gradle JDK. From the sample directory, run `bash ./gradlew :app:assembleDebug`.

The seven non-legacy wrappers verify downloads against Gradle's published distribution checksums. `Softphone` is historical and still references JCenter; a clean build depends on whether its original dependencies can be resolved. This maintenance does not upgrade bundled vendor libraries.

Use your own Stringee test project and short-lived access tokens from a test backend for calls or chat. Push examples also require the matching Firebase app configuration. Don't commit service credentials or use the samples as production authentication.
