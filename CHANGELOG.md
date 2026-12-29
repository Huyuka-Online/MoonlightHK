# Changelog

## [Test 8 / 0.6.2 — Rust migration phase 2 (published)](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/test-8)

- Port shared streaming configuration policy into `hk-core/src/config.rs`: bitrate recommendation, resolution/FPS validation, trackpad sensitivity, scale and fractional host-display rate handling. Preserve desktop and Android precision, ranges, preference keys and existing custom bitrate values. Native settings persistence, pairing, capability detection, UI, codecs and streaming transport remain unchanged.
- Add pure Rust tests and native C++/Java JNI parity checks against the old estimators (102,000 comparison cases), plus invalid input tests. CI requires matching Rust modules in desktop and Android source archives and all four Android bridge ABIs.
- Test 7 (0.6.1) [published](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/test-7); maintainer reported device test passed on 2026-12-29. This is not exhaustive device/feature coverage. Test 8 [passed native parity tests, Windows x64/Android compilation, signing, corresponding source and release integrity gates](https://github.com/Huyuka-Online/MoonlightHK/actions/runs/52430560529) and was published on 2026-12-29. Device testing remains pending: verify saved preferences, automatic/manual bitrate, fractional FPS, per-axis sensitivity and scaling.
- Stable remains 0.6.0. macOS source synchronization only; native macOS, Windows x86 and Linux/SteamOS distribution remain separate tasks.

## Test 7 / 0.6.1 — Rust migration phase 1 (published and maintainer-accepted)

- Shared [Rust update core](hk-core/README.md) replaces duplicated Qt/C++ and Android/Java version parsing, channel eligibility, candidate preference and participation normalization through a narrow C ABI and Android JNI bridge. The original UI, HTTP/installer/signing workflow, settings/pairing, decoder, input and streaming transport remain unchanged.
- Dependency-free no-std Rust core, pinned toolchain 1.85.1, Rust source/notice packaging and fail-closed native build. CI runs pure Rust tests and existing C++/Java tests against the Rust library; signed APK must contain the bridge for all four supported ABIs. Test 7 release CI passed, and the maintainer reported passing device tests on 2026-12-29; exhaustive device validation and native macOS compilation remain pending.
- Next milestones: settings and configuration types/validation, input and capability policy, protocol/transport migration after parity and performance checks. Material 3/Fluent/Glass/Classic, controller-first navigation and dual-screen/multi-display remain planned. The current stable 0.6.0 is unchanged.

## [0.6.0 — regular stable (published 2026-12-28)](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/v0.6.0)

- Android: correct Software Update branding and Korean labels; existing upstream credits remain in NOTICE. Replace compact settings popup with a real sliding navigation drawer; wide layout shows only the permanent category rail.
- Qt: hide the main browse hamburger while settings are active and hide redundant settings category popup on wide windows. Keep compact navigation accessible. Widen display-mode and system-shortcut combos, restore stored values independently of a hidden category, and remeasure when shown.
- Implement slot/hotfix version ordering across Qt/Android; source preparation, installer version metadata, on-device Android versionCode and release gate now use the same order. Example 0.6.3, 0.6.31, 0.6.4. The 0.6.0 candidate uses Android versionCode 600000. Preserve same package ID and signing certificate.
- The Windows x64 and signed Android candidate packages passed CI and the Linux native compiler check passed. The maintainer approved regular promotion after the final test slot (0.5.9). The [main-branch release job](https://github.com/Huyuka-Online/MoonlightHK/actions/runs/52292937673) passed source, certificate and local/remote integrity checks and published v0.6.0 as Latest. Maintainer UI acceptance recorded; upgrade and wider runtime regression checks remain pending; native macOS compilation remains on hold.

## [Test 6 (0.5.9) — adaptive shared navigation](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/test-6)

- [x] Android: compact hamburger browse menu with dedicated Add PC and profile icons; profile control no longer floats above the navigation bar. Remove local client-exit button; retain confirmed host-session termination. Portrait category menu, wide-window category rail and system-bar/cutout handling.
- [x] Qt: matching browse menu, responsive settings navigation and the same eight sections across Windows, Linux/SteamOS and macOS sources. Preserve normal desktop window close and existing shortcuts.
- [x] All 121 Android preference keys, attributes and defaults retained; decoder, native touch, existing profiles and update channel settings preserved. Korean category/menu labels and selected missing video labels added.
- [x] Windows x64 setup/portable and signed Android APK published after both distribution builds, signature and remote integrity checks. macOS source synchronized and source-preparation CI passed; native builds intentionally manual-only.
- [ ] Device acceptance: Thor portrait/landscape, category switching, controller focus, saved pairing/settings, Qualcomm/native touch and host-session termination; Qt runtime checks on Windows/Steam Deck. [Linux x64 native compilation passed](https://github.com/Huyuka-Online/MoonlightHK/actions/runs/52281809259) (not a distribution package). Full Material 3/Fluent/Glass themes, Rust conversion, x86/Linux packaging and multi-display development remain future milestones.

## 0.5.8 — [Test 5 (published 2026-12-28)](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/test-5)

- Restore Android application and launcher labels. Final APK metadata, signing certificate, package ID and release file hashes verified. Windows x64 packages passed; current signing policy unchanged.
- [Separate macOS universal engineering branch](https://github.com/Huyuka-Online/MoonlightHK/blob/macos-integration/platforms/macos/ENGINEERING.md) prepares native build, DMG and ZIP validation, dependency provenance and ad hoc signatures. Source preparation passed; both native runner jobs were cancelled before compilation. Native builds and public distribution are on hold.


## 0.5.7 — [Test 4 (prerelease, published 2026-12-28)](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/test-4)

- Unified original HK radial-brand artwork in Qt, Windows installer and Android adaptive/legacy launcher.
- Persistent stable-only, temporary-test and continuous-test update preferences, checked at startup; no equal-version or lower-version offers, no Android debug APK migration.
- Qt portable relative touch axis sensitivity, shortcut guide toggle (Ctrl+Alt+Shift+Backslash / Select+L1+R1+Y) and explicit client exit.
- Android explicit client exit and browse-only gamepad A/B handling, preserved Noir decoder paths and native portrait/landscape layout.
- Update policy unit tests in C++ and Java. Windows x64 and signed Android release plus Linux native compilation succeeded. Real-device testing and full interactive cross-platform UI remain pending.


## 0.5.6 — stable (2026-12-28; published)

- Promote the Test 3 baseline after the maintainer reported working Qualcomm options on AYN Thor (2026-12-28); broader hardware checks remain pending.
- Windows x64 and Android share one verified release gate. Android distribution APK uses a permanent project certificate and distinct release package ID; previous CI debug installations may require settings migration/re-pairing.
- Android certificate verification supports Build Tools 36 and 37 output formats; both distribution builds, matching source and remote file hashes verified. Stable channel 0, numeric version 0.5.6. Test tags remain immutable. Runtime channel selection and unified HK icon are next-test work.

## Test 3 — 0.5.5 candidate

- Android rebased on pinned Artemis/Noir with original decoder, input, custom sizing, quick menu, HUD, profiles and external screen features.
- Unified host Quit App / update / help / settings affordances and browse orientation preference, Korean and English labels.
- Keep old package identity; migrate compatible preferences; bound decoder fallback, paired clipboard and explicit host-command confirmation.
- MiDaS AI 3D and OTP UI excluded pending provenance/security review. Windows x64 version/channel bump only. Compilation and device verification distinct.


## Test 2 — 0.5.4 staged candidate

- Android fresh paired app-list UUID forwarding (opt-in), per-axis virtual trackpad sensitivity.
- Common Qt and Android optional Apollo fractional host display rate requests, without changing Common C integer stream FPS.
- Test channel number 2; release pending Test 1 verification.

## Test 1 — 0.5.3 candidate (2026-12-28)

- Common Qt startup update notification, native touch/pen toggle and negotiated stream resolution scale.
- Native Android optional touch forwarding, Qualcomm fence and MediaTek decoder-profile attempts, startup update notification. The virtual-display overlay is retained.
- Numbered test-channel prereleases; stable versioned releases remain immutable.
- Expanded three-source provenance, platform build checks, feature parity and committed Rust migration roadmap.
- Engineering candidate: compilation and runtime verification are tracked separately; no claim of real-device latency improvement.

## 0.5.2 — Build 5 (2026-12-28)

- Add an independent bilingual [MoonlightHK user guide](docs/HELP.md) for setup, updating, Apollo options, troubleshooting, hardware decoding and gamepads.
- Redirect the toolbar help button/shortcut and all Qt help/error dialog destinations to the project guide.
- Remove the Discord community join button until a dedicated community exists. Discord Rich Presence remains unchanged.
- Keep the streaming engine, installation identity, updater and settings behavior unchanged. Windows x64 only; experimental platform preparation is retained.

## 0.5.1 — Build 4 (2026-12-28)

- Windows x64 application patch changes the version only (0.5.0 to 0.5.1); existing features and settings identity retained.
- Individually linked installer, portable archive, matching source and SHA-256 checksums; reviewed-version publication automation verifies remote digests and sizes.
- Experimental, independent macOS/SteamOS/Linux source preparation and local build wrappers; dedicated Windows x86 toolchain probe and pinned native Android source preparation. No new platform release binaries.
- Actual 0.5.0 to 0.5.1 in-app upgrade and device-specific validation are pending.

## 0.5.0 — Build 3 (2026-12-28; published)

- Unified version and Windows x64 portable and per-user installer packaging.
- Public GitHub release check, size/SHA-256 verification and user-confirmed installation.
- Matching patched application source and checksums.
- Expanded upstream credits, dependency notices, security and release documentation.
- Windows compilation and packaging succeeded; maintainer approved completion of the 0.5.0 baseline on 2026-12-28. The maintainer published 0.5.0; actual 0.5.0-to-0.5.1 upgrade validation remains pending.

## Build 2 — Development

Experimental opt-in bidirectional clipboard and focus-based sync.

## Build 1.1 — Development

Explicit host app quit action; maintainer confirmed normal operation.

## Build 1 — Development

Moonlight Qt 6.2.0 base, experimental Apollo virtual display and app UUID,
independent settings and Korean labels.

