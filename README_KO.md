# Moonlight Apollo Preview — Build 1.1

2026-12-27 / Windows x64 전용 실험판 / 수정 소스 및 빌드 키트

## Build 1.1 변경 사항

- 호스트 앱 목록의 상단 툴바에 항상 표시되는 **앱 종료(Quit App)** 버튼을 추가했습니다.
- 표시되는 실행 중 앱 ID와 무관하게 사용자가 확인한 경우에만 선택한 온라인·페어링 호스트에 기존 인증된 종료 요청을 보냅니다. 성공 응답은 요청의 수락만 의미하며 실제 종료 및 가상 화면 복원은 호스트에서 확인해야 합니다.
- Build 1은 컴파일과 호스트 연결 및 자동 종료 실기 테스트에 성공했습니다. Build 1.1의 새 버튼은 실기 검증 대기 중입니다.

## Build 1 변경 사항

- Moonlight Qt 6.2.0 원본 기반. 스트리밍 엔진·렌더러·코덱·공식 moonlight-common-c, 인증 및 HTTPS 검증은 변경하지 않았습니다.
- Artemis Qt 0.6.7-dev의 요청 형식을 참고해 Apollo 가상 디스플레이 요청 및 앱 UUID 전달을 독립된 설정으로 추가했습니다.
- Apollo 실험적 기능 두 가지는 초기값 OFF입니다. 새 실행(launch)이며 NVIDIA GameStream 호스트가 아닌 경우에만 적용됩니다. UUID는 호스트 목록에 정상적인 UUID가 있을 때만 숫자 앱 ID와 함께 전달합니다. 실행 재개(resume)에는 추가하지 않습니다. 요청 거부 시 자동 재시도하지 않습니다.
- 순정 Moonlight와 QSettings 조직/앱 이름, 페어링 인증서, 로그 이름 및 캐시를 분리했습니다.
- 설정 UI에 한국어 번역을 추가했습니다. 순정 릴리스와 혼동을 막기 위해 업데이트 알림을 비활성화했습니다.
- Windows MSI 생성은 건너뜁니다. 기존 Moonlight 설치와 충돌할 수 있는 MSI를 설치하지 마세요.

## 패키지 구성

- `Modified_Source_Snapshot.zip`: 최초 Build 1의 수정된 전체 소스 스냅샷(하위 모듈 및 의존성 제외). 코드 검토용이며, 이후 변경 사항은 누적 `Build1.patch`를 기준으로 합니다.
- `Build1.patch`: 원본 커밋에 적용하는 수정 사항.
- 나머지 스크립트와 숨김 `.github` 폴더: 자동 빌드용입니다.

## GitHub Actions로 실행 파일 만들기 (권장)

1. GitHub에 빈 저장소를 만듭니다. 개인 저장소도 가능합니다.
2. 이 ZIP을 압축 해제한 전체 내용(숨김 폴더 **.github** 포함)을 저장소 **최상위**에 커밋합니다.
3. Actions 탭에서 **Moonlight Apollo Preview - Build 1 (Windows x64)**를 선택합니다.
4. **Run workflow**를 누릅니다. 첫 커밋에 빌드가 이미 시작되었다면 기다리면 됩니다.
5. 성공하면 Artifacts의 **Moonlight-Apollo-Preview-Build1-Windows-x64**를 다운로드해 압축을 별도 폴더에 해제합니다.
6. **Run-Preview.cmd**로 실행합니다. 최초 사용에는 Apollo 호스트를 다시 페어링해야 합니다.
7. 설정의 **Apollo (실험적 기능)**에서 한 항목씩 켜서 테스트합니다. 해당 설정은 전역이며, 호환 Apollo 호스트에서만 켜세요.

빌드 작업은 공식 Qt 버전과 Windows 빌드 스크립트를 기준으로 구성했습니다. Build 1의 Windows 자동 빌드는 성공했습니다. Build 1.1은 새 빌드 및 실기 검증이 필요합니다.

## 로컬 Windows 빌드 (선택)

Visual Studio C++ 빌드 도구 + Windows SDK, Git, 7-Zip, Qt 6.12.0 MSVC x64, PowerShell이 필요합니다. Qt x64 bin 폴더를 PATH에 추가하고 공백 없는 경로에 키트를 풀어 PowerShell에서 실행합니다.

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\Prepare-Source.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File .\Build-Windows-x64.ps1
```

결과: `upstream\build\deploy-x64-release\`

원본 ZIP에는 Git 하위 모듈과 일부 Windows 의존성이 없으므로 그대로 컴파일하지 않습니다. 준비 스크립트가 정확한 원본 커밋과 하위 모듈을 받아 패치를 적용합니다. 기존 upstream 폴더가 있으면 덮어쓰지 않고 중단합니다. 다운로드는 GitHub 및 공식 의존성 서버 접속이 필요합니다.

## 실기 검증 순서

1. 둘 다 OFF: 호스트 추가/페어링, 일반 데스크톱 스트림, 종료 및 재개.
2. 가상 디스플레이만 ON: Apollo에서 앱을 새로 실행했을 때 가상 화면 생성 및 해제 확인.
3. UUID만 ON: 앱 목록 갱신 뒤 일반 실행 확인. UUID가 없는 서버는 숫자 ID로 실행.
4. 둘 다 ON: Apollo에서 새 실행.
5. 두 항목 OFF로 복구하고 일반 호스트 호환성 및 순정 Moonlight 설정 유지 확인.
6. 기존 Moonlight 6.2.0 대비 H.264/HEVC/D3D11, 컨트롤러, 창/전체화면 및 입력 지연을 동일 설정으로 비교.

## 아직 미이식

클립보드 동기화, 퀵 메뉴, 서버 명령, OTP 페어링, 해상도 스케일링, 소수점 주사율, 입력 전용 모드. Android 작업은 이 Windows 키트에 포함하지 않습니다.

## 출처 및 라이선스

Moonlight Qt(https://github.com/moonlight-stream/moonlight-qt)와 Artemis Qt(https://github.com/wjbeckett/artemis)에 기반한 비공식 개인 테스트용 개선판입니다. 원본 GPL 라이선스와 저작권 표시를 보존합니다. 정확한 커밋은 SOURCE_INFO.txt 및 Prepare-Source.ps1에 있습니다.
