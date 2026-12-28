# MoonlightHK

An unofficial, independent GPL-3.0 patch-based downstream using Moonlight Qt for desktop and Moonlight Android for native Android, with selected improvements from Artemis Qt and original Artemis Android. This is not a GitHub-linked fork or an official Moonlight/Artemis release.

**Stable baseline:** 0.5.2 (Windows x64). **Release staging:** 0.5.6 stable candidate from accepted Test 3 (0.5.5); publication requires successful combined CI and permanent Android signing.  

### Test 3 — Android feature restoration (0.5.5)
- [x] Test 3 Windows x64/Android CI and numbered release passed; Linux native compilation passed.
- [x] Pinned original Artemis Android/Noir base with its pinned Common C; retained original decoder and input options, quick menu, profiles, external-screen control, HUD/logging, custom video modes.
- [x] Common Android toolbar (host Quit App, update, help, settings), auto/portrait/landscape layout and Korean/English labels; native menus and mobile grid retained.
- [x] Maintainer reported Qualcomm features operate on AYN Thor (2026-12-28). This is functional acceptance, not measured latency or complete device certification.
- [ ] Verify ordinary Sunshine/Apollo compatibility, migration, controller focus, other restored features and decoder metrics.
- [ ] Configure the [shared Android distribution signing key](docs/ANDROID_SIGNING.md), complete 0.5.6 combined release CI.
- [ ] Next test: stable / test-until-stable / continuous test update preferences; unified Moonlight + mint HK logo across platforms.
- [ ] Restore OTP pairing only after security review; AI 3D remains excluded until model provenance is verified. Selectively port newer Moonlight Android fixes.
- [ ] Rust conversion, common theme system (Material 3 / Fluent / Glass / Classic), full controller UI and multi-display SunshineHK integration remain subsequent milestones.
- Test 2 (0.5.4) was published, but Thor testing found incomplete Qualcomm and Artemis feature integration. Test 3 is a corrective prerelease, not stable.

**Help / 도움말:** [MoonlightHK user guide](docs/HELP.md) · [한국어 빌드 및 테스트 안내](README_KO.md)

Maintained by Huyuka-Online with ChatGPT-assisted development. MoonlightHK retains upstream Moonlight's streaming engine and compatibility while integrating selected improvements from the three reference source snapshots: Moonlight Qt, Artemis Qt, and original Artemis Android. Test 3 Android builds from pinned original Artemis Android; Moonlight Android 12.2 was the Test 1/2 base.

## Current build

| Feature | Status |
| --- | --- |
| Moonlight Qt 6.2.0 streaming base | Integrated |
| Apollo virtual display request | Experimental; opt-in |
| Apollo application UUID forwarding | Experimental; opt-in |
| Separate settings, pairing credentials, and caches | Implemented |
| Korean localization for new settings | Implemented |
| Windows x86-64 portable build workflow | 0.5.1 published; 0.5.2 help/community maintenance |
| Separate x64 EXE installer | 0.5.1 published; 0.5.2 maintenance |
| In-app updater | Public GitHub release check, download, size/SHA-256 verification and user-confirmed interactive installation; awaiting 0.5.1 upgrade test |
| Project help and community links | Independent bilingual help; Discord community button removed pending server launch |
| Explicit host app quit action | User-verified in Build 1.1 |
| Bidirectional plain-text clipboard | Experimental; included in maintainer-approved 0.5.0 baseline, opt-in |

All Apollo-specific options are disabled by default. Launch options apply to new launches, and clipboard options apply to new streaming sessions on compatible paired hosts. The maintainer approved the Windows 0.5.0 development baseline on 2026-12-28. Broader device coverage and the actual cross-version upgrade remain to be verified.

## Downloads and testing

Windows builds are generated in [GitHub Actions](https://github.com/Huyuka-Online/MoonlightHK/actions) and assembled as separate [GitHub Release](https://github.com/Huyuka-Online/MoonlightHK/releases) assets. Reviewed versions listed in `release/approved-version.txt` are published from current main only after a successful build and both local and remote SHA-256/size checks. Other versions stay draft; published tags are never overwritten. See [release checklist](docs/RELEASE_CHECKLIST.md). The application version source is the patched `app/version.txt` (0.5.2 for stable Build 5; 0.5.3 for Test 1; 0.5.4 for Test 2). Historical stable asset names:

- `MoonlightHK-0.5.2-Windows-x64-Setup.exe` — interactive per-user installer
- `MoonlightHK-0.5.2-Windows-x64-Portable.zip` — standalone portable client
- `MoonlightHK-0.5.2-Source.tar.gz` — corresponding application source including pinned submodules and build scripts
- `SHA256SUMS.txt` — release file integrity checks

The installed application uses a dedicated installation folder and an independent installer ID. Existing installed MoonlightHK settings and pairing should survive upgrades; portable settings remain independent. Installer/updater are not digitally signed yet. No private access token, password or signing key is required.

Extract the complete artifact to a separate folder, then run `Run-Preview.cmd`. Pair with your host again if needed. In Build 1.1, **Quit App** is available in the selected host's app-list toolbar even when no running app ID is reported. Confirming it sends an authenticated quit request to that host; a successful response does not guarantee that the host has completed cleanup.

Build 2 adds manual clipboard send (**Ctrl+Alt+Shift+U**) and receive (**Ctrl+Alt+Shift+I**), plus optional focus-based synchronization. Only UTF-8 plain text up to 1 MiB is supported. The host must permit clipboard read/write for the paired client and active stream. Transfers are HTTPS with the paired host certificate; text is not logged or persisted by the client feature. Automatic sync can replace clipboard text; enable only if desired and avoid copying secrets. The existing Ctrl+Alt+Shift+V text-typing shortcut remains unchanged.

See [the Korean build and test guide](README_KO.md) for detailed instructions. The stable product name and version are **MoonlightHK 0.5.2**; Test 1 identifies itself separately; the pre-existing MoonlightHK settings namespace is deliberately retained.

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
- [x] Test 2 Android engineering APK and source bundle CI succeeded.
- [ ] Test 2 Windows compilation verification; macOS universal runner/compile; real-device testing for all new ports.
- [ ] Verify update from previous **Test 1** to **Test 2**, Windows settings/pairing retention and stable-channel isolation.
- [x] Test 2 staged source: paired Android app UUID lookup, per-axis trackpad sensitivity and Apollo fractional host display requests on Qt/Android.
- [ ] Test 2 compile/device validation; remaining quick menu, full fractional streaming precision, OTP pairing, Android clipboard and additional input/UI modes.
- [ ] Windows x86: dedicated 32-bit compiler, Qt/dependency and renderer build; no 32-bit binary yet.
- [ ] SteamOS/Linux AppImage packaging and both Gaming Mode and desktop validation; macOS signing/package checks.
- [ ] **Committed next phase: Rust migration** after feature integration and verification, preserving protocol and platform parity. Not merely a feasibility review; do not remove the working build until Rust replacements pass parity tests.

[Detailed platform roadmap](docs/PLATFORM_PLAN.md) · [Feature-port matrix and test criteria](docs/FEATURE_PORTS.md)

### Test releases

Stable releases retain vMAJOR.MINOR.PATCH and the stable updater's latest-release feed.
Experimental releases use test-1, test-2, … and the title **MoonlightHK Test N**;
they are GitHub prereleases and never marked Latest. Test builds use a numeric app
version (Test 1 is 0.5.3; Test 2 is 0.5.4), with a separate test-channel number. Test updates are
notification-only; download manually. The Windows test installer shares the
existing MoonlightHK installation identity. Prefer the portable package for
isolated testing. The Android debug key is ephemeral and may require reinstall.

The first startup notification can only be validated once a newer test is
published. Stable clients never consume test prereleases. Offline checks are silent.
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

테스트 2 후보(0.5.4)는 Android 앱 UUID, 트랙패드 가로/세로 감도 및 Qt/Android Apollo 소수점 화면 주사율 요청을 추가합니다. 테스트 1 검증 이후 릴리즈합니다. 현재 정식 기준은 0.5.2이며 테스트 1(앱 버전 0.5.3)에서 원본 Artemis Android의 네이티브 멀티터치, Qualcomm/MediaTek 디코더 실험 옵션과 데스크톱 터치 모드·해상도 배율, 양쪽 시작 업데이트 확인을 추가했습니다. 새 기능은 소스 구현과 실기 검증을 구분합니다. 테스트 릴리즈는 정식과 분리하고, 기능 통합 완료 후 Rust 전환을 본격 진행합니다.

MoonlightHK는 최신 Moonlight의 스트리밍 엔진을 유지하면서 Artemis에서 참고한 Apollo 연동 기능을 단계적으로 추가하는 개인 개발 프로젝트입니다.

0.5.0 Windows x86-64 설치형·포터블 및 기존 개발 단계는 2026년 12월 28일 유지보수자의 완료 승인을 받았습니다. 공개 배포 조건 확인과 실제 0.5.1 업그레이드 검증은 별도 과제입니다. 0.5.1은 Windows 버전만 올린 업데이트 검증판이며 macOS, Windows x86, SteamOS/Linux, Android의 독립 빌드 준비 도구를 추가했습니다. 0.5.2에서는 프로젝트 자체 [도움말](docs/HELP.md)을 만들고 Discord 커뮤니티 버튼을 제거했습니다. 신규 플랫폼의 빌드와 실사용은 별도 검증이 필요합니다. GitHub 포크 네트워크에 연결되지 않은 독립 파생 프로젝트로 원본 저작권과 라이선스를 보존합니다.

[한국어 빌드 및 테스트 안내](README_KO.md) · [원본 소스 및 참조 정보](SOURCE_INFO.txt)
