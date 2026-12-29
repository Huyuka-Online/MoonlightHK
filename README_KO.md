# MoonlightHK — [0.6.0 정식 릴리즈](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/v0.6.0)

## [테스트 8 / 0.6.2 — Rust 전환 2단계 (배포 완료)](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/test-8)

- 공통 스트리밍 설정 정책을 Rust로 이식: 자동 비트레이트 추천, 해상도/FPS 검증, 트랙패드 감도, 배율 및 소수 주사율 호스트 요청. PC·Android별 계산 정밀도와 허용 범위, 설정 키와 수동 비트레이트는 유지합니다. 설정 저장소·페어링·장치 지원 여부 검사·UI·코덱·스트리밍 경로는 그대로입니다.
- 기존 계산과 일치하는지 Rust, C++ 및 Java 실제 JNI 경로를 비교합니다(비교 102,000건). 소스 및 Android 4 ABI의 Rust 브리지 검증을 통과한 빌드만 공개합니다.
- [테스트 7](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/test-7)은 배포되었으며 2026-12-29 유지보수자가 실기 테스트 통과를 보고했습니다. 모든 기능/기기의 개별 검증을 의미하지는 않습니다. 테스트 8은 [배포 CI](https://github.com/Huyuka-Online/MoonlightHK/actions/runs/52430560529) 및 C++/JNI 기존 계산 비교 102,000건을 통과했습니다. 실기 확인은 아직 필요합니다.
- 정식 0.6.0 유지. macOS는 소스 동기화만 적용하며 Windows x86, Linux/SteamOS, macOS 배포는 별도 과제입니다.

## 테스트 7 / 0.6.1 — Rust 전환 1단계 (배포 및 실기 통과)

- [x] 0.6.0 UI는 유지보수자 실기 테스트를 통과했습니다. 세부 입력·스트리밍·업그레이드 검증은 별도입니다.
- [x] 공통 Rust 코어를 작성하여 Qt C++ 및 Android Java/JNI의 업데이트 버전 비교·채널·후보 선택·참가 상태 로직을 대체합니다. 기존 UI, 디코더, 터치/게임패드, 페어링, 서명 및 스트리밍 경로는 유지합니다.
- [x] Rust 네이티브 빌드 및 FFI/JNI 자동 테스트 통과, 테스트 7 배포 및 유지보수자 실기 통과 보고. Rustup/Python 필요, Rust 1.85.1 고정.
- [ ] 차기: 설정/구성 공통 코어, 입력 정책, 프로토콜/전송 단계 이식. UI 테마와 게임패드 전용 UI, 듀얼스크린 및 멀티모니터는 후속 로드맵.

## 0.6.0 — 정식 공개 완료

- [x] Android: 소프트웨어 업데이트 한국어·MoonlightHK 안내, 출처 유지, 세로/좁은 화면에서 왼쪽 슬라이드 서랍, 넓은 화면에서 중복 햄버거 숨김.
- [x] Windows x64/Qt: 설정 중 메인 햄버거 숨김, 넓은 설정에서 중복 카테고리 메뉴 숨김, 디스플레이 모드 및 시스템 단축키 캡처 콤보 폭·저장값 초기화 수정.
- [x] 버전 비교 및 Android versionCode 새 규칙 구현·자동 테스트 통과: 0.6.31 다음은 0.6.4. Android 0.6.0 versionCode 600000, 기존 배포 인증서 및 패키지 ID 검증 완료.
- [x] [Windows x64 설치형/포터블·서명 Android 정식 배포 CI](https://github.com/Huyuka-Online/MoonlightHK/actions/runs/52292937673)와 Linux 네이티브 컴파일 성공. APK 인증서, 소스 및 로컬/원격 무결성 검증 통과 후 [0.6.0 정식 릴리즈](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/v0.6.0) 공개 완료.
- [x] 유지보수자 0.6.0 UI 실기 테스트 완료 및 승인. 게임패드 포커스, 기존 설치본 업데이트, 스트리밍과 세부 기능은 별도 검증. macOS는 소스 동기화만 유지.

## 배포 버전 규칙 (Test 6 이후)

- `0.X.0`: 정식 (태그 `v0.X.0`).
- `0.X.1`~`0.X.9`: 테스트 (기존 태그 `test-N`, N은 계속 증가, 프리릴리즈).
- `0.X.TH`: 테스트 T에서 이어지는 정식 핫픽스 H (예: 0.6.3의 첫 핫픽스 0.6.31, 두 번째 0.6.32).
- 정식에도 핫픽스가 필요하면 현재 테스트 소스를 그대로 이어서 수정·검증·승인 후 핫픽스로 배포합니다. 이후 테스트는 0.6.31, 0.6.32 이후 0.6.4로 계속합니다. 표시 버전의 세 번째 숫자를 회차와 핫픽스 순번으로 해석하고, PC/Android 업데이트 비교 및 Android versionCode는 이 순서대로 처리하도록 0.6.0 후보에 구현했습니다. 실기 검증의 완료 여부는 별도로 기록합니다.
- 마지막 테스트 슬롯 `0.X.9`에 도달하면 예외 없이 다음 정식 `0.(X+1).0`으로 승격합니다. 2026-12-28 유지보수자의 상시 승인에 따라 별도 승인 요청은 생략하고, 정식 승인 마커와 테스트 번호 0을 설정한 후 CI·서명·해시·공개 파일 무결성 검증을 거쳐 배포합니다. 예: 0.5.9, 0.6.0 / 0.6.9, 0.7.0. 기존 릴리즈 및 테스트 태그는 변경하지 않습니다.

[상세 버전 및 배포 정책](docs/RELEASE_VERSION_POLICY.md)

## [테스트 6 (0.5.9) — 통합 UI](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/test-6)

- [x] Android 상단 햄버거 메뉴, PC 추가 및 프로필 아이콘, 세션 종료와 무관한 앱 종료 버튼 제거. 세로형은 카테고리 메뉴, 넓은 화면은 좌측 카테고리 목록 사용.
- [x] Android와 Qt PC의 8개 설정 분류 통일: 영상 및 디스플레이 / 오디오 / 입력 및 터치 / 게임패드 / 화면 및 UI / 호스트 및 네트워크 / 성능 및 고급 / 업데이트 및 정보.
- [x] Android의 기존 121개 설정 키·속성·기본값 보존, 퀄컴/네이티브 터치 코드 유지. 신규 항목 및 일부 영상 설정 제목 한국어 지원.
- [x] Windows x64 설치판/포터블, 공통 키 서명 Android APK 공개 및 배포 파일 검사 통과. Mac 공통 소스/버전 동기화와 소스 검증 통과, 실제 Mac 빌드는 보류. [Linux x64 네이티브 컴파일](https://github.com/Huyuka-Online/MoonlightHK/actions/runs/52281809259)도 통과(배포 패키지 아님).
- [ ] Thor 가로/세로, 게임패드 포커스, 설정/페어링 보존과 스트리밍 회귀 테스트. Windows/Steam Deck 실기 테스트. 전체 테마 개편, Rust 전환, x86/Linux 배포, 멀티디스플레이는 후속 작업.

## [테스트 5 (0.5.8)](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/test-5)
- [x] Android 앱과 런처 이름 MoonlightHK 복구. 최종 APK 이름, 공통 인증서, 패키지 ID 및 배포 파일 해시 검사 통과. Windows 서명 정책 유지.
- [x] [macOS 아키텍처별 엔지니어링 준비](https://github.com/Huyuka-Online/MoonlightHK/blob/macos-integration/platforms/macos/ENGINEERING.md): Intel/Apple Silicon 분리 빌드 및 소스 준비 검사 통과. [두 Mac 러너 모두 컴파일 시작 전 취소](https://github.com/Huyuka-Online/MoonlightHK/actions/runs/52268256804)되어 실제 빌드·배포는 보류. 앞으로 새 빌드마다 공통 소스·버전 및 macOS 전용 설정을 동기화하고 소스 검사는 유지. 임시 서명만 구성, Developer ID·공증·실기 검증 미완료.


## [테스트 4 (0.5.7) — 통합 업데이트·로고·입력](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/test-4)
- [x] 정식만 / 차기 정식까지 테스트 참가 / 테스트 계속 수신 설정, 시작 시 업데이트 확인, 해당 플랫폼의 상위 버전만 선택, 공통 서명 유지.
- [x] Moonlight 원형 모티브와 민트 HK 공통 로고 (Qt, 설치 프로그램, Android 적응형 아이콘).
- [x] Qt 터치패드 가로·세로 감도(50–200%), 단축키 안내 HUD 및 키보드·패드 토글, 앱 종료. Android 호스트 종료와 분리한 앱 종료 및 탐색 화면 A/B 매핑.
- [x] Windows x64·공통 서명 Android CI, 파일 해시 검증 및 Linux x64 네이티브 컴파일 성공. Test 4 프리릴리즈 공개.
- [ ] 실기 업데이트/설정 유지, 게임패드 포커스, 아이콘/HUD 확인. macOS 컴파일 보류(소스 동기화 유지) 및 x86/Linux 배포 패키지 미완료. 정식 브랜치는 0.5.6 유지.
- [ ] 완전한 게임패드 메뉴, M3/Fluent/Glass 테마, 남은 Artemis 및 최신 Moonlight 선별 이식, Windows x86/Linux/SteamOS/macOS 패키지, Rust 전환, SunshineHK 멀티디스플레이.
- 0.5.6에서 첫 테스트 참가는 Test 4를 수동 설치합니다. 설치판보다 높은 버전만 알리고, 정식 복귀형은 더 높은 정식판 설치 후 자동으로 정식 채널로 복귀합니다. Android/포터블은 릴리즈 페이지, Windows x64 설치판은 검증된 대화형 업데이트를 사용합니다.

## 테스트 3 (0.5.5) — Android 원본 기능 복원
- [x] Android는 Artemis(Moonlight Noir) 원본 c5cf27f와 고정 Common C c9994368 기반으로 전환. 데스크톱은 Moonlight Qt 6.2.0 유지, Artemis Qt는 기능 참고.
- [x] 원본 디코더·입력·빠른 메뉴·사용자 지정 해상도/비트레이트·HUD·프로필·보조 화면 제어 경로 보존.
- [x] 상단 호스트 앱 종료/업데이트/도움말/설정, 자동·세로·가로 선택, 한국어/영어 공통 메뉴.
- [x] Test 3 Windows x64·Android CI/릴리즈, Linux 네이티브 컴파일 성공.
- [x] 2026-12-28 유지보수자 AYN Thor Qualcomm 옵션 정상 동작 확인. 기능 동작 기준의 테스트 통과이며 모든 기능/지연시간 검증은 아님.
- [ ] Sunshine/Apollo/Vibepollo, 기타 코덱·장치 및 설정 이행 검증.
- [x] Android 공통 서명 키 등록 및 인증서 검증, Windows x64/Android 통합 CI 및 파일별 해시 확인 후 0.5.6 정식 공개.
- [x] Test 4에 업데이트 채널 옵션과 공통 HK 아이콘 소스 반영.
- [ ] OTP 페어링은 보안 검토, AI 3D는 모델 출처 검증 후 재개. 최신 원본 Moonlight Android 수정 사항 선별 이식.
- [ ] Rust 전환, 통합 테마 및 게임패드 UI, 듀얼스크린/멀티모니터와 가칭 SunshineHK는 이후 로드맵. 기본 호환성 기준은 Sunshine.
- 테스트 2는 공개되었으나 Thor에서 퀄컴·Artemis 이식 부족이 확인되어 테스트 3에서 개선. 0.5.6 정식 릴리즈로 승격 완료.


2026-12-28 / 정식 기준 0.5.6 · 프리릴리즈 Test 5 (0.5.8)

## 테스트 2 변경 사항 (이전 프리릴리즈)

- Android에서 새 실행 시 페어링된 호스트의 앱 목록에서 UUID를 검증하고 선택적으로 전송합니다. 숫자 ID와 기존 실행/재개 방식은 보존합니다.
- Android 가상 트랙패드의 가로·세로 감도 조절 (50–200%, 기본 100%).
- Qt/Android에서 59.94, 119.88, 239.76Hz Apollo 호스트 화면 요청을 추가합니다. 선택한 60/120/240 스트리밍 FPS와 일치할 때 새 실행에서만 적용하며, Common C의 스트리밍 FPS는 정수로 유지합니다. 완전한 소수점 스트리밍 정밀도는 별도 작업입니다.
- [테스트 1 프리릴리즈](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/test-1)는 Windows x64·Android와 해시 검증을 마치고 게시했습니다. Linux 네이티브 x64 컴파일도 성공했습니다. 테스트 2 Windows x64·Android 프리릴리즈도 공개되었으며 Test 3으로 대체했습니다. 테스트 1 태그와 정식 릴리즈는 변경하지 않습니다.

## 테스트 1 변경 사항

- 공통 Qt: 시작 시 업데이트 확인 및 알림, 네이티브 터치·펜 사용 여부, 50–100% 스트리밍 요청 해상도 배율.
- 별도 Android: 호스트 지원 시 네이티브 멀티터치, Qualcomm 펜스 및 MediaTek 디코더 실험 옵션. 모두 기본 OFF, 디코더 설정 실패 시 순정 설정 재시도.
- Android 메인 화면 시작 시 해당 채널의 Android APK가 있는 새 릴리즈를 알립니다.
- 정식 버전 태그와 테스트 test-1, test-2 등을 분리합니다. 테스트 업데이트는 자동 설치하지 않습니다. 테스트 1의 알림 확인은 테스트 2부터 가능합니다.
- 테스트 1 설치형은 기존 MoonlightHK 설치 ID를 공유합니다. 별도 실험은 포터블을 권장합니다. Android 디버그 서명은 CI마다 달라질 수 있어 재설치가 필요할 수 있습니다.
- Windows x86, macOS, SteamOS/Linux는 소스/빌드 준비 및 엔지니어링 검증을 구분하며, 실제 지원 여부를 빌드 성공과 실기 테스트 후 결정합니다.

[기능 비교 및 상세 로드맵](docs/FEATURE_PORTS.md) · [플랫폼 계획](docs/PLATFORM_PLAN.md)

## Build 5 변경 사항

- 앱의 도움말 및 오류 안내를 [MoonlightHK 전용 한국어/영어 도움말](docs/HELP.md)로 연결합니다.
- 프로젝트 Discord 서버 준비 전까지 커뮤니티 참가 버튼을 제거합니다. Discord Rich Presence는 별도 기능으로 유지합니다.
- 스트리밍 엔진, 기존 기능, 설치 ID 및 저장소는 변경하지 않습니다.

## Build 4 변경 사항

- Windows 앱 기능은 0.5.0과 동일하며 버전만 0.5.1로 변경했습니다. 실제 앱 내 업데이트를 검증하기 위한 버전입니다.
- 배포 파일별 개별 다운로드 링크 및 무결성 확인 이후 승인 버전 자동 게시를 추가했습니다.
- macOS/SteamOS·Linux/Android 독립 소스 준비와 Windows x86 툴체인 점검을 추가했습니다. 해당 플랫폼은 테스트용 준비 단계입니다. [플랫폼 준비 안내](platforms/README.md)

## Build 3 / 0.5.0 기존 기능

- 앱 표시 버전과 빌드·설치·릴리스 파일명은 패치된 `app/version.txt`의 버전으로 통일했습니다.
- 독립적인 사용자 전용 EXE 설치형과 기존 포터블을 함께 생성합니다. 설치 기본 경로는 `%LOCALAPPDATA%\Programs\MoonlightHK`이며 순정 Moonlight 및 포터블 폴더를 덮어쓰지 않습니다.
- 설치형에서는 독립 MoonlightHK 설정 및 페어링 저장소를 유지하는 업데이트를 목표로 합니다. 포터블 설정은 별도이며 자동으로 가져오지 않습니다.
- 앱 상단 업데이트 버튼에서 공개 GitHub Releases의 신버전을 확인하고, 설치형 x64의 경우 정확한 설치 파일을 다운로드합니다. GitHub 제공 SHA-256과 파일 크기를 검증하고 사용자가 **업데이트 설치**를 눌러야 설치를 시작합니다. 토큰, 자동 무인 설치, 인증서/서명 키를 사용하지 않습니다. 포터블은 릴리스에서 ZIP을 직접 내려받습니다.
- 기존 Build 2 클립보드 및 Build 1.1 앱 종료 기능을 유지합니다.
- Windows x64 컴파일과 패키징에 성공했으며 2026-12-28 유지보수자가 0.5.0까지 개발 및 실기 테스트 완료를 승인했습니다. 공개 배포 조건과 다음 버전으로의 실제 업데이트 검증은 별도이며 설치형은 코드 서명되지 않았습니다.

## 설치 및 배포

[GitHub Actions](https://github.com/Huyuka-Online/MoonlightHK/actions)에서 성공한 빌드의 distribution 아티팩트를 내려받습니다. [GitHub Releases](https://github.com/Huyuka-Online/MoonlightHK/releases)에는 승인 버전만 파일별 검증 이후 게시합니다. 아직 게시되지 않은 버전은 초안에 남습니다.

- [Windows x64 설치형](https://github.com/Huyuka-Online/MoonlightHK/releases/download/v0.5.6/MoonlightHK-0.5.6-Windows-x64-Setup.exe)
- [Windows x64 포터블](https://github.com/Huyuka-Online/MoonlightHK/releases/download/v0.5.6/MoonlightHK-0.5.6-Windows-x64-Portable.zip)
- [Android 서명 APK](https://github.com/Huyuka-Online/MoonlightHK/releases/download/v0.5.6/MoonlightHK-0.5.6-Android.apk) (ARM64, ARMv7, x86, x86-64)
- [Windows 대응 소스](https://github.com/Huyuka-Online/MoonlightHK/releases/download/v0.5.6/MoonlightHK-0.5.6-Source.tar.gz)
- [Android 소스·의존성 번들](https://github.com/Huyuka-Online/MoonlightHK/releases/download/v0.5.6/MoonlightHK-0.5.6-Android-Engineering.zip)
- [SHA256SUMS.txt](https://github.com/Huyuka-Online/MoonlightHK/releases/download/v0.5.6/SHA256SUMS.txt): 무결성 확인.

Android 정식 앱은 이전 Test 1~3 디버그 APK와 다른 패키지 ID를 사용합니다. 기존 앱의 설정 이전은 보장되지 않으므로 백업 후 필요한 경우 다시 페어링하세요. 이후 정식 및 서명 테스트는 동일한 서명과 패키지 ID를 공유합니다.

설치 프로그램의 서명이 준비되지 않았으므로 Windows에서 게시자 확인 경고가 나타날 수 있습니다. 신뢰할 수 있는 프로젝트의 릴리스와 SHA-256을 확인한 후 판단하세요. 안전 경고를 자동으로 우회하지 않습니다.

## 실기 검증 순서

0.5.0 개발 기준선은 유지보수자 승인 완료 상태입니다. 아래는 재현 가능한 검증 절차이며, 실제 0.5.1 업그레이드 및 설정·페어링 유지 검증은 Build 4에서 진행합니다.

1. 새 설치형을 설치하고 설정 및 페어링을 완료합니다. 순정 Moonlight 및 포터블 설정과 충돌하지 않는지 확인합니다.
2. 일반 스트리밍, 가상 디스플레이, UUID, 앱 종료, 클립보드를 테스트합니다.
3. 게시된 0.5.0 설치형에서 최신 버전을 확인합니다.
4. 0.5.1(Build 4)의 Windows 버전만 올려 새 릴리스를 빌드/게시한 다음 0.5.0에서 확인, 다운로드, 무결성 검증, 설치를 시험합니다.
5. 설치형 0.5.1 실행 시 설정, 호스트, 페어링이 유지되는지와 순정 Moonlight에 영향이 없는지 확인합니다.

## 클립보드 (Build 2)

- **텍스트 클립보드 동기화** 및 **창 포커스 변경 시 자동 동기화**는 기본값 OFF입니다.
- Ctrl+Alt+Shift+U: 로컬 텍스트 전송 / Ctrl+Alt+Shift+I: 원격 텍스트 수신 / 기존 Ctrl+Alt+Shift+V: 텍스트 입력.
- 호환 호스트의 페어링 인증서, 클립보드 읽기/쓰기 권한 및 활성 세션이 필요합니다. 텍스트 최대 1 MiB, 이미지/파일/서식은 미지원입니다. 민감한 정보를 복사할 때는 동기화를 비활성화하세요.
- 수동 전송으로 양방향을 검증한 다음 자동 모드를 시험하세요. 로컬 복사가 변경되면 수신 결과를 덮어쓰지 않습니다.

## 개발 및 로컬 빌드

Qt 6.12.0 MSVC x64, Visual Studio C++ 빌드 도구, Windows SDK, Git, Python, 7-Zip 및 Inno Setup 6이 필요합니다. Qt bin 폴더를 PATH에 추가합니다.

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\Prepare-Source.ps1
python .\Build-Source-Archive.py
powershell -NoProfile -ExecutionPolicy Bypass -File .\Build-Windows-x64.ps1
```

결과물은 `dist` 폴더에 생성됩니다. 릴리스의 Source.tar.gz에는 이미 패치된 upstream 전체 소스가 들어 있으므로 해당 압축에서 빌드할 때는 Prepare-Source를 다시 실행하지 않아도 됩니다. Git 메타데이터가 없는 소스 아카이브에서는 Build-Source-Archive 단계도 생략 가능합니다.

`Build1.patch`는 최초 빌드부터 유지한 누적 패치의 파일명이며 버전 번호가 아닙니다. 초기 역사 스냅샷 `Modified_Source_Snapshot.zip`은 최신 대응 소스가 아닙니다.

## 신규 플랫폼 준비 (Build 4)

Windows x64 업데이트 검증이 남아 있습니다. macOS Intel/Apple Silicon, Windows x86, SteamOS/Linux, Android 소스 준비 도구를 추가했습니다. Windows x86은 현대 Qt 및 의존성의 32비트 지원이 없어 별도 타당성 검토가 필요합니다. 자세한 계획은 [PLATFORM_PLAN.md](docs/PLATFORM_PLAN.md)를 참고하세요.

## 원본 소스와 라이선스

Moonlight Qt 6.2.0, Artemis Qt, 원본 Artemis Android 및 테스트 1/2의 Android 빌드 기반인 Moonlight Android 12.2와 Moonlight Common C의 정확한 출처를 [README](README.md), [SOURCE_INFO.txt](SOURCE_INFO.txt), [THIRD_PARTY_SOURCES.md](THIRD_PARTY_SOURCES.md)에 보존합니다. 원본 [GPL-3.0](LICENSE)과 각 의존성의 [라이선스](licenses/README.md)를 준수해야 합니다. 배포 전에 구성 파일과 의존성의 실제 라이선스 및 출처를 검토하세요. 비공식 독립 파생 프로젝트이며 GitHub 포크 네트워크로 연결된 저장소는 아닙니다. [NOTICE.md](NOTICE.md)에 원본 저작권 및 수정 이력을, [배포 체크리스트](docs/RELEASE_CHECKLIST.md)에 실제 배포 전 확인 항목을, [SECURITY.md](SECURITY.md)에 보안 신고 방법을 정리했습니다.
