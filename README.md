# MoonlightHK

An unofficial, independent patch-based downstream of Moonlight Qt (GPL-3.0), with selected Apollo compatibility features informed by Artemis Qt. This is not a GitHub-linked fork or an official Moonlight/Artemis release.

**Development status:** Build 5 / **0.5.2** (Windows x64 help and community-link maintenance release).  
**Help / 도움말:** [MoonlightHK user guide](docs/HELP.md) · [한국어 빌드 및 테스트 안내](README_KO.md)

Maintained by Huyuka-Online with ChatGPT-assisted development. MoonlightHK retains upstream Moonlight's streaming engine and compatibility while integrating selected improvements from Moonlight Qt and Artemis Qt after review.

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

Windows builds are generated in [GitHub Actions](https://github.com/Huyuka-Online/MoonlightHK/actions) and assembled as separate [GitHub Release](https://github.com/Huyuka-Online/MoonlightHK/releases) assets. Reviewed versions listed in `release/approved-version.txt` are published from current main only after a successful build and both local and remote SHA-256/size checks. Other versions stay draft; published tags are never overwritten. See [release checklist](docs/RELEASE_CHECKLIST.md). The single application version source is the patched `app/version.txt` (0.5.2 for Build 5). Asset names follow it:

- `MoonlightHK-0.5.2-Windows-x64-Setup.exe` — interactive per-user installer
- `MoonlightHK-0.5.2-Windows-x64-Portable.zip` — standalone portable client
- `MoonlightHK-0.5.2-Source.tar.gz` — corresponding application source including pinned submodules and build scripts
- `SHA256SUMS.txt` — release file integrity checks

The installed application uses a dedicated installation folder and an independent installer ID. Existing installed MoonlightHK settings and pairing should survive upgrades; portable settings remain independent. Installer/updater are not digitally signed yet. No private access token, password or signing key is required.

Extract the complete artifact to a separate folder, then run `Run-Preview.cmd`. Pair with your host again if needed. In Build 1.1, **Quit App** is available in the selected host's app-list toolbar even when no running app ID is reported. Confirming it sends an authenticated quit request to that host; a successful response does not guarantee that the host has completed cleanup.

Build 2 adds manual clipboard send (**Ctrl+Alt+Shift+U**) and receive (**Ctrl+Alt+Shift+I**), plus optional focus-based synchronization. Only UTF-8 plain text up to 1 MiB is supported. The host must permit clipboard read/write for the paired client and active stream. Transfers are HTTPS with the paired host certificate; text is not logged or persisted by the client feature. Automatic sync can replace clipboard text; enable only if desired and avoid copying secrets. The existing Ctrl+Alt+Shift+V text-typing shortcut remains unchanged.

See [the Korean build and test guide](README_KO.md) for detailed instructions. The visible product name and version are **MoonlightHK 0.5.2**; the pre-existing MoonlightHK settings namespace is deliberately retained.

## Roadmap

- [x] Establish a Moonlight Qt 6.2.0-based build system
- [x] Add initial experimental Apollo launch options
- [x] Verify Windows portable builds and initial real-device compatibility
- [x] Complete Build 2 / experimental clipboard synchronization milestone
- [x] Complete Build 3 / 0.5.0 Windows installer and in-app updater implementation; maintainer sign-off
- [ ] Evaluate quick menu, resolution scaling, fractional refresh rates, and OTP pairing
- [ ] Verify cross-version installer update and preservation of settings/pairing (0.5.0 to 0.5.1)
- [x] Prepare Build 4 / 0.5.1 Windows version-only patch and independent release automation
- [x] Add experimental source preparation for macOS, SteamOS/Linux and native Android, plus a Windows x86 toolchain probe
- [x] Validate source preparation jobs and the Windows x86 toolchain probe in CI
- [x] Build 5 / 0.5.2: project help and community-link cleanup
- [ ] Validate experimental native builds and real devices
- [ ] Evaluate native macOS builds (Intel and Apple Silicon)
- [x] Prepare an experimental Artemis Android-informed virtual display overlay on the pinned native Moonlight Android base
- [ ] Verify Android APK compilation and real-device Apollo/Sunshine behavior; then explore native touch input

See [platform preparation](platforms/README.md) and [the platform and upstream maintenance plan](docs/PLATFORM_PLAN.md). All platform and updater plans require verification before they are considered supported.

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

The build scripts obtain the pinned Moonlight source and its original submodules, then apply the current cumulative [Build1.patch](Build1.patch). The bundled `Modified_Source_Snapshot.zip` is the original Build 1 reference snapshot; the cumulative patch is authoritative for subsequent builds. Artemis Qt is a reference for selected enhancements; its complete streaming core is not substituted for the current Moonlight core.

Additional provenance: [SOURCE_INFO.txt](SOURCE_INFO.txt). Corresponding source and original dependency license information: [THIRD_PARTY_SOURCES.md](THIRD_PARTY_SOURCES.md), [licenses](licenses/README.md).

## License

The project retains the upstream [GNU General Public License, version 3 (GPL-3.0)](LICENSE) and applicable original copyright notices. Original per-file permissions (including GPLv3-or-later terms and additional permissions) are preserved. Third-party dependencies retain their respective licenses. See [NOTICE.md](NOTICE.md) for credits and dated modifications, [CHANGELOG.md](CHANGELOG.md), and [licenses](licenses/README.md). Matching corresponding source must remain available without charge.

MoonlightHK is an independent, unofficial project and is not affiliated with, endorsed by, or an official release of Moonlight, Artemis, Apollo, or Sunshine.

## Contributing and security

See [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md) and the [release checklist](docs/RELEASE_CHECKLIST.md). Never submit private keys, access tokens or unredacted logs.

## 한국어 소개

MoonlightHK는 최신 Moonlight의 스트리밍 엔진을 유지하면서 Artemis에서 참고한 Apollo 연동 기능을 단계적으로 추가하는 개인 개발 프로젝트입니다.

0.5.0 Windows x86-64 설치형·포터블 및 기존 개발 단계는 2026년 12월 28일 유지보수자의 완료 승인을 받았습니다. 공개 배포 조건 확인과 실제 0.5.1 업그레이드 검증은 별도 과제입니다. 0.5.1은 Windows 버전만 올린 업데이트 검증판이며 macOS, Windows x86, SteamOS/Linux, Android의 독립 빌드 준비 도구를 추가했습니다. 0.5.2에서는 프로젝트 자체 [도움말](docs/HELP.md)을 만들고 Discord 커뮤니티 버튼을 제거했습니다. 신규 플랫폼의 빌드와 실사용은 별도 검증이 필요합니다. GitHub 포크 네트워크에 연결되지 않은 독립 파생 프로젝트로 원본 저작권과 라이선스를 보존합니다.

[한국어 빌드 및 테스트 안내](README_KO.md) · [원본 소스 및 참조 정보](SOURCE_INFO.txt)
