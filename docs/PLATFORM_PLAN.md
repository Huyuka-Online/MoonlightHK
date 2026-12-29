# MoonlightHK roadmap

## Upstream maintenance

- Track Moonlight Qt releases and pinned Moonlight Common C changes, plus
  Artemis Qt's compatibility enhancements. Evaluate Apollo/Vibepollo protocol
  changes as they appear.
- Review relevant changes; do not replace a working core with an untested fork
  or import every upstream commit blindly. Maintain separate opt-in features
  and verify regular Sunshine hosts too.
- Pin reviewed revisions, update source attribution, test Windows and supported
  platforms, then publish a new semantic version with matching source and hashes.

## Build 3 / 0.5.0 — Windows baseline (maintainer-approved 2026-12-28)

- Windows x64 portable and independent per-user EXE installer.
- Interactive in-app release check, installer download and SHA-256 verification;
  no token, auto-elevation, silent update or upstream Moonlight release feed.
- The maintainer approved the development and initial device-test baseline on
  2026-12-28. 0.5.0 was published by the maintainer;
  cross-version upgrade and wider compatibility verification are separate.
- Portable is updated manually; migrate existing portable settings only by
  explicit user choice. Installed update keeps the same settings namespace.
- Signing is not configured. Windows may present an unsigned-publisher warning.

## Build 4 / 0.5.1 — upgrade test and platform preparation

Windows 0.5.1 carries the same application changes as 0.5.0 with only a version bump.
See [platform preparation scripts and exact source/toolchain pins](../platforms/README.md).
Source-preparation CI is independent from the Windows release job.
Approved Windows releases are published only after local/remote integrity checks;
`release/approved-version.txt` is an explicit per-version release gate, not the application version source.

Windows x64: version-only bump after the approved and published 0.5.0 baseline. Install 0.5.0,
pair a test host, publish 0.5.1, check from the installed application, verify the
downloaded hash, start the interactive installer, and reopen 0.5.1. Confirm host
list, pairing, settings, shortcuts and the original Moonlight installation
remain intact. Verify portable remains separate.

| Target | Planned approach | Required verification |
|---|---|---|
| macOS (Intel/Apple Silicon) | Adapt upstream macOS build and DMG scripts; independent bundle identity and product path; retain upstream Qt/deps compatibility. | Native x86_64/arm64 or universal binary, hardware decode, input, independent settings, signing/notarization plan. |
| Windows x86 (32-bit) | Investigate historic Qt/32-bit toolchain and a dedicated dependency build. Qt 6.12 official Windows targets are x64 and ARM64, and current pinned Windows prebuilt dependencies are x64/ARM64 only. | Separate compiler/Qt build, recompiled SDL/FFmpeg etc., renderer capabilities, legacy OS support. This is feasibility work, not guaranteed. |
| SteamOS/Linux | Adapt upstream Linux AppImage workflow first; subsequently consider Flatpak with independent app ID and permissions. | Desktop and Gaming Mode on Steam Deck, Wayland/X11, VAAPI/Vulkan, gamepad/keyboard, separate desktop and package identifiers. No system modifications assumed. |
| Android | Separate native client based on Moonlight Android (not an APK conversion of Qt); review Artemis Android and touch/clipboard behavior. | Independent application ID/signing, Gradle/NDK/toolchain, Android touch and controller tests, APK packaging. No signing key committed to the repository. |

These targets are preparation work for Build 4, not yet supported binaries.
Release body will list direct download links and each platform/architecture
will have its own individually attached asset, with corresponding source and
checksums also separate. Platform-specific release assets will use semantic version and architecture;
Windows x64 update logic must never download a different platform's executable.

## Artemis Android integration experiment

Retain the current pinned Moonlight Android base. First port the optional
virtual display launch request; validate default-off, fresh launch/resume
behavior, compatible Apollo/Vibepollo and normal Sunshine. Compare further
ideas across Qt and Android without importing platform-specific Java/NDK
implementation into desktop Qt. See [review and test plan](../platforms/android/ARTEMIS_REVIEW.md).
No Windows release tag or application version changes during this experiment.

## Test 1 / 0.5.3 candidate — actual added source

Previous Android engineering compile/bundle passed (four ABIs); prior
Windows x64 package and platform source-preparation checks passed.
Current Test 1 integrates optional Android native touch and Qualcomm/MediaTek
decoder configuration, common Qt native touch selection and resolution
scaling, and startup update notifications. The two native cores remain
unchanged. Test 1 CI is separate from verified stable 0.5.2; the test release
workflow attaches only matching successful Windows x64 and Android packages
and sources, and marks the numbered tag a prerelease (never Latest).
macOS universal and Linux native compiler checks are independent; Windows x86
remains a toolchain blocker. Real-device tests, cross-version updates and
signing/package audits remain pending.

See [feature review](FEATURE_PORTS.md) for implemented, deferred and excluded
items and a test matrix. **Rust migration is the committed next development
phase once integration and verification are complete**, not a feasibility-only
study. Preserve the working Qt/Android baseline until parity is demonstrated.

## Test 2 staged candidate (0.5.4)

Adds Android paired app UUID lookup, per-axis relative trackpad sensitivity, and common Qt/Android fractional **host display request** (not full fractional stream precision). Do not promote before Test 1 release; verify both compiled and real devices. Remaining quick menu, OTP, Android clipboard, additional gestures and full FPS precision remain tracked. Rust starts after integration gates, not before.

### Verified Test 1 milestones

Test 1 release published as test-1, separately from stable v0.5.x, after Windows x64 and Android build and remote digest/size checks. Linux native x86_64 ELF compile passed (no AppImage). macOS source preparation and Windows x86 syntax/toolchain probe passed; macOS binary and 32-bit Windows toolchain still pending. Test 2 Android APK/source bundle CI passed.

## Current decision after Test 5 (0.5.8)

The numbered Windows x64 and signed Android releases have passed the release CI; Linux x64 native compiler check passed. Real-device regression checks remain. The independent macOS ARM64 and Intel jobs were [cancelled before runner execution](https://github.com/Huyuka-Online/MoonlightHK/actions/runs/52268256804); hold native Mac builds and distribution until a viable Mac environment is available. For each future build, synchronize the shared source, version and macOS platform overlay, retain both native packaging scripts, and run source preparation without requiring a macOS runner. Windows x86 toolchain feasibility and Linux/SteamOS packaging remain separate tasks. Meaningful Artemis parity and regression validation precede the committed Rust conversion; gamepad-first UI and themes, followed by local dual-screen/host multi-display integration, remain roadmap milestones.

## [Test 6 (0.5.9) — adaptive shared navigation](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/test-6)

- [x] Android: compact hamburger browse menu with dedicated Add PC and profile icons; profile control no longer floats above the navigation bar. Remove local client-exit button; retain confirmed host-session termination. Portrait category menu, wide-window category rail and system-bar/cutout handling.
- [x] Qt: matching browse menu, responsive settings navigation and the same eight sections across Windows, Linux/SteamOS and macOS sources. Preserve normal desktop window close and existing shortcuts.
- [x] All 121 Android preference keys, attributes and defaults retained; decoder, native touch, existing profiles and update channel settings preserved. Korean category/menu labels and selected missing video labels added.
- [x] Windows x64 setup/portable and signed Android APK published after both distribution builds, signature and remote integrity checks. macOS source synchronized and source-preparation CI passed; native builds intentionally manual-only.
- [ ] Device acceptance: Thor portrait/landscape, category switching, controller focus, saved pairing/settings, Qualcomm/native touch and host-session termination; Qt runtime checks on Windows/Steam Deck. [Linux x64 native compilation passed](https://github.com/Huyuka-Online/MoonlightHK/actions/runs/52281809259) (not a distribution package). Full Material 3/Fluent/Glass themes, Rust conversion, x86/Linux packaging and multi-display development remain future milestones.

Acceptance: Thor portrait/landscape and category switching when rotated, A/B/D-pad navigation, no clipped profile button, update channel persistence, native touch/Qualcomm streaming and host-session quit confirmation. Windows and Steam Deck: narrow/wide layout, keyboard/controller focus and saved pairing/settings. Platform-specific controls stay where supported. Maintain the verified 0.5.6 stable release until explicit promotion.

## Versioning policy (after Test 6)

For new releases, use 0.X.0 for regular stable, 0.X.1–0.X.9 for numbered tests, and a test-slot suffix for hotfixes (0.6.3 → 0.6.31 → 0.6.4). See the [version and release policy](docs/RELEASE_VERSION_POLICY.md) for project-specific ordering, channel behavior, and hotfix continuation. Existing tags remain unchanged.

If a stable hotfix is needed during testing, continue from the current test source, verify the integrated build and request stable approval. Example: 0.6.3, 0.6.31, 0.6.32, 0.6.4. Tuple comparison, Android versionCode and release/installer checks are implemented in 0.6.0. The maintainer granted standing approval on 2026-12-28: after the last numbered test slot (`0.X.9`), promote the integrated source to the next regular stable (`0.(X+1).0`) without requesting a separate approval. Set the normal stable approval marker to that version, keep the test number at zero, and run all mandatory build, signature, source, asset and remote-integrity gates before publication. Do not create another test slot or reuse a test tag. Hotfixes during earlier slots retain the existing policy. Real-device coverage is recorded separately and must not be claimed without evidence. Native macOS builds remain on hold; synchronize source/version only.

## [0.6.0 — regular stable (published 2026-12-28)](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/v0.6.0)

- Android: correct Software Update branding and Korean labels; existing upstream credits remain in NOTICE. Replace compact settings popup with a real sliding navigation drawer; wide layout shows only the permanent category rail.
- Qt: hide the main browse hamburger while settings are active and hide redundant settings category popup on wide windows. Keep compact navigation accessible. Widen display-mode and system-shortcut combos, restore stored values independently of a hidden category, and remeasure when shown.
- Implement slot/hotfix version ordering across Qt/Android; source preparation, installer version metadata, on-device Android versionCode and release gate now use the same order. Example 0.6.3, 0.6.31, 0.6.4. The 0.6.0 candidate uses Android versionCode 600000. Preserve same package ID and signing certificate.
- The Windows x64 and signed Android candidate packages passed CI and the Linux native compiler check passed. The maintainer approved regular promotion after the final test slot (0.5.9). The [main-branch release job](https://github.com/Huyuka-Online/MoonlightHK/actions/runs/52292937673) passed source, certificate and local/remote integrity checks and published v0.6.0 as Latest. Maintainer UI acceptance recorded; upgrade and broader device regression checks remain pending; native macOS compilation remains on hold.

Acceptance follow-up: portrait slide-out drawer and landscape rail, back and pad input, Korean update label/link, Windows display and shortcut options without truncation or reset, Android in-place upgrade from 5009 to 600000, update channel transitions. Do not claim physical-device checks until tested.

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

