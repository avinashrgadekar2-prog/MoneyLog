# MoneyLog — GitHub Actions Build v1

Native Android/Gradle project with GitHub Actions workflows for cloud APK builds.

The primary workflow is:
`.github/workflows/build-apk.yml`

A no-wrapper variant is also included:
`.github/workflows/build-apk-with-gradle.yml`

For the simplest first attempt, use the Gradle workflow if the repository does
not yet contain `gradle-wrapper.jar`.

App ID: `com.moneylog.app`
Version: `1.0.0`
