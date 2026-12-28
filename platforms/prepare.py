"""Prepare isolated experimental platform source trees; never builds/publishes binaries."""
import argparse
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "release"))
from version_policy import version_code as hk_version_code, validate_channel
QT_REPO = "https://github.com/moonlight-stream/moonlight-qt.git"
QT_REV = "de2467e433821664cdd2224aad8c89a625be1ad9"
ANDROID_REPO = "https://github.com/ClassicOldSong/moonlight-android.git"
ANDROID_REV = "c5cf27f4dc822db0e863c4691e7a70c74bea977a"
ANDROID_CORE_REV = "c999436858471dfefa7617af3b7dc03ec1644ce4"
ANDROID_ID = "io.github.huyukaonline.moonlighthk"
DESKTOP_ID = "io.github.huyukaonline.MoonlightHK"


def run(*args, cwd=None):
    subprocess.run(args, cwd=cwd, check=True)


def output(*args, cwd=None):
    return subprocess.check_output(args, cwd=cwd, text=True).strip()


def clone_pinned(repo, revision, target):
    if target.exists():
        raise SystemExit(f"Refusing to overwrite {target}; use a new directory")
    target.parent.mkdir(parents=True, exist_ok=True)
    run("git", "init", str(target))
    run("git", "config", "core.autocrlf", "false", cwd=target)
    run("git", "config", "core.whitespace", "cr-at-eol", cwd=target)
    run("git", "remote", "add", "origin", repo, cwd=target)
    run("git", "fetch", "--depth", "1", "origin", revision, cwd=target)
    run("git", "checkout", "--detach", "FETCH_HEAD", cwd=target)
    if output("git", "rev-parse", "HEAD", cwd=target) != revision:
        raise SystemExit("Unexpected upstream commit")
    run("git", "submodule", "update", "--init", "--recursive", cwd=target)


def replace_once(path, old, new):
    text = path.read_text(encoding="utf-8")
    if text.count(old) != 1:
        raise RuntimeError(f"Expected exactly one occurrence of {old!r} in {path}")
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


def apply_qt_patch(target):
    patch = (ROOT / "Build1.patch").read_bytes().replace(b"\r\n", b"\n")
    for args in (("apply", "--check", "--binary"), ("apply", "--binary")):
        subprocess.run(["git", *args], cwd=target, input=patch, check=True)
    run("git", "diff", "--check", cwd=target)


def current_version():
    patch = (ROOT / "Build1.patch").read_text(encoding="utf-8")
    hunk = patch.split("diff --git a/app/version.txt b/app/version.txt", 1)[1].split("diff --git", 1)[0]
    matches = re.findall(r"^\+(\d+\.\d+\.\d+)$", hunk, re.M)
    if len(matches) != 1:
        raise RuntimeError("Cannot determine the version from the authoritative patch")
    return matches[0]


def prepare_macos(source):
    pro = source / "app/app.pro"
    replace_once(pro, "    TARGET = Moonlight\n", "    TARGET = MoonlightHK\n")
    plist = source / "app/Info.plist"
    replace_once(plist, "<key>CFBundleExecutable</key>\n\t<string>Moonlight</string>",
                 "<key>CFBundleExecutable</key>\n\t<string>MoonlightHK</string>")
    replace_once(plist, "<key>CFBundleDisplayName</key>\n\t<string>Moonlight</string>",
                 "<key>CFBundleDisplayName</key>\n\t<string>MoonlightHK</string>")
    replace_once(plist, "com.moonlight-stream.Moonlight", DESKTOP_ID)
    replace_once(plist, "Moonlight uses the local network", "MoonlightHK uses the local network")


def prepare_linux(source):
    pro = source / "app/app.pro"
    replace_once(pro, "    TARGET = moonlight\n", "    TARGET = moonlighthk\n")
    replace_once(pro, "deploy/linux/com.moonlight_stream.Moonlight.desktop",
                 f"deploy/linux/{DESKTOP_ID}.desktop")
    replace_once(pro, "deploy/linux/com.moonlight_stream.Moonlight.appdata.xml",
                 f"deploy/linux/{DESKTOP_ID}.appdata.xml")
    replace_once(pro, "icons.files = res/moonlight.svg", "icons.files = res/moonlighthk.svg")
    shutil.copyfile(source / "app/res/moonlight.svg", source / "app/res/moonlighthk.svg")
    path = source / "app/deploy/linux"
    (path / f"{DESKTOP_ID}.desktop").write_text(
        "[Desktop Entry]\nName=MoonlightHK\nComment=Unofficial streaming client\n"
        "Exec=moonlighthk\nIcon=moonlighthk\nTerminal=false\nType=Application\n"
        "Categories=Qt;Game;Network;RemoteAccess;\n", encoding="utf-8")
    (path / f"{DESKTOP_ID}.appdata.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<component type="desktop-application"><id>{DESKTOP_ID}</id>'
        '<metadata_license>CC0-1.0</metadata_license>'
        '<project_license>GPL-3.0-only</project_license>'
        '<name>MoonlightHK</name><summary>Unofficial streaming client</summary>'
        '<description><p>An independent patch-based downstream of Moonlight Qt.</p></description>'
        f'<launchable type="desktop-id">{DESKTOP_ID}.desktop</launchable>'
        '<url type="homepage">https://github.com/Huyuka-Online/MoonlightHK</url>'
        '<url type="help">https://github.com/Huyuka-Online/MoonlightHK/blob/main/docs/HELP.md</url>'
        '</component>\n', encoding="utf-8")
    main = source / "app/main.cpp"
    for line in ('    app.setDesktopFileName("com.moonlight_stream.Moonlight");',
                 '    qputenv("SDL_VIDEO_WAYLAND_WMCLASS", "com.moonlight_stream.Moonlight");',
                 '    qputenv("SDL_VIDEO_X11_WMCLASS", "com.moonlight_stream.Moonlight");'):
        replace_once(main, line, line.replace("com.moonlight_stream.Moonlight", DESKTOP_ID))
    build = source / "scripts/build-appimage.sh"
    data = build.read_text(encoding="utf-8")
    if data.count("/usr/bin/moonlight") != 2:
        raise RuntimeError("Review upstream AppImage launch paths")
    build.write_text(data.replace("/usr/bin/moonlight", "/usr/bin/moonlighthk"), encoding="utf-8")


def prepare_android(source, version):
    # Test 3 changes the Android base, not the desktop Qt base. Check the
    # exact recursively pinned fork core rather than guessing from the ZIP.
    core = source / "app/src/main/jni/moonlight-core/moonlight-common-c"
    if output("git", "rev-parse", "HEAD", cwd=core) != ANDROID_CORE_REV:
        raise RuntimeError("Unexpected Artemis Android native core")
    patch = ROOT / "platforms/android/Artemis-noir-test3.patch"
    run("git", "apply", "--check", str(patch), cwd=source)
    run("git", "apply", str(patch), cwd=source)
    test4_patch = ROOT / "platforms/android/Artemis-noir-test4.patch"
    run("git", "apply", "--check", str(test4_patch), cwd=source)
    run("git", "apply", str(test4_patch), cwd=source)
    test5_patch = ROOT / "platforms/android/Artemis-noir-test5.patch"
    run("git", "apply", "--check", str(test5_patch), cwd=source)
    run("git", "apply", str(test5_patch), cwd=source)
    test6_patch = ROOT / "platforms/android/Artemis-noir-test6.patch"
    run("git", "apply", "--check", str(test6_patch), cwd=source)
    run("git", "apply", str(test6_patch), cwd=source)
    ui_fix_patch = ROOT / "platforms/android/Artemis-noir-ui-fix.patch"
    run("git", "apply", "--check", str(ui_fix_patch), cwd=source)
    run("git", "apply", str(ui_fix_patch), cwd=source)
    main = source / "app/src/main"
    # Do not redistribute binaries or model weights whose exact sources have
    # not been established, or fork-branded launcher/store artwork.
    for directory in (main / "jni/moonlight-core/libopus",
                      main / "jni/moonlight-core/openssl", source / "store-assets"):
        shutil.rmtree(directory)
    for file in (main / "assets/midas-midas-v2-w8a8.tflite",
                 main / "java/com/limelight/utils/Stereo3DRenderer.java",
                 main / "java/com/limelight/utils/ReflectivePaddingInt8Minimal.java",
                 main / "res/drawable-xhdpi/atv_banner.png"):
        file.unlink()
    for icon in (main / "res").glob("mipmap-*/ic_launcher*.png"):
        icon.unlink()
    gradle = source / "app/build.gradle"
    version_code = hk_version_code(version)
    replace_once(gradle, 'versionName "0.5.5"', f'versionName "{version}"')
    replace_once(gradle, "versionCode = 5005", f"versionCode = {version_code}")
    number = int((ROOT / "release/test-build.txt").read_text())
    validate_channel(version, number, "test" if number else "candidate")
    checker = main / "java/com/limelight/HkUpdateChecker.java"
    replace_once(checker, "static final int TEST_BUILD = 3;", f"static final int TEST_BUILD = {number};")
    # Preserve the tested non-minified Java behavior for signed distributions.
    replace_once(gradle, "minifyEnabled true", "minifyEnabled false")
    # Keep the original license and surviving dependency notices. The Gradle
    # task obtains only the SHA-256-pinned Moonlight mobile-deps v4 binaries.


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("platform", choices=["macos", "linux", "android"])
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    target = args.output.resolve()
    if args.platform == "android":
        clone_pinned(ANDROID_REPO, ANDROID_REV, target)
        prepare_android(target, current_version())
    else:
        clone_pinned(QT_REPO, QT_REV, target)
        apply_qt_patch(target)
        if args.platform == "macos":
            prepare_macos(target)
        else:
            prepare_linux(target)
    run(sys.executable, str(ROOT / "hk-core/copy_source.py"), str(target / "hk-core"))
    if args.platform == "android":
        shutil.copytree(target / "hk-core/licenses", target / "app/src/main/assets/hk-rust-notices")
    run("git", "diff", "--check", cwd=target)
    print(f"Prepared {args.platform}: {target}; NOT a verified build or release")


if __name__ == "__main__":
    main()
