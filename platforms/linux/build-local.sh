#!/usr/bin/env bash
# Local engineering build only; install the pinned upstream AppImage dependencies first.
set -euo pipefail
root="$(cd "$(dirname "$0")/../.." && pwd)"
source_dir="$(cd "$1" && pwd)"
[[ "$(uname -s)" == Linux && "$(uname -m)" == x86_64 ]]
command -v qmake6 >/dev/null
command -v linuxdeploy-x86_64.AppImage >/dev/null
command -v linuxdeploy-plugin-qt-x86_64.AppImage >/dev/null
pkg-config --exists openssl sdl2 SDL2_ttf opus libavcodec libavutil libswscale
grep -q 'TARGET = moonlighthk' "$source_dir/app/app.pro"
[[ ! -e "$source_dir/build" ]] || { echo "Use a fresh prepared source tree"; exit 1; }
# Stage required known notices before upstream linuxdeploy scans/packages the AppDir.
python3 - "$source_dir" "$root" <<'PY'
from pathlib import Path
import sys
script = Path(sys.argv[1]) / "scripts/build-appimage.sh"
text = script.read_text()
needle = 'export QML_SOURCES_PATHS=$SOURCE_ROOT/app/gui'
if text.count(needle) != 1:
    raise SystemExit("Review upstream AppImage script")
import shlex
root = shlex.quote(sys.argv[2])
stage = ('mkdir -p "$DEPLOY_FOLDER/usr/share/doc/moonlighthk"\n'
         f'cp {root}/LICENSE {root}/NOTICE.md {root}/THIRD_PARTY_SOURCES.md "$DEPLOY_FOLDER/usr/share/doc/moonlighthk/"\n'
         f'cp -R {root}/licenses "$DEPLOY_FOLDER/usr/share/doc/moonlighthk/"\n')
script.write_text(text.replace(needle, stage + needle))
PY
cd "$source_dir"
export CI_VERSION="$(cat app/version.txt)"
bash scripts/build-appimage.sh
find "$source_dir/build/installer-release" -maxdepth 1 -name '*.AppImage' -print
echo "Local candidate only; review ELF, actual notice/source coverage and Steam Deck behavior before distribution."
