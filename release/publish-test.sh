#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-only
set -euo pipefail
case "$GITHUB_REF" in
  refs/heads/main) branch=main; prerelease=false ;;
  refs/heads/artemis-android-integration) branch=artemis-android-integration; prerelease=true ;;
  *) exit 1 ;;
esac
number=$(tr -d '[:space:]' < release/test-build.txt)
[[ "$number" =~ ^(0|[1-9][0-9]{0,8})$ ]]
version=$(sed -n '/^diff --git a\/app\/version.txt b\/app\/version.txt$/,/^diff --git /s/^+\([0-9][0-9]*\.[0-9][0-9]*\.[0-9][0-9]*\)$/\1/p' Build1.patch)
[[ "$version" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]]
if [[ "$prerelease" == true ]]; then
    python3 release/version_policy.py "$version" --channel test --test-number "$number"
    tag="test-$number"
    title="MoonlightHK Test $number"
else
    python3 release/version_policy.py "$version" --channel stable --test-number "$number"
    [[ "$(tr -d '[:space:]' < release/approved-version.txt)" == "$version" ]] ||
        { echo "Stable $version not approved; no release published"; exit 0; }
    tag="v$version"
    title="MoonlightHK $version"
fi
head_is_current() {
  [[ "$(gh api "repos/$GH_REPO/git/ref/heads/$branch" --jq .object.sha)" == "$GITHUB_SHA" ]]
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
test -s candidate/android/MoonlightHK-Android.apk
test -s candidate/android/MoonlightHK-Android-source.tar.gz
test -s candidate/android/MoonlightHK-Android-dependency-sources.tar.gz
test -s candidate/android/Java-dependency-notices.zip
grep -F "versionName='$version'" candidate/android/APK-METADATA.txt
code=$(python3 release/version_policy.py "$version" --version-code)
grep -F "versionCode='$code'" candidate/android/APK-METADATA.txt
grep -F "package: name='io.github.huyukaonline.moonlighthk.unofficial'" candidate/android/APK-METADATA.txt
expected_cert="${HK_ANDROID_CERT_SHA256,,}"
[[ "$expected_cert" =~ ^[a-f0-9]{64}$ ]]
python3 platforms/android/verify-certificate.py candidate/android/APK-METADATA.txt "$expected_cert"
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
    rust_sources = {name: read("hk-core/src/" + name) for name in ("lib.rs", "config.rs")}
    for name, source in rust_sources.items():
        assert read("upstream/hk-core/src/" + name) == source, "Prepared desktop Rust source differs: " + name
    assert "hk_config_default_bitrate" in read("upstream/app/settings/streamingpreferences.cpp")
    assert "hk_update_parse" in read("upstream/app/backend/hkupdatepolicy.h")
    assert f"constexpr int TestBuild = {n};" in read("upstream/app/backend/autoupdatechecker.cpp")
with tarfile.open(root/"android"/"MoonlightHK-Android-source.tar.gz") as t:
    assert f"static final int TEST_BUILD = {n};" in t.extractfile("hk-android/app/src/main/java/com/limelight/HkUpdateChecker.java").read().decode()
    # Git on Windows checks out text with CRLF; Android/Linux uses LF.
    # Normalize ONLY CRLF, preserving every other character and line boundary.
    for name, source in rust_sources.items():
        android_rust = t.extractfile("hk-android/hk-core/src/" + name).read().decode()
        assert android_rust.replace("\r\n", "\n") == source.replace("\r\n", "\n"), "Cross-platform Rust source differs beyond CRLF/LF: " + name
    assert "nativeDefaultBitrate" in t.extractfile("hk-android/app/src/main/java/com/limelight/preferences/HkConfigPolicy.java").read().decode()
    assert "hk_config_default_bitrate" in t.extractfile("hk-android/app/src/main/jni/hk-update/hk_update_jni.c").read().decode()
    assert "nativeParse" in t.extractfile("hk-android/app/src/main/java/com/limelight/HkUpdatePolicy.java").read().decode()
    assert f"versionName \"{v}\"" in t.extractfile("hk-android/app/build.gradle").read().decode()
    assert "MoonlightHK commit: " + __import__("os").environ["GITHUB_SHA"] in t.extractfile("build-provenance/REVISIONS.txt").read().decode()
with zipfile.ZipFile(root/"android"/"MoonlightHK-Android.apk") as z:
    for abi in ("arm64-v8a", "armeabi-v7a", "x86", "x86_64"):
        assert f"lib/{abi}/libhkupdate.so" in z.namelist()
with (root/"windows"/f"{pref}-Windows-x64-Setup.exe").open("rb") as f:
    assert f.read(2) == b"MZ"
PY
mkdir dist-test
cp candidate/windows/MoonlightHK-"$version"-* dist-test/
cp candidate/android/MoonlightHK-Android.apk "dist-test/MoonlightHK-$version-Android.apk"
# Include the FULL verified Android engineering bundle, not just the APK.
(cd candidate/android; zip -q -0 -r "../../dist-test/MoonlightHK-$version-Android-Engineering.zip" .)
(cd dist-test; sha256sum ./* > SHA256SUMS.txt; sha256sum -c SHA256SUMS.txt)
notes=$(mktemp)
cat > "$notes" <<NOTES
## $title ($version)

Based on the accepted 0.5.6 original Artemis Android (Noir) integration.
See the [changelog](https://github.com/$GH_REPO/blob/$GITHUB_SHA/CHANGELOG.md) for the current release changes and [version policy](https://github.com/$GH_REPO/blob/$GITHUB_SHA/docs/RELEASE_VERSION_POLICY.md) for ordered hotfix versions.
The maintainer reported working Qualcomm options on AYN Thor; other device,
codec, feature and host regressions still require testing. AI 3D/model and
OTP pairing remain excluded. See the changelog for current changes.

Windows x64 installer is unsigned. Android uses a fixed MoonlightHK
distribution certificate and package ID. Earlier CI debug APKs are separate
installations; export/back up settings and pair again if required.
Stable and future test APKs share the distribution identity and certificate.

- Windows x64 Setup and Portable, matching source.
- Signed Android APK (four ABIs), full engineering ZIP with matching app and
  dependency sources, notices, signature metadata and hashes.
- Verify SHA256SUMS.txt. Windows x86, Linux/SteamOS and macOS are not included
  in this release unless separately verified and packaged in a later test.
- Update channels only offer strictly newer versions. Temporary test participation
  ends when a newer stable is installed. Installed Windows x64 supports
  verified interactive installer downloads; Android and portable packages use
  the release page. 0.5.6 users must manually opt in to a test build.
- See [feature review and testing](https://github.com/$GH_REPO/blob/$GITHUB_SHA/docs/FEATURE_PORTS.md).
- GPLv3; third-party license terms and copyright notices are preserved.
  Windows remains unsigned; Android uses the project distribution certificate.
NOTES
cd dist-test
head_is_current || { echo "Branch advanced; skip stale test release"; exit 0; }
flags=(--draft)
if [[ "$prerelease" == true ]]; then flags+=(--prerelease); fi
gh release create "$tag" ./* "${flags[@]}" --target "$GITHUB_SHA" \
  --title "$title" --notes-file "$notes"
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
latest=true
if [[ "$prerelease" == true ]]; then latest=false; fi
gh api --method PATCH "repos/$GH_REPO/releases/$release_id" -F draft=false -F prerelease="$prerelease" -f make_latest="$latest" --jq .html_url
[[ "$(gh api "repos/$GH_REPO/releases/$release_id" --jq ".draft == false and .prerelease == $prerelease")" == true ]]
echo "Published $tag (prerelease=$prerelease)."
