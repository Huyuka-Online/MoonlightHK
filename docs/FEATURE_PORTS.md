# Three-source feature integration — Test 1

Reference snapshots: Moonlight Qt 6.2.0 (de2467e), Artemis Qt 0.6.7-dev
(afe2de7), original Artemis Android/Moonlight Noir (c5cf27f). Native Android
builds on Moonlight Android 12.2 (ac38957). Exact URLs appear in README.
Retain current streaming cores and existing host compatibility.

| Feature | Qt desktop (Windows x86/x64, macOS, SteamOS/Linux) | Native Android | State / verification |
|---|---|---|---|
| Apollo virtual display | Existing opt-in | Existing opt-in | Android previous APK built; verify host behavior |
| App UUID | Existing opt-in | Test 2 opt-in fresh paired app-list lookup | Strict canonical UUID; fallback numeric ID; never resume/GFE; test host |
| Clipboard | Existing opt-in plain text | Deferred | Android background clipboard restrictions and paired host permissions |
| Native touch / pen | Already upstream; Test 1 adds native-vs-mouse option | Test 1 opts into native finger forwarding; pen inherited | Test host unsupported fallback, cancel, focus loss, multitouch, trackpad/pen |
| Resolution scaling | Test 1 negotiates actual even dimensions 50–100% | Existing custom resolutions; separate scaling follow-up | Not independent host display scaling; do not send unverified scaleFactor |
| Qualcomm software fence | Not applicable to Qt decoders | Test 1 extra configure attempt, off by default | Test H.264/HEVC/AV1, 60/120 Hz; vendor may ignore options |
| MediaTek profile | Not applicable to Qt decoders | Test 1 conservative optional subset; retry baseline | Compare stability, video latency, thermals and frame loss |
| Startup updates | Test 1 restores normal GUI startup notification | Test 1 nonblocking startup notification with matching APK filter | Test 2 needed for end-to-end check; offline silent |
| Quick menu | Valuable Artemis Qt feature; deferred pending SDL lifecycle / focus integration | Existing ideas for in-stream controls | Do not introduce unsafe thread or overlay conflicts |
| Fractional refresh | Test 2 fractional host display request | Same | Apollo parse verified; Common C stream fps integer; full precision deferred |
| OTP pairing | Deferred; review host and authentication state machine | Deferred | Never bypass pairing, verify TLS and host behavior |
| Gesture shortcuts, pan/zoom, fit/fill, trackpad sensitivity | Adapt only meaningful desktop features; some upstream equivalents already exist | Test 2 per-axis virtual trackpad sensitivity; other modes deferred | Check local keyboard gestures and pointer cancellation |
| DeX, foldables, virtual buttons, controller-specific support | Platform-specific SDL input; don't port Java APIs | Deferred per-device | AYN Thor, Samsung and legacy Android real-device tests |
| MiDaS SBS 3D | Excluded until model redistribution and performance review | Excluded | Do not import model weights/prebuilt fork binaries |
| Server commands / host permissions | Deferred, protocol and consent review | Deferred | No automatic host commands |

## Startup check / channel

Test N is a GitHub prerelease with immutable test-N tag. Application numeric
version remains separate; test 1 is 0.5.3. Qt and Android test number both
equal release/test-build.txt. Increment both constants, number and version
for the next test. Test checker uses only non-draft prereleases with test-N
tags. Android also requires an uploaded Android APK. Test installations are
manual; stable installed x64 updater retains verified SHA-256 interactive
install. Normal GUI launch only on Qt, main screen on Android. No credentials
or silent downloads. Verify Test 2 notifications, existing stable updater
ignores prereleases, equal/older versions, offline, and CLI launch.

## Device validation

- Windows normal Sunshine and Apollo/Vibepollo; native touch toggle on/off,
  pen, absolute mouse, virtual trackpad; verify resolution 100% unchanged and
  75%/50% even sizes, codec negotiation, bitrate and UI focus/letterbox.
- Android default OFF parity; enable native touch and verify three or more
  touches, cancel by system gesture/focus loss, disconnect/reconnect. Native
  gestures do not invoke legacy three-finger keyboard. On unsupported host
  legacy mouse/trackpad retains keyboard gesture. Test non-touchpad controller,
  stylus and virtual gamepad. Test OEM OS and LineageOS (AYN Thor, Galaxy S10,
  Pixel 3 if compatible).
- Compare stock vs Qualcomm/MediaTek experimental options on same host/codec,
  network, resolution, bitrate and FPS. Record decode latency, frame pacing,
  drops and crash behavior; if configure fails, original retry loop runs.
  A successfully configured decoder might ignore keys or still misbehave.
  Disable feature and reconnect if needed; no guaranteed speedup.
- Windows x86 needs an actual x86 Qt/dependency toolchain; don't substitute x64.
  Linux/SteamOS requires Linux native compile plus AppImage packaging and
  desktop/Gaming Mode tests. macOS needs universal compile, signing and devices.

## Rust migration — committed next milestone

After feature integration and verification, start a real migration branch.
Keep this testable baseline intact. Define protocol/config/input/decoder
interfaces and parity tests, then progressively replace modules with Rust
using a narrowly scoped C ABI to existing Moonlight Common C and hardware
decoder backends; replace remaining transport only after interoperability
and performance parity. Use platform bindings for Win32, macOS, Linux/SteamOS
and Android, reuse native UI where advantageous, preserve settings migration,
pairing, keys, application identities, releases and GPL-compatible notices.
Rust is the target implementation, not an optional feasibility task. Avoid
a simultaneous all-at-once codec, protocol and UI rewrite; no existing
working build is retired without real-device confirmation.

## Test 2 staging

Test 2 source adds the next meaningful features while Test 1 runs. Do not update the integration branch until Test 1 has published or been explicitly superseded. Test UUID lookup with missing/invalid UUID, ordinary GFE, resume and expired pairing. Test fractional host display modes only with matching 60/120/240 nominal FPS and real Apollo; this is not full fractional RTSP stream pacing. Test trackpad 50/100/200% and two-finger scrolling. Apollo nvhttp.cpp mode parser accepts decimal FPS and internally multiplies by 1000 (reviewed source blob ef5f6fe885f25f167ef4fc43a1ce5c8e4711b17d).

### Review cautions

Original Artemis Qt OTP reference logs PIN, salt and OTP hash and sends its initial OTP request over HTTP; do not transplant that implementation without a separate threat-model, protocol and log-redaction review. Quick menu uses a separate QQuickView and SDL dispatch; port only with lifecycle and focus parity checks. Android clipboard must preserve paired HTTPS, explicit consent, bounds and Android foreground access rather than blindly copying fork automatic sync.

## Test 3 — original Artemis Android baseline
Supersedes the selective Test 1/2 Android feature table (desktop rows remain).
The original Artemis codepaths are retained, not certified working:
custom resolution/bitrate/FPS, decoder ultra-low-latency and frame pacing,
all mouse modes/native touch/pan/zoom/rotation, virtual pads and keyboard,
profiles, controller/DeX features, external-screen controller, quick menu,
HUD/logs, plain text clipboard and host commands. Test 3 adds common host quit,
manual/startup updates and portrait/landscape browsing. MiDaS AI 3D and OTP
UI intentionally excluded. No real concurrent multi-monitor stream yet.
Test normal Sunshine first; virtual display and other extensions should be
optional. Compare on Thor with original Noir; logs report requested codec
formats and fallback attempts, not proof of firmware acceptance.
Newer Moonlight Android 12.2 fixes must be ported selectively and regression
tested. Rust remains committed after feature/device parity; unified
Material 3/Fluent/glass/Classic design and gamepad-only UI follow. Dual-screen
local companion panel first; independent multi-stream later requires a
compatible host. SunshineHK (working title) is a separate future project;
standard Sunshine is the compatibility baseline and host-exclusive functions
will be grouped and explicitly marked as not guaranteed with other hosts.

## 0.5.6 promotion and next development

Test 3 Windows/Android release and Linux native compilation completed. Maintainer
reported Qualcomm features working on AYN Thor on 2026-12-28; accepted for
promotion, not complete device/codec verification. Fixed Android signing identity is configured and 0.5.6 Windows x64/Android stable release has passed CI and remote integrity checks. Next Test 4: user-selectable
stable / return to stable / continuous test update preferences and common
HK-on-Moonlight icon, followed by remaining meaningful desktop/Android ports.
Then begin the committed Rust conversion while keeping the working release.


## Test 4 (0.5.7) implementation — published on the integration branch

- [x] Source implementation: stable only / test until next newer stable / continuous tests, startup checks, exact matching release assets, strict anti-downgrade policy, shared signing identity.
- [x] Original Moonlight-inspired radial HK icon (mint), matching Qt desktop, installer and Android adaptive launcher artwork.
- [x] Qt: independent X/Y relative touch sensitivity (50–200%), optional in-stream shortcut guide with keyboard/gamepad toggle, explicit client exit; Android: separate client exit and browse A/B mapping.
- [x] Windows x64 and signed Android build, release asset digests and Linux x64 native compile passed; Test 4 published as a prerelease.
- [ ] Real-device update/migration, controller focus, icon visibility and HUD checks. macOS native compilation is on hold while source synchronization continues; x86 and Linux packaging remain pending.
- [ ] Full interactive gamepad menu, M3/Fluent/Glass themes, remaining portable Artemis and newer Moonlight fixes, verified Windows x86/Linux/SteamOS/macOS packages, Rust migration and SunshineHK multi-display.
- The first opt-in from 0.5.6 is a manual Test 4 installation. Only strictly newer numeric versions are offered; temporary testers automatically return to stable after installing a newer stable. Android installs via the OS from Releases; installed Windows x64 can download and verify an interactive installer.


Artemis parity is not claimed: Android-specific decoder flags, profiles, external screen and quick menu remain on Android. The Qt HUD is a non-modal guide sharing the status surface (connection warnings take precedence), not the full Artemis quick menu. Native touch and existing protocol paths are preserved; OTP and AI model remain excluded. MediaTek latency and all device/host combinations still need verification.

Release evidence: [Test 4 prerelease](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/test-4), [combined workflow](https://github.com/Huyuka-Online/MoonlightHK/actions/runs/52249801058), [Linux compiler check](https://github.com/Huyuka-Online/MoonlightHK/actions/runs/52249800942). The default branch continues to build 0.5.6; Test 4 source is under its immutable tag. 


## Test 5 (0.5.8) and macOS preparation

[Published prerelease](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/test-5): Android application and launcher label fixed; Windows x64 and Android CI, shared Android certificate and release hash checks passed. [macOS native engineering](https://github.com/Huyuka-Online/MoonlightHK/blob/macos-integration/platforms/macos/ENGINEERING.md) is a separate branch with preparation verified; [both independent ARM64 and Intel runner jobs were cancelled before execution](https://github.com/Huyuka-Online/MoonlightHK/actions/runs/52268256804). Maintainer decision: hold native macOS compilation and distribution, synchronize the shared source, version, identity and updater overlay with each future build, and keep source-only preparation checks. No validated DMG or public macOS release yet.

## Next work after Test 5

- Validate Test 5 on real Windows/Android devices, upgrade/settings/pairing persistence, update channel selection and startup notifications, touch/decoder features, controller focus and standard Sunshine compatibility. Do not claim full parity from CI alone.
- Complete valuable cross-platform Artemis feature integration: full interactive controller/keyboard quick menu with safe lifecycle, input/gesture and meaningful profile/clipboard parity where platform capabilities allow; selectively import current Moonlight fixes. OTP and MiDaS stay deferred pending security/model provenance review.
- Package Linux/SteamOS and work through the Windows x86 native toolchain blocker independently. macOS native output is on hold; update macOS-specific source preparation with each new build.
- Begin the committed Rust migration after the meaningful feature baseline and regression gates, preserving the current working releases. Plan unified Material 3 / Fluent / Glass / Classic and full gamepad navigation across compatible frontends.
- Future separate host project SunshineHK: Thor local dual-screen companion panel, then true multi-monitor/multi-stream with host support. Group host-only features and mark ordinary Sunshine compatibility limitations.

## Test 6 shared UI

Android and Qt use the same information architecture, not the same native widgets. Video & display, Audio, Input & touch, Controller, Interface, Host & network, Performance & advanced, Updates & about. Preserve existing preference defaults and capability checks; no decoder changes. Windows x64 and signed Android prerelease verified; Linux x64 native compilation passed (not a distribution package); physical-device UI/controller regression validation and complete theme system remain pending.

## 0.6.0 Test 6 UI corrections

- Android: localized MoonlightHK Software Update, left sliding category drawer on narrow layouts, permanent rail without duplicate hamburger on wide layouts; existing Artemis credits and preference keys preserved.
- Qt: hide redundant browse and category menus in settings as appropriate; widen both display-mode and system shortcut combos; initialize stored selection independently of category visibility.
- Windows x64 and signed Android release CI and Linux native compilation passed; v0.6.0 is published. Actual UI/controller and device upgrade checks remain pending; macOS source only.

The maintainer reported completion and acceptance of the 0.6.0 UI test on 2026-12-28. This is UI acceptance only; separate controller, pairing/settings migration, streaming/decoder and host interoperability tests remain open.

## [Test 8 / 0.6.2 — Rust migration phase 2 (published)](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/test-8)

- Port shared streaming configuration policy into `hk-core/src/config.rs`: bitrate recommendation, resolution/FPS validation, trackpad sensitivity, scale and fractional host-display rate handling. Preserve desktop and Android precision, ranges, preference keys and existing custom bitrate values. Native settings persistence, pairing, capability detection, UI, codecs and streaming transport remain unchanged.
- Add pure Rust tests and native C++/Java JNI parity checks against the old estimators (102,000 comparison cases), plus invalid input tests. CI requires matching Rust modules in desktop and Android source archives and all four Android bridge ABIs.
- Test 7 (0.6.1) [published](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/test-7); maintainer reported device test passed on 2026-12-29. This is not exhaustive device/feature coverage. Test 8 [passed native parity tests, Windows x64/Android compilation, signing, corresponding source and release integrity gates](https://github.com/Huyuka-Online/MoonlightHK/actions/runs/52430560529) and was published on 2026-12-29. Device testing remains pending: verify saved preferences, automatic/manual bitrate, fractional FPS, per-axis sensitivity and scaling.
- Stable remains 0.6.0. macOS source synchronization only; native macOS, Windows x86 and Linux/SteamOS distribution remain separate tasks.

## Test 7 / 0.6.1 — Rust migration phase 1 (published and maintainer-accepted)

- Shared [Rust update core](../hk-core/README.md) replaces duplicated Qt/C++ and Android/Java version parsing, channel eligibility, candidate preference and participation normalization through a narrow C ABI and Android JNI bridge. The original UI, HTTP/installer/signing workflow, settings/pairing, decoder, input and streaming transport remain unchanged.
- Dependency-free no-std Rust core, pinned toolchain 1.85.1, Rust source/notice packaging and fail-closed native build. CI runs pure Rust tests and existing C++/Java tests against the Rust library; signed APK must contain the bridge for all four supported ABIs. Test 7 release CI passed, and the maintainer reported passing device tests on 2026-12-29; exhaustive device validation and native macOS compilation remain pending.
- Next milestones: settings and configuration types/validation, input and capability policy, protocol/transport migration after parity and performance checks. Material 3/Fluent/Glass/Classic, controller-first navigation and dual-screen/multi-display remain planned. The current stable 0.6.0 is unchanged.

