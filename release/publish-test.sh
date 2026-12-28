#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-only
set -euo pipefail
[[ "$GITHUB_REF" == refs/heads/artemis-android-integration ]]
number=$(tr -d '[:space:]' < release/test-build.txt)
[[ "$number" =~ ^[1-9][0-9]{0,8}$ ]]
tag="test-$number"
version=$(sed -n '/^diff --git a\/app\/version.txt b\/app\/version.txt$/,/^diff --git /s/^+\([0-9][0-9]*\.[0-9][0-9]*\.[0-9][0-9]*\)$/\1/p' Build1.patch)
[[ "$version" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]]
head_is_current() {
  [[ "$(gh api "repos/$GH_REPO/git/ref/heads/artemis-android-integration" --jq .object.sha)" == "$GITHUB_SHA" ]]
}
head_is_current || { echo "Branch advanced; skip stale test release"; exit 0; }
if gh release view "$tag" >/dev/null 2>&1 ||
   gh api "repos/$GH_REPO/git/ref/tags/$tag" >/dev/null 2>&1; then
  echo "$tag already exists. Never overwrite a test tag/release; allocate the next number."
  exit 0
fi
# Source and binaries must be from these two matching workflow artifacts.
(cd candidate/windows; sha256sum -c SHA256SUMS.txt)
(cd candidate/android; sha256sum -c SHA256SUMS.txt)
test -s "candidate/windows/MoonlightHK-$version-Windows-x64-Setup.exe"
test -s "candidate/windows/MoonlightHK-$version-Windows-x64-Portable.zip"
test -s "candidate/windows/MoonlightHK-$version-Source.tar.gz"
test -s candidate/android/MoonlightHK-Android-Engineering-debug.apk
test -s candidate/android/MoonlightHK-Android-source.tar.gz
test -s candidate/android/MoonlightHK-Android-dependency-sources.tar.gz
test -s candidate/android/Java-dependency-notices.zip
grep -F "versionName='$version'" candidate/android/APK-METADATA.txt
python3 - "$version" "$number" <<'PY'
import sys, tarfile, zipfile
from pathlib import Path
v, n = sys.argv[1:]
pref = f"MoonlightHK-{v}"
root = Path("candidate")
with zipfile.ZipFile(root/"windows"/f"{pref}-Windows-x64-Portable.zip") as z:
    assert z.testzip() is None
    assert {"Moonlight.exe","LICENSE","NOTICE.md","portable.dat","THIRD_PARTY_SOURCES.md"} <= set(z.namelist())
with tarfile.open(root/"windows"/f"{pref}-Source.tar.gz") as t:
    p = f"{pref}-Source/"
    def read(name): return t.extractfile(p+name).read().decode()
    assert read("upstream/app/version.txt").strip() == v
    assert f"constexpr int TestBuild = {n};" in read("upstream/app/backend/autoupdatechecker.cpp")
with tarfile.open(root/"android"/"MoonlightHK-Android-source.tar.gz") as t:
    assert f"static final int TEST_BUILD = {n};" in t.extractfile("hk-android/app/src/main/java/com/limelight/HkUpdateChecker.java").read().decode()
    assert f"versionName \"{v}\"" in t.extractfile("hk-android/app/build.gradle").read().decode()
    assert "MoonlightHK commit: " + __import__("os").environ["GITHUB_SHA"] in t.extractfile("build-provenance/REVISIONS.txt").read().decode()
with (root/"windows"/f"{pref}-Windows-x64-Setup.exe").open("rb") as f:
    assert f.read(2) == b"MZ"
PY
mkdir dist-test
cp candidate/windows/MoonlightHK-"$version"-* dist-test/
cp candidate/android/MoonlightHK-Android-Engineering-debug.apk "dist-test/MoonlightHK-$version-Android-Debug.apk"
# Include the FULL verified Android engineering bundle, not just the APK.
(cd candidate/android; zip -q -0 -r "../../dist-test/MoonlightHK-$version-Android-Engineering.zip" .)
(cd dist-test; sha256sum ./* > SHA256SUMS.txt; sha256sum -c SHA256SUMS.txt)
notes=$(mktemp)
cat > "$notes" <<NOTES
## MoonlightHK Test $number ($version) / 테스트 $number

Test 3 switches the Android base to pinned original Artemis Android (Noir).
It restores the original input, vendor decoder and presentation features,
adds common update / host Quit App actions and auto / portrait / landscape
browsing. Device verification remains pending. AI 3D/model and OTP pairing
are excluded; Windows x64 changes are version/channel only.

Experimental prerelease; not a stable update. Windows x64 installer is unsigned.
Android APK is debug-signed and may require uninstall/reinstall between CI runs;
back up settings first. Windows test installer shares the MoonlightHK installation
identity; use the portable archive for isolated testing.

- Windows x64 Setup and Portable, matching source.
- Android Debug APK (four ABIs), full engineering ZIP with matching app and
  dependency sources, notices, signature metadata and hashes.
- Verify SHA256SUMS.txt. Windows x86, Linux/SteamOS and macOS are not included
  in this prerelease unless separately verified and packaged in a later test.
- Test-channel update checks are notification-only; download manually.
- See [feature review and testing](https://github.com/$GH_REPO/blob/$GITHUB_SHA/docs/FEATURE_PORTS.md).
- GPLv3; third-party license terms and copyright notices are preserved.
  Debug/unsigned engineering distribution is not production signing approval.
NOTES
cd dist-test
head_is_current || { echo "Branch advanced; skip stale test release"; exit 0; }
gh release create "$tag" ./* --draft --prerelease --target "$GITHUB_SHA" \
  --title "MoonlightHK Test $number" --notes-file "$notes"
release_id=$(gh api --paginate "repos/$GH_REPO/releases?per_page=100" --jq ".[] | select(.tag_name == \"$tag\" and .draft == true) | .id")
[[ "$release_id" =~ ^[0-9]+$ ]]
for file in *; do
  expected="sha256:$(sha256sum "$file" | cut -d' ' -f1)"
  size=$(stat -c '%s' "$file")
  matched=false
  for attempt in 1 2 3; do
    remote=$(gh api "repos/$GH_REPO/releases/$release_id" --jq ".assets[] | select(.name == \"$file\" and .state == \"uploaded\") | [.digest,.size] | @tsv")
    if [[ "$remote" == "$expected"$'\t'"$size" ]]; then matched=true; break; fi
    sleep 5
  done
  [[ "$matched" == true ]] || { echo "Remote integrity check failed: $file"; exit 1; }
done
head_is_current || { echo "Branch advanced; leave draft"; exit 0; }
[[ "$(gh api "repos/$GH_REPO/releases/$release_id" --jq .draft)" == true ]]
gh api --method PATCH "repos/$GH_REPO/releases/$release_id" -F draft=false -F prerelease=true -f make_latest=false --jq .html_url
[[ "$(gh api "repos/$GH_REPO/releases/$release_id" --jq '.draft == false and .prerelease == true')" == true ]]
echo "Published $tag, separately from stable releases."
