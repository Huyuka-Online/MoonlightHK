# MoonlightHK Help / 도움말

MoonlightHK is an independent, unofficial streaming client based on Moonlight Qt with selected Apollo-compatible features. This guide covers the currently distributed Windows x64 client. macOS, Linux/SteamOS, Windows x86 and Android are still in preparation, not supported downloads.

MoonlightHK는 Moonlight Qt 기반의 비공식 독립 스트리밍 클라이언트입니다. 이 문서는 현재 배포 중인 Windows x64 기준입니다. 다른 플랫폼은 아직 준비 단계입니다.

[Downloads / 다운로드](https://github.com/Huyuka-Online/MoonlightHK/releases) · [Release changes / 변경 이력](../CHANGELOG.md) · [한국어 개발 안내](../README_KO.md)

## Contents / 목차

- [Setup / 설치 및 연결](#setup)
- [Updating / 업데이트](#updating)
- [Apollo features / Apollo 연동](#apollo-features)
- [Controls / 조작 및 단축키](#controls)
- [Troubleshooting / 문제 해결](#troubleshooting)
- [Hardware decoding / 하드웨어 디코딩](#hardware-decoding)
- [Gamepad mapping / 게임패드](#gamepad-mapping)
- [Project and support / 프로젝트 및 지원](#project-and-support)

## Setup

### 설치 및 연결

1. 호스트 PC에 호환되는 Sunshine, Apollo 또는 Vibepollo를 설치·설정합니다. MoonlightHK에는 호스트 서버가 포함되지 않습니다.
2. [릴리스](https://github.com/Huyuka-Online/MoonlightHK/releases)에서 Windows x64 설치형 EXE 또는 포터블 ZIP을 받습니다. 포터블은 전체 압축을 풀고 Run-Preview.cmd를 실행합니다. 설치 프로그램은 아직 코드 서명되지 않았으므로 다운로드 출처와 SHA-256을 확인하세요.
3. 처음에는 호스트와 클라이언트를 같은 로컬 네트워크에 연결합니다. 호스트가 목록에 없다면 PC 추가 버튼을 눌러 해당 호스트의 IP 주소를 직접 넣습니다.
4. 호스트를 선택하고 화면에 나타난 PIN을 호스트의 웹 관리 UI에서 입력합니다. 자신의 호스트인지 확인한 뒤 페어링합니다.
5. 호스트의 앱 목록에서 Desktop, 게임 또는 호스트가 정의한 앱을 선택합니다. 테스트는 기본 해상도, 60 fps 이하, 보수적인 비트레이트로 시작하여 점차 올리는 것을 권장합니다.

### Setup (English)

1. Configure a compatible Sunshine, Apollo or Vibepollo host. MoonlightHK does not include a host server.
2. Download the Windows x64 EXE or ZIP from the project's releases. Extract the entire portable ZIP and run Run-Preview.cmd. The installer is unsigned; verify its origin and SHA-256.
3. Start on the same local network. If discovery fails, add the host by its IP address.
4. Select the host and enter the displayed PIN in the host's web management UI. Pair only with your intended host.
5. Select an app and start streaming. Begin with modest resolution, frame rate and bitrate.

## Updating

### 업데이트

- 설치형: 상단 업데이트 버튼에서 업데이트를 확인하고, **설치 파일 다운로드** 후 **업데이트 설치**를 선택합니다. 파일 크기와 GitHub의 SHA-256 다이제스트 확인이 끝나야 설치할 수 있습니다. 설치는 사용자 확인을 거치며 실행 중인 앱을 닫습니다.
- 포터블: 릴리스에서 새 ZIP 전체를 받습니다. 기존 폴더와 설정은 백업하고 이전 버전 DLL과 섞이지 않도록 별도 폴더에서 시험합니다.
- 순정 Moonlight와 MoonlightHK는 설정 및 페어링 저장소가 독립적입니다. 설치형의 버전 간 설정 유지가 목표이지만 사용자 기기에서 추가 확인이 필요합니다. 갱신 후 버전, 호스트 목록, 페어링, 스트리밍을 확인하세요.
- 해시가 다르거나 업데이트가 실패하면 설치하지 말고 공식 MoonlightHK 릴리스에서 다시 확인합니다.

### Updating (English)

Use the toolbar update button, download the verified installer and select **Install update**. File size and SHA-256 must match the GitHub release metadata. Installation is interactive and closes the client. Portable builds are updated manually: back up the existing folder, extract the new ZIP separately, and avoid mixing binaries. Installed settings should carry over between MoonlightHK versions; verify pairing and streaming after updating. Never install a package with a failed integrity check.

## Apollo features

### Apollo 연동

- **가상 디스플레이 요청**과 **호스트가 제공한 앱 UUID 전송**은 호환되는 Apollo 계열 호스트용 실험 기능입니다. 기본값은 OFF이며, 새 앱 실행 시 적용됩니다.
- 가상 화면은 호스트가 만듭니다. 실제 생성 여부는 스트리밍 중 호스트 OS의 디스플레이 설정 또는 호스트 관리 화면에서 확인합니다. 스트리밍을 끝낸 뒤에도 호스트 앱이 남아 있다면 해당 호스트 앱 목록의 **Quit App (앱 종료)**를 선택합니다. 종료 요청이 성공해도 호스트 정리가 즉시 끝나지 않을 수 있습니다.
- 텍스트 클립보드는 호환 호스트에서 클립보드 읽기·쓰기 권한과 활성 세션이 필요합니다. 수동 전송부터 테스트하세요. UTF-8 일반 텍스트만 최대 1 MiB 지원합니다. 자동 동기화는 기본 OFF이며 기존 클립보드 내용을 바꿀 수 있으므로 비밀 정보 복사는 피합니다.

### Apollo features (English)

Virtual display and host-provided app UUID are experimental, opt-in options for compatible hosts and take effect on new launches. Verify the host's actual virtual display while streaming. **Quit App** sends a separate host application termination request; cleanup may take time. Experimental clipboard sync requires an active session and host permissions, and supports only plain UTF-8 text up to 1 MiB. Automatic sync is optional, can replace clipboard text, and should be disabled when handling secrets.

## Controls

| Shortcut / 단축키 | Action / 기능 |
| --- | --- |
| Ctrl+Alt+Shift+Q | Disconnect streaming / 스트리밍 연결 종료 |
| Ctrl+Alt+Shift+V | Type clipboard text / 클립보드 텍스트 입력 |
| Ctrl+Alt+Shift+U | Send local clipboard text (experimental) / 로컬 텍스트 전송 |
| Ctrl+Alt+Shift+I | Receive host clipboard text (experimental) / 호스트 텍스트 수신 |
| Ctrl+Alt+Shift+S | Toggle statistics overlay / 통계 오버레이 전환 |

Disconnecting the stream is not necessarily the same as quitting the host application. Use **Quit App** separately if you intend to close the remote app.

연결 종료와 호스트의 앱 종료는 다를 수 있습니다. 원격 앱까지 끝내려면 별도로 **Quit App**을 사용하세요.

## Troubleshooting

| 증상 / Symptom | 먼저 확인할 항목 / First checks |
| --- | --- |
| 호스트가 보이지 않음 / Host missing | 동일 LAN, IP 수동 추가, 호스트 실행 및 방화벽 규칙 / Same LAN, manual IP, host service and firewall |
| PIN 페어링 실패 / Pairing fails | 올바른 호스트 웹 UI인지 확인, 새 PIN 시도 / Correct host UI, retry with a fresh PIN |
| 연결은 되나 화면이 검음 / Black screen | 호스트 캡처 대상 및 GPU, 가상 화면 생성 여부 / Host capture target, GPU and virtual display |
| 끊김·지연 / Stutter or lag | 유선 연결 또는 안정적인 Wi-Fi, 낮은 비트레이트·해상도·FPS, 통계 오버레이 / Stable connection, lower bitrate/resolution/FPS, statistics |
| 세션 종료 뒤 앱이 남음 / App stays running | Quit App 확인 후 호스트에서 상태 확인 / Send Quit App and check the host |
| 클립보드 실패 / Clipboard fails | 호스트 권한, 실험 기능 ON, 새 세션 / Host permissions, opt-in setting and new session |
| 업데이트 실패 / Update fails | 릴리스 버전, 연결, 파일 해시 확인 / Release version, connectivity and file integrity |

외부 접속은 신뢰할 수 있는 VPN 등의 안전한 네트워크 구성을 우선 고려하세요. 문제 해결을 위해 호스트 관리 UI를 인터넷에 그대로 공개하거나 방화벽 전체를 끄지 마세요.

For remote access, prefer a trusted secure network such as a VPN. Do not expose the host administration UI to the public internet or disable the firewall as a troubleshooting step.

## Hardware decoding

### 하드웨어 디코딩

- 먼저 GPU 드라이버와 기기의 지원 코덱을 확인합니다.
- 디코더는 자동에서 테스트하고, 검은 화면이나 끊김이 있다면 기본 H.264와 낮은 해상도·프레임부터 비교합니다. HEVC, AV1 또는 HDR 설정은 호스트와 클라이언트가 모두 지원할 때 시험합니다.
- 소프트웨어 디코딩은 원인 분리를 위한 임시 비교 수단입니다. CPU 부하와 지연이 증가할 수 있습니다.
- Linux/XWayland 안내가 나타나는 경우 네이티브 Wayland 또는 X11 환경을 비교할 수 있습니다. MoonlightHK Linux 배포는 아직 준비 단계입니다.

### Hardware decoding (English)

Check GPU drivers and supported codecs. Start with automatic decoding and H.264 at modest resolution and frame rate; test HEVC, AV1 and HDR only when both ends support them. Software decoding can isolate hardware-decoder problems but may be slower. On Linux, XWayland limitations may warrant testing native Wayland or X11; the MoonlightHK Linux distribution is not yet released.

## Gamepad mapping

### 게임패드

먼저 로컬 OS에서 게임패드가 정상 인식되는지 확인하고, 스트리밍을 다시 연결합니다. 버튼이 반대로 입력된다면 설정의 A/B 및 X/Y 전환 옵션을 확인하세요. 미매핑 패드는 SDL 게임패드 매핑과 호스트 가상 컨트롤러 설정도 확인해야 합니다. 복수 매핑 프로그램이 중복 입력을 만드는지 점검합니다. 별도의 MoonlightHK 게임패드 매퍼는 아직 제공하지 않습니다.

### Gamepad mapping (English)

Confirm the controller works locally and reconnect. Check A/B and X/Y swap settings for reversed buttons. Unmapped devices may require an SDL controller mapping or host virtual-controller configuration. Check for duplicate input from multiple remapping tools. A separate MoonlightHK gamepad mapper is not currently available.

## Project and support

MoonlightHK 전용 Discord 커뮤니티는 아직 운영하지 않습니다. 원본 프로젝트의 커뮤니티는 MoonlightHK 지원 창구가 아닙니다. 공개 문의 창구가 준비되기 전에는 로그를 공개 게시하지 마세요. 보안 문제는 [보안 정책](../SECURITY.md)을 따릅니다.

There is no MoonlightHK Discord community yet. Upstream communities are not support channels for this derivative. Do not publish unredacted logs, host addresses, PINs, tokens or private keys. See the [security policy](../SECURITY.md) for security reports.

**Upstream references / 원본 참조 자료** (for the original projects, not MoonlightHK-specific support):

- [Moonlight Qt](https://github.com/moonlight-stream/moonlight-qt) and [Moonlight documentation](https://github.com/moonlight-stream/moonlight-docs/wiki)
- [Artemis Qt](https://github.com/wjbeckett/artemis)
- [Apollo](https://github.com/ClassicOldSong/Apollo), [Sunshine](https://github.com/LizardByte/Sunshine), [Vibepollo](https://github.com/Nonary/Vibepollo)
- [Credits and modifications / 저작권 및 수정사항](../NOTICE.md) · [GPL-3.0](../LICENSE) · [Third-party sources](../THIRD_PARTY_SOURCES.md)

MoonlightHK is not affiliated with or endorsed by the upstream projects.
