# MoonlightHK

An unofficial, independent GPL-3.0 patch-based downstream using Moonlight Qt for desktop and Moonlight Android for native Android, with selected improvements from Artemis Qt and original Artemis Android. This is not a GitHub-linked fork or an official Moonlight/Artemis release.

**Latest stable:** [0.6.0 (Windows x64 and signed Android)](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/v0.6.0) — published 2026-12-28 after combined CI and remote integrity checks. **Latest prerelease:** [Test 8 (0.6.2)](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/test-8) — verified Windows x64 and signed Android; phase 2 shared Rust configuration policy. The stable branch is at 0.6.0.  

## [Test 8 / 0.6.2 — Rust migration phase 2 (published)](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/test-8)

- Port shared streaming configuration policy into `hk-core/src/config.rs`: bitrate recommendation, resolution/FPS validation, trackpad sensitivity, scale and fractional host-display rate handling. Preserve desktop and Android precision, ranges, preference keys and existing custom bitrate values. Native settings persistence, pairing, capability detection, UI, codecs and streaming transport remain unchanged.
- Add pure Rust tests and native C++/Java JNI parity checks against the old estimators (102,000 comparison cases), plus invalid input tests. CI requires matching Rust modules in desktop and Android source archives and all four Android bridge ABIs.
- Test 7 (0.6.1) [published](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/test-7); maintainer reported device test passed on 2026-12-29. This is not exhaustive device/feature coverage. Test 8 [passed native parity tests, Windows x64/Android compilation, signing, corresponding source and release integrity gates](https://github.com/Huyuka-Online/MoonlightHK/actions/runs/52430560529) and was published on 2026-12-29. Device testing remains pending: verify saved preferences, automatic/manual bitrate, fractional FPS, per-axis sensitivity and scaling.
- Stable remains 0.6.0. macOS source synchronization only; native macOS, Windows x86 and Linux/SteamOS distribution remain separate tasks.

## Test 7 / 0.6.1 — Rust migration phase 1 (published and maintainer-accepted)

- Shared [Rust update core](hk-core/README.md) replaces duplicated Qt/C++ and Android/Java version parsing, channel eligibility, candidate preference and participation normalization through a narrow C ABI and Android JNI bridge. The original UI, HTTP/installer/signing workflow, settings/pairing, decoder, input and streaming transport remain unchanged.
- Dependency-free no-std Rust core, pinned toolchain 1.85.1, Rust source/notice packaging and fail-closed native build. CI runs pure Rust tests and existing C++/Java tests against the Rust library; signed APK must contain the bridge for all four supported ABIs. Test 7 release CI passed, and the maintainer reported passing device tests on 2026-12-29; exhaustive device validation and native macOS compilation remain pending.
- Next milestones: settings and configuration types/validation, input and capability policy, protocol/transport migration after parity and performance checks. Material 3/Fluent/Glass/Classic, controller-first navigation and dual-screen/multi-display remain planned. The current stable 0.6.0 is unchanged.

**0.6.0 regular stable:** [Release CI](https://github.com/Huyuka-Online/MoonlightHK/actions/runs/52292937673) passed Windows x64 and signed Android packaging, APK identity/signature, corresponding source and local/remote asset integrity checks; Linux native compilation also passed. Six Test 6 UI feedback items and slot/hotfix ordering are included. The maintainer reported passing the 0.6.0 UI test; upgrade and broader runtime regression checks remain pending. Earlier published versions remain unchanged.

The maintainer granted standing approval on 2026-12-28: after the last numbered test slot (`0.X.9`), promote the integrated source to the next regular stable (`0.(X+1).0`) without requesting a separate approval. Set the normal stable approval marker to that version, keep the test number at zero, and run all mandatory build, signature, source, asset and remote-integrity gates before publication. Do not create another test slot or reuse a test tag. Hotfixes during earlier slots retain the existing policy. Real-device coverage is recorded separately and must not be claimed without evidence.

## [Test 6 (0.5.9) — adaptive shared navigation](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/test-6)

- [x] Android: compact hamburger browse menu with dedicated Add PC and profile icons; profile control no longer floats above the navigation bar. Remove local client-exit button; retain confirmed host-session termination. Portrait category menu, wide-window category rail and system-bar/cutout handling.
- [x] Qt: matching browse menu, responsive settings navigation and the same eight sections across Windows, Linux/SteamOS and macOS sources. Preserve normal desktop window close and existing shortcuts.
- [x] All 121 Android preference keys, attributes and defaults retained; decoder, native touch, existing profiles and update channel settings preserved. Korean category/menu labels and selected missing video labels added.
- [x] Windows x64 setup/portable and signed Android APK published after both distribution builds, signature and remote integrity checks. macOS source synchronized and source-preparation CI passed; native builds intentionally manual-only.
- [ ] Device acceptance: Thor portrait/landscape, category switching, controller focus, saved pairing/settings, Qualcomm/native touch and host-session termination; Qt runtime checks on Windows/Steam Deck. [Linux x64 native compilation passed](https://github.com/Huyuka-Online/MoonlightHK/actions/runs/52281809259) (not a distribution package). Full Material 3/Fluent/Glass themes, Rust conversion, x86/Linux packaging and multi-display development remain future milestones.

### [Test 5 (0.5.8)](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/test-5)
- [x] Restored Android application and launcher name MoonlightHK; verified final signed APK label, certificate, package ID and release checksums. Windows remains unsigned.
- [x] Separate [macOS native engineering scripts](https://github.com/Huyuka-Online/MoonlightHK/blob/macos-integration/platforms/macos/ENGINEERING.md) select independent Intel and Apple Silicon DMG/ZIP jobs. Source preparation passed, but [both native runner assignments were cancelled](https://github.com/Huyuka-Online/MoonlightHK/actions/runs/52268256804) before compilation. Native builds and public distribution are on hold; synchronize the shared source/version and preserve the two native targets for each future build. Ad hoc only, no Developer ID/notarization; public packaging, dependency and runtime checks remain pending.

### [Test 4 — shared update, branding and input refinements (0.5.7)](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/test-4)
- [x] Source implementation: stable only / test until next newer stable / continuous tests, startup checks, exact matching release assets, strict anti-downgrade policy, shared signing identity.
- [x] Original Moonlight-inspired radial HK icon (mint), matching Qt desktop, installer and Android adaptive launcher artwork.
- [x] Qt: independent X/Y relative touch sensitivity (50–200%), optional in-stream shortcut guide with keyboard/gamepad toggle, explicit client exit; Android: separate client exit and browse A/B mapping.
- [x] Windows x64 and signed Android build, release asset digests and Linux x64 native compile passed; Test 4 published as a prerelease.
- [ ] Real-device update/migration, controller focus, icon visibility and HUD checks. macOS source synchronization continues while compilation is on hold; x86 and Linux packaging remain pending.
- [ ] Full interactive gamepad menu, M3/Fluent/Glass themes, remaining portable Artemis and newer Moonlight fixes, verified Windows x86/Linux/SteamOS/macOS packages, Rust migration and SunshineHK multi-display.
- The first opt-in from 0.5.6 is a manual Test 4 installation. Only strictly newer numeric versions are offered; temporary testers automatically return to stable after installing a newer stable. Android installs via the OS from Releases; installed Windows x64 can download and verify an interactive installer.

### Test 3 — Android feature restoration (0.5.5)
- [x] Test 3 Windows x64/Android CI and numbered release passed; Linux native compilation passed.
- [x] Pinned original Artemis Android/Noir base with its pinned Common C; retained original decoder and input options, quick menu, profiles, external-screen control, HUD/logging, custom video modes.
- [x] Common Android toolbar (host Quit App, update, help, settings), auto/portrait/landscape layout and Korean/English labels; native menus and mobile grid retained.
- [x] Maintainer reported Qualcomm features operate on AYN Thor (2026-12-28). This is functional acceptance, not measured latency or complete device certification.
- [ ] Verify ordinary Sunshine/Apollo compatibility, migration, controller focus, other restored features and decoder metrics.
- [x] Shared Android distribution signing key configured; 0.5.6 Windows x64 and signed Android builds, certificate and remote asset checks passed; stable release published.
- [x] Test 4 source adds update channel selection and unified HK artwork (see above).
- [ ] Restore OTP pairing only after security review; AI 3D remains excluded until model provenance is verified. Selectively port newer Moonlight Android fixes.
- [ ] Rust conversion, common theme system (Material 3 / Fluent / Glass / Classic), full controller UI and multi-display SunshineHK integration remain subsequent milestones.
- Test 2 (0.5.4) was published, but Thor testing found incomplete Qualcomm and Artemis feature integration. Test 3 was the corrective prerelease; its accepted baseline is now promoted to stable 0.5.6.

**Help / 도움말:** [MoonlightHK user guide](docs/HELP.md) · [한국어 빌드 및 테스트 안내](README_KO.md)

Maintained by Huyuka-Online with ChatGPT-assisted development. MoonlightHK retains upstream Moonlight's streaming engine and compatibility while integrating selected improvements from the three reference source snapshots: Moonlight Qt, Artemis Qt, and original Artemis Android. Test 3 and 0.5.6 Android build from pinned original Artemis Android; Moonlight Android 12.2 was the Test 1/2 base.

## Current build

| Feature | Status |
| --- | --- |
| Moonlight Qt 6.2.0 streaming base | Integrated |
| Apollo virtual display request | Experimental; opt-in |
| Apollo application UUID forwarding | Experimental; opt-in |
| Separate settings, pairing credentials, and caches | Implemented |
| Korean localization for new settings | Implemented |
| Windows x86-64 portable and EXE installer | 0.5.6 published; installer unsigned |
| Native Android | 0.5.6 signed distribution published; arm64-v8a, armeabi-v7a, x86, x86_64; AYN Thor Qualcomm acceptance on Test 3 |
| In-app updater | Public GitHub release check, download, size/SHA-256 verification and user-confirmed interactive installation; awaiting 0.5.1 upgrade test |
| Project help and community links | Independent bilingual help; Discord community button removed pending server launch |
| Explicit host app quit action | User-verified in Build 1.1 |
| Bidirectional plain-text clipboard | Experimental; included in maintainer-approved 0.5.0 baseline, opt-in |

All Apollo-specific options are disabled by default. Launch options apply to new launches, and clipboard options apply to new streaming sessions on compatible paired hosts. The maintainer approved the Windows 0.5.0 development baseline on 2026-12-28. Broader device coverage and the actual cross-version upgrade remain to be verified.

## Downloads and testing

Windows and Android are generated in [GitHub Actions](https://github.com/Huyuka-Online/MoonlightHK/actions) and published together after package, certificate and local/remote SHA-256/size checks. Stable tags are immutable; reviewed versions listed in `release/approved-version.txt` are published from main. See [release checklist](docs/RELEASE_CHECKLIST.md).

- [Windows x64 installer](https://github.com/Huyuka-Online/MoonlightHK/releases/download/v0.5.6/MoonlightHK-0.5.6-Windows-x64-Setup.exe) — interactive per-user installation
- [Windows x64 portable](https://github.com/Huyuka-Online/MoonlightHK/releases/download/v0.5.6/MoonlightHK-0.5.6-Windows-x64-Portable.zip) — standalone client
- [Android APK](https://github.com/Huyuka-Online/MoonlightHK/releases/download/v0.5.6/MoonlightHK-0.5.6-Android.apk) — project-signed APK, four ABIs
- [Desktop corresponding source](https://github.com/Huyuka-Online/MoonlightHK/releases/download/v0.5.6/MoonlightHK-0.5.6-Source.tar.gz)
- [Android engineering/source bundle](https://github.com/Huyuka-Online/MoonlightHK/releases/download/v0.5.6/MoonlightHK-0.5.6-Android-Engineering.zip) — corresponding app and dependency sources, notices and metadata
- [SHA256SUMS.txt](https://github.com/Huyuka-Online/MoonlightHK/releases/download/v0.5.6/SHA256SUMS.txt) — file integrity checks

The installed application uses a dedicated installation folder and an independent installer ID. Existing installed MoonlightHK settings and pairing should survive upgrades; portable settings remain independent. Windows installer remains unsigned. The Android distribution package has a fixed project certificate; Test 1–3 CI debug apps use a different package ID and may require separate installation/re-pairing. No end-user token, password or signing key is required.

Extract the complete artifact to a separate folder, then run `Run-Preview.cmd`. Pair with your host again if needed. In Build 1.1, **Quit App** is available in the selected host's app-list toolbar even when no running app ID is reported. Confirming it sends an authenticated quit request to that host; a successful response does not guarantee that the host has completed cleanup.

Build 2 adds manual clipboard send (**Ctrl+Alt+Shift+U**) and receive (**Ctrl+Alt+Shift+I**), plus optional focus-based synchronization. Only UTF-8 plain text up to 1 MiB is supported. The host must permit clipboard read/write for the paired client and active stream. Transfers are HTTPS with the paired host certificate; text is not logged or persisted by the client feature. Automatic sync can replace clipboard text; enable only if desired and avoid copying secrets. The existing Ctrl+Alt+Shift+V text-typing shortcut remains unchanged.

See [the Korean build and test guide](README_KO.md) for detailed instructions. The stable product name and version are **MoonlightHK 0.5.6**; numbered tests identify themselves separately; the pre-existing MoonlightHK settings namespace is deliberately retained.

## Roadmap / current status

- [x] Moonlight Qt 6.2.0 desktop base, separate identity, initial Apollo launch options and explicit app quit.
- [x] Experimental clipboard sync; 0.5.0 installer and manual in-app stable updater (maintainer-approved baseline).
- [x] Windows x64 0.5.1 version-only update test release; 0.5.2 help/community maintenance.
- [x] Independent platform preparation / Windows x86 probe; source-preparation CI passed.
- [x] Android virtual-display overlay and previous debug APK engineering bundle compiled with all four ABIs.
- [x] Test 1 source: startup update notification, Qt native touch/mouse choice and negotiated resolution scale, Android native multitouch plus optional Qualcomm and MediaTek decoder profiles.
- [x] Numbered test prerelease workflow, separate from immutable stable version tags.
- [x] Test 1 Windows x64 installer/portable and Android debug APK package, matching source and remote checksum validation; [test-1 prerelease published](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/test-1).
- [x] Test 1 Linux x64 native ELF compile; AppImage and SteamOS real-device testing pending.
- [x] Test 2 Windows/Android prerelease published, with paired app UUID, per-axis trackpad sensitivity and fractional host refresh; superseded after Thor testing.
- [x] Test 3 restored the original Artemis Android baseline, passed Windows/Android release CI and Linux native compile; maintainer confirmed Qualcomm behavior on Thor.
- [x] Stable 0.5.6: Windows x64 + Android published with pinned Android signing certificate, source and remote integrity validation.
- [ ] Verify installed upgrades, preservation of settings/pairing, decoder metrics and broader host/device compatibility. macOS universal compilation was not completed.
- [ ] Test 4: selectable stable / test until stable / continuous test channel, no downgrades; unify Moonlight + HK icon across desktop and Android.
- [ ] Complete valuable three-source feature integration: port relevant desktop quick menu/input/HUD features, selective upstream Android fixes, full fractional stream precision; OTP/model handling remains deferred pending review.
- [ ] Windows x86: dedicated 32-bit compiler, Qt/dependency and renderer build; no 32-bit binary yet.
- [ ] SteamOS/Linux AppImage packaging and both Gaming Mode and desktop validation; macOS signing/package checks.
- [x] Started the committed Rust migration: Test 7 shares the update-policy module between the existing Qt and Android frontends. Native build/parity tests passed and Test 7 was accepted by the maintainer.
- [ ] Continue the Rust migration module by module, preserving protocol and platform parity. Do not remove the working build until replacements pass parity tests.

[Detailed platform roadmap](docs/PLATFORM_PLAN.md) · [Feature-port matrix and test criteria](docs/FEATURE_PORTS.md)

### Test releases

For new releases, use 0.X.0 for regular stable, 0.X.1–0.X.9 for numbered tests, and a test-slot suffix for hotfixes (0.6.3 → 0.6.31 → 0.6.4). See the [version and release policy](docs/RELEASE_VERSION_POLICY.md) for project-specific ordering, channel behavior, and hotfix continuation. Existing tags remain unchanged.

Stable releases retain vMAJOR.MINOR.PATCH and the stable updater's latest-release feed.
Experimental releases use test-1, test-2, … and the title **MoonlightHK Test N**;
they are GitHub prereleases and never marked Latest. Test builds use a numeric app
version (Test 1–3 are 0.5.3–0.5.5), with a separate test-channel number. Test updates are
notification-only; download manually. The Windows test installer shares the
existing MoonlightHK installation identity. Prefer the portable package for
isolated testing. Test 1–3 Android debug builds used ephemeral signing; 0.5.6 and subsequent signed test distribution builds use the same fixed certificate and package ID.

Installed update notifications still require end-to-end device validation. The 0.5.6 stable client ignores test prereleases; configurable channel selection is planned for Test 4. Offline checks are silent.
No unverified platform binary is relabeled as a supported release.

## Upstream projects and acknowledgements

MoonlightHK would not exist without the work of the original developers. Credit belongs to the upstream projects and their contributors.

| Project | Role in MoonlightHK |
| --- | --- |
| [Moonlight Qt](https://github.com/moonlight-stream/moonlight-qt) | Primary application and streaming client foundation |
| [Moonlight Common C](https://github.com/moonlight-stream/moonlight-common-c) | Upstream streaming protocol implementation, retained through the original pinned submodule |
| [Artemis Qt](https://github.com/wjbeckett/artemis) | Reference for Apollo-specific client features and request formats |
| [Artemis Android](https://github.com/ClassicOldSong/moonlight-android) | Separate native Android protocol and input reference; [experimental overlay](platforms/android/ARTEMIS_REVIEW.md) |
| [Apollo](https://github.com/ClassicOldSong/Apollo) | Host-side compatibility target |
| [Sunshine](https://github.com/LizardByte/Sunshine) | Host-side streaming compatibility target |
| [Vibepollo](https://github.com/Nonary/Vibepollo) | Reference for authenticated clipboard API and host permissions |

### Source revisions

- Moonlight Qt — [v6.2.0](https://github.com/moonlight-stream/moonlight-qt/releases/tag/v6.2.0), pinned at [`de2467e`](https://github.com/moonlight-stream/moonlight-qt/commit/de2467e433821664cdd2224aad8c89a625be1ad9)
- Artemis Qt — 0.6.7 development build, reference revision [`afe2de7`](https://github.com/wjbeckett/artemis/commit/afe2de7f2b24a2f6161f5672e8aa38450fa793ef)
- Original Artemis Android (Moonlight Noir) — [c5cf27f](https://github.com/ClassicOldSong/moonlight-android/tree/c5cf27f4dc822db0e863c4691e7a70c74bea977a), native input and decoder reference.
- Historical Test 1/2 Android build base: Moonlight Android 12.2, [ac38957](https://github.com/moonlight-stream/moonlight-android/tree/ac389578b6f2bfca107f21e6756355f48f56d81b).


The build scripts obtain the pinned Moonlight source and its original submodules, then apply the current cumulative [Build1.patch](Build1.patch). The bundled `Modified_Source_Snapshot.zip` is the original Build 1 reference snapshot; the cumulative patch is authoritative for subsequent builds. Artemis Qt is a reference for selected enhancements; its complete streaming core is not substituted for the current Moonlight core.

Additional provenance: [SOURCE_INFO.txt](SOURCE_INFO.txt). Corresponding source and original dependency license information: [THIRD_PARTY_SOURCES.md](THIRD_PARTY_SOURCES.md), [licenses](licenses/README.md).

## License

The project retains the upstream [GNU General Public License, version 3 (GPL-3.0)](LICENSE) and applicable original copyright notices. Original per-file permissions (including GPLv3-or-later terms and additional permissions) are preserved. Third-party dependencies retain their respective licenses. See [NOTICE.md](NOTICE.md) for credits and dated modifications, [CHANGELOG.md](CHANGELOG.md), and [licenses](licenses/README.md). Matching corresponding source must remain available without charge.

MoonlightHK is an independent, unofficial project and is not affiliated with, endorsed by, or an official release of Moonlight, Artemis, Apollo, or Sunshine.

## Contributing and security

See [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md) and the [release checklist](docs/RELEASE_CHECKLIST.md). Never submit private keys, access tokens or unredacted logs.

## 한국어 소개

정식 0.5.6은 Test 3(0.5.5)의 Thor 퀄컴 기능 동작 확인을 토대로 공개했습니다. Windows x64와 프로젝트 전용 키로 서명한 Android APK를 제공합니다. 테스트 1~3은 별도 프리릴리즈로 유지합니다. 모든 장치/호스트 기능 검증은 완료된 것이 아니며, 다음 테스트에서 업데이트 채널 선택과 통합 아이콘을 적용하고 기능 이식 후 Rust 전환을 진행합니다.

MoonlightHK는 최신 Moonlight의 스트리밍 엔진을 유지하면서 Artemis에서 참고한 Apollo 연동 기능을 단계적으로 추가하는 개인 개발 프로젝트입니다.

0.5.0 Windows x86-64 설치형·포터블 및 기존 개발 단계는 2026년 12월 28일 유지보수자의 완료 승인을 받았습니다. 공개 배포 조건 확인과 실제 0.5.1 업그레이드 검증은 별도 과제입니다. 0.5.1은 Windows 버전만 올린 업데이트 검증판이며 macOS, Windows x86, SteamOS/Linux, Android의 독립 빌드 준비 도구를 추가했습니다. 0.5.2에서는 프로젝트 자체 [도움말](docs/HELP.md)을 만들고 Discord 커뮤니티 버튼을 제거했습니다. 신규 플랫폼의 빌드와 실사용은 별도 검증이 필요합니다. GitHub 포크 네트워크에 연결되지 않은 독립 파생 프로젝트로 원본 저작권과 라이선스를 보존합니다.

[한국어 빌드 및 테스트 안내](README_KO.md) · [원본 소스 및 참조 정보](SOURCE_INFO.txt)
