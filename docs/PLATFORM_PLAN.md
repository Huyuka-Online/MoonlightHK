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

## Test 6 (0.5.9) — shared navigation and settings (candidate)

- Android: compact hamburger browse menu, fixed top bar with Add PC/profile shortcuts, no local client-exit button. Host session termination remains an explicit, confirmed action from the selected host's app page. Portrait has a category menu and wide screens also have a category rail; system bars and cutouts are accounted for.
- Desktop Qt (Windows, Linux/SteamOS, macOS source): matching hamburger menu and eight settings sections, responsive category rail, theme-aware headings and keyboard/controller focus. Local exit toolbar action removed; normal OS close and existing exit shortcuts remain.
- All existing preference keys/defaults, host actions, signed Android identity, decoder and touch paths retained. Update-channel settings have a dedicated section. Korean category and menu labels added. Existing upstream advanced options still require further translation polish.
- macOS native build automatic scheduling disabled; shared source/version sync only. Test 6 requires Windows and Android release CI and device regression checks; no stable promotion.

Device acceptance: check portrait and landscape, 8 settings sections and switching after rotation; A/B/D-pad navigation, no clipped profile button, update channel persistence, native touch/Qualcomm streaming, and host session quit confirmation. Windows and Steam Deck: narrow/wide layout, keyboard/controller focus and no changes to saved pairing/settings. Theme selection and Rust conversion remain subsequent milestones.

## Versioning policy (after Test 6)

For new releases, use 0.X.0 for regular stable, 0.X.1–0.X.9 for numbered tests, and a test-slot suffix for hotfixes (0.6.3 → 0.6.31 → 0.6.4). See the [version and release policy](docs/RELEASE_VERSION_POLICY.md) for project-specific ordering, channel behavior, and hotfix continuation. Existing tags remain unchanged.

If a stable hotfix is needed during testing, continue from the current test source, verify the integrated build and request stable approval. Example: 0.6.3, 0.6.31, 0.6.32, 0.6.4. Implement tuple version comparison and strictly increasing Android versionCode on the next build, together with release/installer checks, before distributing this scheme. The next planned regular stable is 0.6.0 only after approval. Native macOS builds remain on hold; synchronize source/version only.

## 0.6.0 — regular release candidate (not published)

- Android: correct Software Update branding and Korean labels; existing upstream credits remain in NOTICE. Replace compact settings popup with a real sliding navigation drawer; wide layout shows only the permanent category rail.
- Qt: hide the main browse hamburger while settings are active and hide redundant settings category popup on wide windows. Keep compact navigation accessible. Widen display-mode and system-shortcut combos, restore stored values independently of a hidden category, and remeasure when shown.
- Implement slot/hotfix version ordering across Qt/Android; source preparation, installer version metadata, on-device Android versionCode and release gate now use the same order. Example 0.6.3, 0.6.31, 0.6.4. The 0.6.0 candidate uses Android versionCode 600000. Preserve same package ID and signing certificate.
- The integration branch's zero-test candidate generates matching Windows x64 and signed Android CI artifacts only. Stable 0.5.6 and Test 6 (0.5.9) remain public and unchanged; no new regular release without maintainer approval. Physical UI and upgrade regression checks still required. Native macOS compilation remains on hold.

Acceptance: portrait slide-out drawer, landscape rail, back and pad input, Korean update label/link, Windows display and shortcut options without truncation or reset, signed Android in-place upgrade from 5009 to 600000, update channel/ordering tests. No release before approval.
