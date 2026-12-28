#!/usr/bin/env bash
# Local engineering build: ad-hoc signed, no Developer ID or notarization.
set -euo pipefail
root="$(cd "$(dirname "$0")/../.." && pwd)"
source_dir="$(cd "${1:?prepared source directory}" && pwd)"
[[ "$(uname -s)" == Darwin ]]
arch="${2:-$(uname -m)}"
case "$arch" in arm64|x86_64) ;; *) echo "Unsupported Mac architecture: $arch"; exit 1 ;; esac
[[ "$(uname -m)" == "$arch" ]] || { echo "Expected native $arch runner"; exit 1; }
python3 "$root/platforms/macos/prepare-native.py" "$source_dir"
[[ "$(qmake -query QT_VERSION)" == 6.11.2 ]]
[[ -f "$source_dir/moonlight-qt.pro" ]]
grep -q 'io.github.huyukaonline.MoonlightHK' "$source_dir/app/Info.plist"
[[ ! -e "$source_dir/hk-build" ]] || { echo "Use a fresh prepared source tree"; exit 1; }
python3 "$root/platforms/macos/fetch-deps.py" "$source_dir"
mkdir "$source_dir/hk-build"
cd "$source_dir/hk-build"
qmake "$source_dir/moonlight-qt.pro" QMAKE_APPLE_DEVICE_ARCHS="$arch"
make -j"$(sysctl -n hw.logicalcpu)" release
app="$PWD/app/MoonlightHK.app"
test -d "$app"
# Include resources before deployment/signing so the enclosing signature covers them.
mkdir -p "$app/Contents/Resources/Notices"
cp "$root/LICENSE" "$root/NOTICE.md" "$root/THIRD_PARTY_SOURCES.md" "$root/platforms/macos/ENGINEERING.md" "$app/Contents/Resources/Notices/"
cp -R "$root/licenses" "$app/Contents/Resources/Notices/"
cp -R "$root/hk-core/licenses" "$app/Contents/Resources/Notices/hk-rust"
macdeployqt "$app" "-qmldir=$source_dir/app/gui" -appstore-compliant -codesign=-
# Finalize the outer seal; macdeployqt signs the nested frameworks/plugins.
codesign --force --sign - --timestamp=none "$app"
lipo -verify_arch "$arch" "$app/Contents/MacOS/MoonlightHK"
[[ "$(lipo -archs "$app/Contents/MacOS/MoonlightHK")" == "$arch" ]]
codesign --verify --deep --strict --verbose=2 "$app"
echo "Local native $arch engineering candidate: $app (ad hoc only, not notarized)"
