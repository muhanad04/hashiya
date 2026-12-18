# Mobile and desktop apps

**Open for:** choosing a native or cross-platform route, adapting interaction to platform conventions, or packaging a desktop application.

**Know first:** [Dependency fit](../topics/working-in-a-project.md#dependency-fit) · [Direction and localization](../topics/web-interfaces.md#direction-and-localization) · [Reversible rollouts](../topics/delivery-and-operations.md#reversible-rollouts).

**Agent:** Identify the target OS versions and required capabilities before choosing a stack. Prototype the hardest platform integration, not just a home screen. Test permissions, platform navigation, offline or resume behavior where relevant, and at least one real device before shipping.

## Platform conventions

| Open | Reach for it when |
| --- | --- |
| [SwiftUI](https://developer.apple.com/documentation/swiftui/) | Building for Apple platforms with platform-native views and navigation. |
| [Android: Guide to app architecture](https://developer.android.com/topic/architecture) | Deciding Android state ownership, lifecycle-aware boundaries, and data flow. |
| [Jetpack Compose](https://developer.android.com/compose) | Building native declarative Android UI; check adaptive layout guidance too. |
| [Android app quality](https://developer.android.com/quality) | Checking Android quality expectations across devices and form factors. |
| [Windows app design](https://learn.microsoft.com/en-us/windows/apps/design/) | Checking Windows navigation, input, sizing, and Fluent conventions. |
| [GNOME Human Interface Guidelines](https://developer.gnome.org/hig/) | Designing a desktop app for GNOME conventions rather than importing web patterns. |

## Cross-platform and packaging

| Open | Reach for it when |
| --- | --- |
| [Expo](https://docs.expo.dev/) | Starting or shipping a React Native app; confirm unsupported native modules early. |
| [React Native](https://reactnative.dev/docs/getting-started) | Using React to target native mobile views and integrating platform behavior. |
| [Flutter](https://docs.flutter.dev/) | Choosing Dart and a shared UI renderer; validate plugin and native integration needs. |
| [Tauri](https://v2.tauri.app/) | Packaging a web UI with system webviews; check per-platform differences and capabilities. |
| [Electron](https://www.electronjs.org/docs/latest/) | Packaging a web UI with a bundled Chromium runtime; budget distribution size and constrain IPC. |
| [App Store Review Guidelines](https://developer.apple.com/app-store/review/guidelines/) | Checking Apple distribution rules before building a feature that may need review. |
| [Google Play policy center](https://play.google/developer-content-policy/) | Checking Android distribution and disclosure requirements before release. |
