#!/usr/bin/env bash
# Local engineering build only; do not redistribute until macOS notices/signing are reviewed.
set -euo pipefail
root="$(cd "$(dirname "$0")/../.." && pwd)"
source_dir="$(cd "$1" && pwd)"
[[ "$(uname -s)" == Darwin ]]
[[ "$(qmake -query QT_VERSION)" == 6.11.2 ]]
[[ -f "$source_dir/moonlight-qt.pro" ]]
grep -q 'io.github.huyukaonline.MoonlightHK' "$source_dir/app/Info.plist"
[[ ! -e "$source_dir/hk-build" ]] || { echo "Use a fresh prepared source tree"; exit 1; }
(cd "$source_dir"; python3 setup-deps.py)
mkdir "$source_dir/hk-build"
cd "$source_dir/hk-build"
qmake "$source_dir/moonlight-qt.pro" QMAKE_APPLE_DEVICE_ARCHS="x86_64 arm64"
make -j"$(sysctl -n hw.logicalcpu)" release
app="$PWD/app/MoonlightHK.app"
test -d "$app"
macdeployqt "$app" "-qmldir=$source_dir/app/gui" -appstore-compliant
lipo -verify_arch x86_64 arm64 "$app/Contents/MacOS/MoonlightHK"
mkdir -p "$app/Contents/Resources/Notices"
cp "$root/LICENSE" "$root/NOTICE.md" "$root/THIRD_PARTY_SOURCES.md" "$app/Contents/Resources/Notices/"
cp -R "$root/licenses" "$app/Contents/Resources/Notices/"
echo "Local universal candidate: $app (unsigned/not notarized; not release approved)"
