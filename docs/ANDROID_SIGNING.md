# Android distribution signing (one-time maintainer setup)

Test 1–3 were CI-generated debug builds. Their application ID and ephemeral
signatures do not support a guaranteed in-place transition to signed releases.
Keep the debug app until its settings have been backed up; the distribution
APK has its own ID `io.github.huyukaonline.moonlighthk.unofficial`.
Pairing/settings migration from the debug build is not guaranteed.

## Set up the permanent signing key on the maintainer PC

Required: a Java JDK with keytool on PATH, GitHub CLI (gh) on PATH, and a GitHub
account authorized to set Actions secrets/variables in Huyuka-Online/MoonlightHK.
Run `gh auth login` if not already authenticated. From a trusted checkout run:

```powershell
powershell -NoProfile -File .\release\Initialize-AndroidSigning.ps1
```

Choose a strong password and confirm the upload. The script stores the private
PKCS12 keystore in `%LOCALAPPDATA%\MoonlightHK-Signing\MoonlightHK.p12`.
Back up the keystore and password securely in separate locations. Keep these
outside the repository, chat, and cloud artifact uploads. The public certificate
SHA-256 can be shared. Secrets are passed to gh through standard input rather
than command arguments. Never rotate the signing key casually: installed Android
apps require their existing signing identity to update.

The signing step receives only the two repository Actions secrets
`HK_ANDROID_KEYSTORE_B64`, `HK_ANDROID_KEYSTORE_PASSWORD`; the public pinned
certificate is the repository Actions variable `HK_ANDROID_CERT_SHA256`.
The unsigned release APK is built first, then signed with apksigner using the
fixed alias moonlighthk. The build fails closed if secrets or certificate are
missing or mismatched. No key is stored in code/artifacts. Debug engineering
artifacts are not release assets. Stable and numbered test distributions use
the same signing path, application ID and monotonically increasing versionCode.
Versions must increase across all channels; the updater must never recommend
a downgrade. Current app channel selection is compile-time; the configurable
three-policy updater is the next development milestone.

Windows EXE remains unsigned; both channels share installer identity. Android
distribution signing is independent of Windows Authenticode.

## 한국어

최초 한 번만 위 스크립트를 본인 PC에서 실행하고 키 파일과 암호를 별도
백업하세요. Test 3 디버그 앱과 정식 앱의 ID가 달라 재설치/재페어링이
필요할 수 있습니다. 정식 및 이후 테스트는 동일 인증서와 ID를 사용합니다.
개인 키/비밀번호는 절대 저장소나 채팅에 공유하지 않습니다.
