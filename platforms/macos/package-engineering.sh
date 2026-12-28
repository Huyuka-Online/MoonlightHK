#!/usr/bin/env bash
# Only an engineering artifact; public release requires native dependency audit and device validation.
set -euo pipefail
root="$(cd "$(dirname "$0")/../.." && pwd)"
source_dir="$(cd "${1:?prepared source directory}" && pwd)"
out="${2:?artifact directory}"
[[ "$(uname -s)" == Darwin ]]
arch="${3:-$(uname -m)}"
case "$arch" in
    arm64) package_arch=arm64 ;;
    x86_64) package_arch=x64 ;;
    *) echo "Unsupported Mac architecture: $arch"; exit 1 ;;
esac
[[ "$(uname -m)" == "$arch" ]] || { echo "Expected native $arch runner"; exit 1; }
# Capture the exact architecture-aware source before archiving it.
python3 "$root/platforms/macos/prepare-native.py" "$source_dir"
[[ ! -e "$out" ]] || { echo "Artifact directory already exists"; exit 1; }
mkdir -p "$out"
out="$(cd "$out" && pwd)"
version="$(tr -d '\r\n' < "$source_dir/app/version.txt")"
[[ "$version" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]]
prefix="MoonlightHK-$version-macOS-$package_arch"
tmp="$(mktemp -d)"
mounted=0
cleanup() {
    if [[ "$mounted" == 1 ]]; then hdiutil detach "$tmp/mounted" || true; fi
    rm -rf "$tmp"
}
trap cleanup EXIT
mkdir -p "$tmp/build-provenance"
{
    echo "MoonlightHK commit: $(git -C "$root" rev-parse HEAD)"
    echo "Moonlight Qt commit: $(git -C "$source_dir" rev-parse HEAD)"
    git -C "$source_dir" submodule status --recursive
    git -C "$source_dir" status --short
    echo "Qt: $(qmake -query QT_VERSION)"
    xcodebuild -version
    sw_vers
    echo "Target architecture: $arch"
    uname -m
} > "$tmp/build-provenance/REVISIONS.txt"
git -C "$source_dir" diff --binary HEAD > "$tmp/build-provenance/prepared-source.diff"
cp -R "$root/platforms/macos" "$tmp/build-provenance/macos"
cp "$root/Build1.patch" "$root/platforms/prepare.py" "$root/LICENSE" "$root/NOTICE.md" "$root/THIRD_PARTY_SOURCES.md" "$tmp/build-provenance/"
cp -R "$root/licenses" "$tmp/build-provenance/"
tar --exclude='.git' -czf "$out/$prefix-Source.tar.gz" -C "$(dirname "$source_dir")" "$(basename "$source_dir")" -C "$tmp" build-provenance

bash "$root/platforms/macos/build-local.sh" "$source_dir" "$arch"
app="$source_dir/hk-build/app/MoonlightHK.app"
python3 "$root/platforms/macos/verify-app.py" "$app" "$version" "$arch" | tee "$out/MACH-O-AUDIT.txt"
cp "$source_dir/macos-dependencies.json" "$out/MACOS-DEPS.json"
cp "$tmp/build-provenance/REVISIONS.txt" "$out/BUILD-PROVENANCE.txt"

# Exact native dependency build recipe and gitlink revisions. Full dependency redistribution
# review still remains before a public release; see ENGINEERING.md.
deps="$tmp/qt-deps"
git init "$deps"
git -C "$deps" remote add origin https://github.com/moonlight-stream/moonlight-qt-deps.git
git -C "$deps" fetch --depth=1 origin 79621271459ebb945343f58d7acd6ad24d402c38
git -C "$deps" checkout --detach FETCH_HEAD
[[ "$(git -C "$deps" rev-parse HEAD)" == 79621271459ebb945343f58d7acd6ad24d402c38 ]]
git -C "$deps" archive --format=tar.gz --prefix=moonlight-qt-deps/ HEAD > "$out/MoonlightHK-macOS-Native-Build-Recipe.tar.gz"
git -C "$deps" ls-tree -r HEAD > "$out/NATIVE-SOURCE-REVISIONS.txt"
cp "$root/platforms/macos/ENGINEERING.md" "$out/README.md"

# Preserve application bundle symlinks and resource forks in both delivery formats.
mkdir -p "$tmp/dmg" "$tmp/mounted" "$tmp/zip-check"
ditto "$app" "$tmp/dmg/MoonlightHK.app"
ln -s /Applications "$tmp/dmg/Applications"
hdiutil create -volname "MoonlightHK $version $package_arch" -srcfolder "$tmp/dmg" -format UDZO -fs HFS+ "$out/$prefix.dmg"
hdiutil verify "$out/$prefix.dmg"
hdiutil attach "$out/$prefix.dmg" -readonly -nobrowse -mountpoint "$tmp/mounted"
mounted=1
codesign --verify --deep --strict "$tmp/mounted/MoonlightHK.app"
cmp "$app/Contents/MacOS/MoonlightHK" "$tmp/mounted/MoonlightHK.app/Contents/MacOS/MoonlightHK"
hdiutil detach "$tmp/mounted"
mounted=0
ditto -c -k --sequesterRsrc --keepParent "$app" "$out/$prefix.zip"
ditto -x -k "$out/$prefix.zip" "$tmp/zip-check"
codesign --verify --deep --strict "$tmp/zip-check/MoonlightHK.app"
cmp "$app/Contents/MacOS/MoonlightHK" "$tmp/zip-check/MoonlightHK.app/Contents/MacOS/MoonlightHK"
(cd "$out"; shasum -a 256 ./* > "$tmp/checksums"; mv "$tmp/checksums" SHA256SUMS.txt; shasum -a 256 -c SHA256SUMS.txt)
echo "Verified engineering DMG and ZIP: $out"
