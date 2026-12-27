# MoonlightHK

An unofficial, personal streaming client based on Moonlight Qt, bringing selected Artemis-inspired features to modern Moonlight releases.

**Development status:** Experimental Build 2 (Windows x86-64). Build 1 connected successfully; Build 1.1 host app quit was verified by the user. Build 2 compiled successfully; device testing is pending.  
**한국어:** [빌드 및 테스트 안내](README_KO.md)

MoonlightHK is maintained by Huyuka-Online with ChatGPT-assisted development. The goal is to retain upstream Moonlight's streaming engine and compatibility while gradually adding useful Apollo-oriented client features.

## Current build

| Feature | Status |
| --- | --- |
| Moonlight Qt 6.2.0 streaming base | Integrated |
| Apollo virtual display request | Experimental; opt-in |
| Apollo application UUID forwarding | Experimental; opt-in |
| Separate settings, pairing credentials, and caches | Implemented |
| Korean localization for new settings | Implemented |
| Windows x86-64 portable build workflow | Build 1, 1.1 and 2 compiled successfully |
| Explicit host app quit action | User-verified in Build 1.1 |
| Bidirectional plain-text clipboard | Experimental Build 2; opt-in, manual shortcuts and optional focus-based sync |

All Apollo-specific options are disabled by default. Launch options apply to new launches, and clipboard options apply to new streaming sessions on compatible paired hosts. Functionality and performance still require real-device testing.

## Downloads and testing

During development, Windows portable builds are published as [GitHub Actions artifacts](https://github.com/Huyuka-Online/MoonlightHK/actions), when the workflow succeeds. The package name follows the build number in the patched application window title (for example, `MoonlightHK-Build2-Windows-x64.zip`). The upstream version remains separate. Older artifacts retain their original filenames. Stable releases will be considered after testing.

Extract the complete artifact to a separate folder, then run `Run-Preview.cmd`. Pair with your host again if needed. In Build 1.1, **Quit App** is available in the selected host's app-list toolbar even when no running app ID is reported. Confirming it sends an authenticated quit request to that host; a successful response does not guarantee that the host has completed cleanup.

Build 2 adds manual clipboard send (**Ctrl+Alt+Shift+U**) and receive (**Ctrl+Alt+Shift+I**), plus optional focus-based synchronization. Only UTF-8 plain text up to 1 MiB is supported. The host must permit clipboard read/write for the paired client and active stream. Transfers are HTTPS with the paired host certificate; text is not logged or persisted by the client feature. Automatic sync can replace clipboard text; enable only if desired and avoid copying secrets. The existing Ctrl+Alt+Shift+V text-typing shortcut remains unchanged.

See [the Korean build and test guide](README_KO.md) for detailed instructions. The executable currently uses the temporary development name **Moonlight Apollo Preview**.

## Roadmap

- [x] Establish a Moonlight Qt 6.2.0-based build system
- [x] Add initial experimental Apollo launch options
- [ ] Verify Windows portable builds and real-device compatibility
- [ ] Test experimental clipboard synchronization; evaluate quick menu, resolution scaling, fractional refresh rates, and OTP pairing
- [ ] Build 3 target: Windows x86-64 EXE installer alongside the portable artifact, with an independent installation identity and in-place upgrades that preserve MoonlightHK settings and pairing
- [ ] Evaluate native macOS builds (Intel and Apple Silicon)
- [ ] Explore a separate Android client based on Moonlight Android, including native touch input

Future platform and feature plans are not a guarantee of support. Installer and upgrade behavior must be tested before distribution; in-app automatic updates are a separate possible future feature.

## Upstream projects and acknowledgements

MoonlightHK would not exist without the work of the original developers. Credit belongs to the upstream projects and their contributors.

| Project | Role in MoonlightHK |
| --- | --- |
| [Moonlight Qt](https://github.com/moonlight-stream/moonlight-qt) | Primary application and streaming client foundation |
| [Moonlight Common C](https://github.com/moonlight-stream/moonlight-common-c) | Upstream streaming protocol implementation, retained through the original pinned submodule |
| [Artemis Qt](https://github.com/wjbeckett/artemis) | Reference for Apollo-specific client features and request formats |
| [Apollo](https://github.com/ClassicOldSong/Apollo) | Host-side compatibility target |
| [Sunshine](https://github.com/LizardByte/Sunshine) | Host-side streaming compatibility target |
| [Vibepollo](https://github.com/Nonary/Vibepollo) | Reference for authenticated clipboard API and host permissions |

### Source revisions

- Moonlight Qt — [v6.2.0](https://github.com/moonlight-stream/moonlight-qt/releases/tag/v6.2.0), pinned at [`de2467e`](https://github.com/moonlight-stream/moonlight-qt/commit/de2467e433821664cdd2224aad8c89a625be1ad9)
- Artemis Qt — 0.6.7 development build, reference revision [`afe2de7`](https://github.com/wjbeckett/artemis/commit/afe2de7f2b24a2f6161f5672e8aa38450fa793ef)

The build scripts obtain the pinned Moonlight source and its original submodules, then apply the current cumulative [Build1.patch](Build1.patch). The bundled `Modified_Source_Snapshot.zip` is the original Build 1 reference snapshot; the cumulative patch is authoritative for subsequent builds. Artemis Qt is a reference for selected enhancements; its complete streaming core is not substituted for the current Moonlight core.

Additional provenance: [SOURCE_INFO.txt](SOURCE_INFO.txt).

## License

The project retains the upstream [GNU General Public License, version 3 (GPL-3.0)](LICENSE) and applicable original copyright notices. Third-party dependencies retain their respective licenses.

MoonlightHK is an independent, unofficial project and is not affiliated with, endorsed by, or an official release of Moonlight, Artemis, Apollo, or Sunshine.

## 한국어 소개

MoonlightHK는 최신 Moonlight의 스트리밍 엔진을 유지하면서 Artemis에서 참고한 Apollo 연동 기능을 단계적으로 추가하는 개인 개발 프로젝트입니다.

현재 Windows x86-64 포터블 버전을 우선 검증하고 있으며, 안정화 이후 설치형 Windows 버전, macOS 및 별도 Android 클라이언트를 검토할 예정입니다.

[한국어 빌드 및 테스트 안내](README_KO.md) · [원본 소스 및 참조 정보](SOURCE_INFO.txt)
