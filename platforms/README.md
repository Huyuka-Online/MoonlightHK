# Platform preparation and macOS engineering candidate

The separate `macos-integration` branch prepares Test 5 (0.5.8) for Intel and Apple Silicon. See [macOS engineering build](macos/ENGINEERING.md) for the separate Apple Silicon and Intel DMG/ZIP workflows, source provenance and prerequisites. This is an engineering candidate, not a public macOS release. Windows and Android releases are unchanged.

Windows x64 is the only distributed binary for 0.5.1 and 0.5.2. These experiments use fresh,
separate source trees and do not alter the Windows patch beyond its version.
The shared Qt base remains the pinned Moonlight Qt 6.2.0 revision. Android is
a separate native app, not a conversion of Qt.

| Platform | Preparation | Remaining |
| --- | --- | --- |
| macOS Intel + Apple Silicon | Pinned Qt source, independent bundle ID / executable; native ARM64 and Intel compile/deploy jobs uses upstream Qt 6.11.2 and v19 mac dependencies | Actual native compilation on both runner pools, native dependency notices, signing/notarization, device tests, DMG |
| SteamOS/Linux x86_64 | Independent executable, desktop identity, metadata, AppImage local wrapper around the pinned upstream recipe | Dependency toolchain, actual AppImage compile, VA-API, Gaming Mode, Wayland/XWayland and package review |
| Windows x86 | Read-only toolchain/PE-library architecture probe | Custom x86 Qt and complete native dependency build (upstream Qt 6.12/prebuilts do not provide x86), renderer/decoder port, tests |
| Android | Pinned native source, independent app ID/labels/version, experimental Apollo virtual display and non-root debug build path | Engineering CI build, APK signing/release, native touch behavior, host compatibility, dependency/license review and devices |

## Local source preparation

From the project root, using Python 3 and Git with network access:
```sh
python3 platforms/prepare.py macos --output ../MoonlightHK-mac
python3 platforms/prepare.py linux --output ../MoonlightHK-linux
python3 platforms/prepare.py android --output ../MoonlightHK-android
```
Each command refuses to overwrite an existing destination and obtains the exact
upstream commit and recursive submodules. For mac/Linux, it applies the
authoritative desktop patch and the platform-only identity overlay.

## macOS

Install Xcode 26 and Qt **6.11.2** (desktop macOS; Universal). From the project root run `bash platforms/macos/package-engineering.sh ../MoonlightHK-mac ../MoonlightHK-mac-artifacts`. The matrix submits independent native ARM64 and Intel x64 jobs to different runner labels, with fail-fast disabled. Each creates its own DMG/ZIP and matching application source, checks the single-architecture main executable and selected runtime Mach-O slices, minimum deployment versions, linkage paths, ad hoc signatures, mounted/extracted packages and SHA-256. A cancelled job before runner execution does not establish a compilation error. No Apple Developer ID or notarization credentials are configured. Device verification and full dependency redistribution audit remain before public release.

## SteamOS/Linux

Start with the pinned upstream [AppImage recipe](https://github.com/moonlight-stream/moonlight-qt/blob/de2467e433821664cdd2224aad8c89a625be1ad9/.github/workflows/build-appimage.yml)
and its dependency versions (SDL3 3.4.18, sdl2-compat 2.32.74, SDL_ttf pinned,
libva 2.24.1, libplacebo pinned, dav1d 1.5.4 and FFmpeg n9.0.2).
Use a clean x86_64 build machine/container with Qt 6 development tools and
linuxdeploy/plugins, not SteamOS's immutable host OS. The dependency setup
from upstream requires review; do not install arbitrary keys or unsigned
packages on the Deck. With dependencies available, run
`bash platforms/linux/build-local.sh ../MoonlightHK-linux`.
The AppImage recipe intentionally disables native Wayland and DRM support for
bundling compatibility and uses XWayland where applicable. Native Wayland and
Flatpak are separate later targets. No system tweaks are required on SteamOS.

## Windows x86

Qt 6.12 official Windows architectures are x86-64 and ARM64/ARM64EC, not
32-bit x86: https://doc.qt.io/qt-6.12/windows.html .
The pinned dependency package likewise has x64 and ARM64, not x86.
Run `platforms/windows-x86/Test-Toolchain.ps1 -QtRoot <x86-qt> -DependencyRoot <x86-deps>`
from an x86 Visual Studio native tools shell when a custom toolchain exists.
Then extend upstream qmake x86 lib/include selection, AntiHooking, decoder
linkage, installer architecture, and separate asset names before enabling CI.
Do not relabel the x64 executable as x86. Prefer a current supported source
toolchain if feasible; older Qt creates compatibility/security maintenance costs.

## Android

Base: [Moonlight Android](https://github.com/moonlight-stream/moonlight-android/tree/ac389578b6f2bfca107f21e6756355f48f56d81b).
Reference: [Artemis Android](https://github.com/ClassicOldSong/moonlight-android/tree/c5cf27f4dc822db0e863c4691e7a70c74bea977a).
Root build.gradle pins AGP 9.5.3; wrapper Gradle 9.9.4; Android compileSdk
37 (SDK package platforms;android-37.0), targetSdk 36, minSdk 21, NDK 30.0.16248370, Java 17 source target; upstream CI uses JDK 25. Confirm installed SDK/NDK tools. Upstream v4 native
dependency archive is verified by its SHA-256 in app/build.gradle.
Run `./gradlew :app:assembleNonRootDebug` from the prepared Android checkout
when the matching toolchain is available. Debug APK is for local/device testing only; see [test bundle](android/ENGINEERING-ARTIFACT.md).
The source overlay now adds an opt-in Apollo virtual-display preference (Korean/English) and sends virtualDisplay=1 only on non-NVIDIA new launches. See [Artemis review and test plan](android/ARTEMIS_REVIEW.md).
Retain the upstream Java namespace and JNI symbols; application IDs are
independent (debug suffix .debug; release suffix .unofficial). Stable signing
and package identity must be confirmed before the first public APK.

Test 1 adds default-off native touch and Qualcomm/MediaTek decoder options
in the second Android overlay, plus startup notification. Native touch routes
one full gesture to the host when supported, preserves legacy fallback and
cancels active native touches on focus loss. Three-finger keyboard gesture is
legacy-only while native touch is active. Decoder attempts are optional and
fall back to the original configure sequence on failure. Real-device tests
remain required. See [feature matrix](../docs/FEATURE_PORTS.md).

Retain Android's own GPL and third-party licenses; corresponding Android
source and dependency notices must accompany any future APK release.
