#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Render version-specific, English-first bilingual release notes."""
import argparse
import re
from pathlib import Path

HEADINGS = ("English changes", "English notes", "Korean changes", "Korean notes")

def sections(content):
    parts = re.split(r"^## (.+)$", content, flags=re.M)
    if parts[0].strip() or tuple(parts[1::2]) != HEADINGS:
        raise ValueError("Each version requires English changes/notes and Korean changes/notes")
    blocks = [part.strip() for part in parts[2::2]]
    if any(not part for part in blocks):
        raise ValueError("Empty release note section")
    if any(sum(line.startswith("- ") for line in blocks[i].splitlines()) < 2 for i in (0, 2)):
        raise ValueError("Each language needs at least two concrete change bullets")
    if re.search(r"[가-힣]", blocks[0] + blocks[1]) or not all(re.search(r"[가-힣]", blocks[i]) for i in (2, 3)):
        raise ValueError("English and Korean must be separate")
    return blocks

def render(repo, tag, version, sha, assets, content):
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo):
        raise ValueError("Invalid repository")
    if not re.fullmatch(r"\d+\.\d+\.\d+", version) or not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ValueError("Invalid version or commit")
    test = re.fullmatch(r"test-([1-9]\d*)", tag)
    if not test and tag != "v" + version:
        raise ValueError("Tag/version mismatch")
    pre = "MoonlightHK-" + version
    debug = pre + "-Android-Debug.apk" in assets
    apk = pre + ("-Android-Debug.apk" if debug else "-Android.apk")
    expected = [pre + "-Windows-x64-Setup.exe", pre + "-Windows-x64-Portable.zip", apk,
                pre + "-Source.tar.gz", pre + "-Android-Engineering.zip", "SHA256SUMS.txt"]
    if sorted(assets) != sorted(expected):
        raise ValueError("Release assets do not exactly match the download links")
    en_changes, en_notes, ko_changes, ko_notes = sections(content)
    base = f"https://github.com/{repo}"
    download = f"{base}/releases/download/{tag}/"
    source = f"{base}/blob/{sha}/"
    channel_en = f"Test {test[1]} · prerelease (not a stable update)" if test else "Stable release"
    channel_ko = f"테스트 {test[1]} · 프리릴리즈 (정식 업데이트 아님)" if test else "정식 릴리즈"
    en_labels = ("Windows x64 Installer (EXE)", "Windows x64 Portable (ZIP)",
                 "Android debug APK" if debug else "Android signed APK (four ABIs)",
                 "Corresponding Windows source (tar.gz)", "Android engineering bundle (source, dependencies, notices, signature metadata)",
                 "SHA-256 checksums")
    ko_labels = ("Windows x64 설치형 (EXE)", "Windows x64 무설치형 (ZIP)",
                 "Android 디버그 APK" if debug else "Android 전용 키 서명 APK (4개 ABI)",
                 "Windows 대응 소스 (tar.gz)", "Android 엔지니어링 묶음 (소스·의존성·라이선스·서명 메타데이터)",
                 "SHA-256 체크섬")
    dl_en = "\n".join(f"- [{label}]({download}{asset})" for label, asset in zip(en_labels, expected))
    dl_ko = "\n".join(f"- [{label}]({download}{asset})" for label, asset in zip(ko_labels, expected))
    signing_en = ("Android is debug-signed; the signing key may differ across CI runs. Back up settings; reinstall/re-pair if needed. "
                  "Update checks are notification-only; download manually." if debug else
                  "Android uses the fixed MoonlightHK distribution certificate and package ID. Older CI debug APKs are separate installations; back up settings and pair again if needed.")
    signing_ko = ("Android 디버그 서명 키는 CI마다 다를 수 있습니다. 설정을 백업하고 필요 시 재설치·재페어링하세요. 업데이트 알림 후 수동 다운로드가 필요합니다." if debug else
                  "Android는 MoonlightHK 공통 배포 인증서와 패키지 ID를 사용합니다. 이전 CI 디버그 APK는 별도 설치본이므로 필요 시 설정 백업 후 재페어링하세요.")
    if not debug:
        # The 0.5.6 stable does not yet have the runtime test-channel selector.
        if version == "0.5.6":
            signing_en += " Update checks are notification-only; download manually."
            signing_ko += " 업데이트 확인은 알림 전용이며 수동 다운로드가 필요합니다."
        else:
            signing_en += " Update channels offer only newer versions; portable Windows and Android use the release downloads."
            signing_ko += " 업데이트 채널은 더 새로운 버전만 제안합니다. Windows 포터블과 Android는 릴리즈 파일로 업데이트합니다."
    detail_en = f"Further implementation details: [version changelog]({source}CHANGELOG.md) · [feature review and testing]({source}docs/FEATURE_PORTS.md) · [Windows help guide]({source}docs/HELP.md)."
    detail_ko = f"세부 구현 및 검증 내용: [해당 버전 변경 이력]({source}CHANGELOG.md) · [기능 검토 및 테스트]({source}docs/FEATURE_PORTS.md) · [Windows 사용 도움말]({source}docs/HELP.md)."
    if tuple(map(int, version.split("."))) >= (0, 6, 0):
        detail_en += f" [Version policy]({source}docs/RELEASE_VERSION_POLICY.md)."
        detail_ko += f" [버전 정책]({source}docs/RELEASE_VERSION_POLICY.md)."
    upstream = "[Moonlight Qt](https://github.com/moonlight-stream/moonlight-qt), [Artemis Qt](https://github.com/wjbeckett/artemis), [original Artemis Android](https://github.com/ClassicOldSong/moonlight-android)"
    return f"""# MoonlightHK {version} — {channel_en}

## English

### Downloads

{dl_en}

### Changes

{en_changes}

{detail_en}

### Notes

{en_notes}

- Windows x64 installer is unsigned. Verify SHA-256 before installing.
- {signing_en}
- Only the individually linked assets are distributed. No Windows x86, Linux/SteamOS or macOS package in this release; compilation/source preparation does not establish runtime support.

### Source and credits

Independent unofficial project based on or informed by {upstream}. GPLv3; third-party license terms and original copyrights are preserved. See [NOTICE]({source}NOTICE.md) and [third-party source information]({source}THIRD_PARTY_SOURCES.md).

---

# MoonlightHK {version} — {channel_ko}

## 한국어

### 다운로드

{dl_ko}

### 변경 사항

{ko_changes}

{detail_ko}

### 참고 사항

{ko_notes}

- Windows x64 설치 프로그램은 미서명입니다. 설치 전 SHA-256 체크섬을 확인하세요.
- {signing_ko}
- 위에 링크된 파일만 배포합니다. 이번 릴리즈에는 Windows x86, Linux/SteamOS, macOS 패키지가 없습니다. 소스 준비 및 컴파일 성공이 실기 동작을 보장하지는 않습니다.

### 소스 및 출처

{upstream} 기반 또는 참고로 개발한 독립 비공식 프로젝트입니다. GPLv3 및 각 서드파티 라이선스와 원 저작권 표기를 유지합니다. [저작권 및 출처]({source}NOTICE.md)와 [서드파티 소스 안내]({source}THIRD_PARTY_SOURCES.md)를 참고하세요.
"""

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--repo", required=True)
    p.add_argument("--tag", required=True)
    p.add_argument("--version", required=True)
    p.add_argument("--commit", required=True)
    p.add_argument("--assets-dir", required=True, type=Path)
    p.add_argument("--notes-dir", type=Path, default=Path(__file__).parent / "notes")
    args = p.parse_args()
    note = args.notes_dir / (args.version + ".md")
    content = note.read_text(encoding="utf-8")
    print(render(args.repo, args.tag, args.version, args.commit,
                 [x.name for x in args.assets_dir.iterdir() if x.is_file()], content), end="")

if __name__ == "__main__":
    main()
