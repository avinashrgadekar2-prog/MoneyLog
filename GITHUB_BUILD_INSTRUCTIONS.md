# MoneyLog — GitHub Actions APK Build

## Important
The GitHub workflow is included, but this ZIP does not contain the binary
Gradle wrapper JAR because this environment cannot run Gradle to generate it.

Before running the workflow, either:
- generate the standard Gradle wrapper (`gradle wrapper`) locally once, then
  commit `gradle/wrapper/gradle-wrapper.jar`, or
- use a GitHub repository action/environment that has a Gradle installation
  and change the workflow to run `gradle assembleDebug` instead of `./gradlew`.

## Recommended GitHub setup
1. Create a new GitHub repository.
2. Upload the contents of this ZIP (not the ZIP file itself).
3. Add the standard Gradle wrapper JAR if your repository does not have it.
4. Open Actions.
5. Select "Build MoneyLog APK".
6. Run workflow.
7. Download the `MoneyLog-debug-apk` artifact.

## Output
The artifact is:
`app/build/outputs/apk/debug/app-debug.apk`

This is a debug/test APK, not a Play Store release build.
