#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-only
set -euo pipefail

mode="${1:?source or finish}"
source_dir="$(realpath "${2:?prepared Android source directory}")"
output_dir="$(realpath -m "${3:?output directory}")"
root="$(cd "$(dirname "$0")/../.." && pwd)"
mkdir -p "$output_dir"
test -f "$source_dir/app/build.gradle"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

checkout_exact() {
    local url="$1" sha="$2" dest="$3"
    git init -q "$dest"
    git -C "$dest" remote add origin "$url"
    git -C "$dest" fetch --depth 1 origin "$sha"
    git -C "$dest" checkout --detach FETCH_HEAD
    test "$(git -C "$dest" rev-parse HEAD)" = "$sha"
}

case "$mode" in
  source)
    # Capture the exact patched source and all already initialized application
    # submodules before Gradle creates outputs or downloads any binary deps.
    mkdir -p "$tmp/build-provenance"
    {
        echo "MoonlightHK commit: $(git -C "$root" rev-parse HEAD)"
        echo "Artemis Android commit: $(git -C "$source_dir" rev-parse HEAD)"
        git -C "$source_dir" submodule status --recursive
        git -C "$source_dir" status --short
    } > "$tmp/build-provenance/REVISIONS.txt"
    git -C "$source_dir" diff HEAD > "$tmp/build-provenance/prepared-source.diff"
    cp "$root/NOTICE.md" "$root/THIRD_PARTY_SOURCES.md" "$root/Build1.patch" "$tmp/build-provenance/"
    mkdir -p "$tmp/build-provenance/platforms"
    cp "$root/platforms/prepare.py" "$tmp/build-provenance/platforms/"
    mkdir -p "$tmp/build-provenance/release"
    cp "$root/release/version_policy.py" "$tmp/build-provenance/release/"
    cp "$root/docs/RELEASE_VERSION_POLICY.md" "$tmp/build-provenance/"
    cp -R "$root/platforms/android" "$tmp/build-provenance/platforms/"
    cp "$root/.github/workflows/android-engineering.yml" "$tmp/build-provenance/"
    tar --exclude='.git' -czf "$output_dir/MoonlightHK-Android-source.tar.gz" \
        -C "$(dirname "$source_dir")" "$(basename "$source_dir")" \
        -C "$tmp" build-provenance
    ;;
  finish)
    test -s "$output_dir/MoonlightHK-Android-source.tar.gz"
    if [[ "${HK_DISTRIBUTION:-false}" == true ]]; then
        apk="$source_dir/app/build/outputs/apk/nonRoot/release/app-nonRoot-release-signed.apk"
        artifact="MoonlightHK-Android.apk"
        package="io.github.huyukaonline.moonlighthk.unofficial"
        configuration="nonRootReleaseRuntimeClasspath"
    else
        apk="$source_dir/app/build/outputs/apk/nonRoot/debug/app-nonRoot-debug.apk"
        artifact="MoonlightHK-Android-Engineering-debug.apk"
        package="io.github.huyukaonline.moonlighthk.debug"
        configuration="nonRootDebugRuntimeClasspath"
    fi
    test -s "$apk"
    cp "$apk" "$output_dir/$artifact"
    # Check the generated archive, expected native ABIs and application identity.
    python3 - "$apk" <<'PY'
import sys, zipfile
with zipfile.ZipFile(sys.argv[1]) as apk:
    assert apk.testzip() is None, "APK archive CRC check failed"
    assert "AndroidManifest.xml" in apk.namelist()
    assert "classes.dex" in apk.namelist()
    abis = {n.split("/")[1] for n in apk.namelist() if n.startswith("lib/") and n.endswith(".so")}
    expected_abis = {"arm64-v8a", "armeabi-v7a", "x86", "x86_64"}
    assert expected_abis <= abis, abis
    for abi in expected_abis:
        assert f"lib/{abi}/libhkupdate.so" in apk.namelist(), f"Missing Rust update bridge for {abi}"
    assert "assets/hk-rust-notices/LICENSE-MIT" in apk.namelist()
    print("APK verified ABIs:", ", ".join(sorted(abis)))
PY
    aapt="$(find "$ANDROID_HOME/build-tools" -type f -name aapt | sort -V | tail -n 1)"
    test -x "$aapt"
    "$aapt" dump badging "$apk" > "$output_dir/APK-METADATA.txt"
    grep -F "package: name='$package'" "$output_dir/APK-METADATA.txt"
    version="$(sed -n 's/^[[:space:]]*versionName "\([^"]*\)".*/\1/p' "$source_dir/app/build.gradle" | head -n 1)"
    code="$(python3 "$root/release/version_policy.py" "$version" --version-code)"
    grep -F "versionName='$version'" "$output_dir/APK-METADATA.txt"
    grep -F "versionCode='$code'" "$output_dir/APK-METADATA.txt"
    if [[ "${HK_DISTRIBUTION:-false}" == true ]]; then
        label="MoonlightHK"
    else
        label="MoonlightHK (Debug)"
    fi
    grep -Fx "application-label:'$label'" "$output_dir/APK-METADATA.txt"
    grep -E "^launchable-activity: " "$output_dir/APK-METADATA.txt" | grep -F "label='$label'"
    "$(dirname "$aapt")/apksigner" verify --print-certs "$apk" >> "$output_dir/APK-METADATA.txt"

    if [[ "${HK_DISTRIBUTION:-false}" == true ]]; then
        expected="${HK_ANDROID_CERT_SHA256,,}"
        [[ "$expected" =~ ^[a-f0-9]{64}$ ]]
        python3 "$root/platforms/android/verify-certificate.py" "$output_dir/APK-METADATA.txt" "$expected"
    fi

    # Preserve corresponding native dependency source and original build scripts.
    # The v4 native archive is pinned by SHA-256 in upstream app/build.gradle.
    mkdir "$tmp/dependency-sources"
    deps="$tmp/dependency-sources/moonlight-mobile-deps"
    checkout_exact https://github.com/moonlight-stream/moonlight-mobile-deps.git \
        0bf2944dde1dbdfbce8d60d33bfb39efd0c5e7a9 "$deps"
    git -C "$deps" submodule update --init --recursive --depth 1 opus openssl libexpat
    {
        git -C "$deps" rev-parse HEAD
        git -C "$deps" submodule status --recursive
    } > "$tmp/dependency-sources/NATIVE-REVISIONS.txt"
    checkout_exact https://github.com/cgutman/ShieldControllerExtensions.git \
        48356a2263839949fdfdf0795b3d8cc38edeef9b "$tmp/dependency-sources/ShieldControllerExtensions"
    checkout_exact https://github.com/jmdns/jmdns.git \
        2570b99a40ccaa3d3ef8352c20f25cca0ca3d477 "$tmp/dependency-sources/jmdns"
    checkout_exact https://github.com/lysine-dev/okhttp.git \
        4984568367caaf359b82c452bd28b5e192824d1c "$tmp/dependency-sources/okhttp"
    checkout_exact https://github.com/bcgit/bc-java.git \
        228211ecb973fe87fdd0fc4ab16ba0446ec1a29c "$tmp/dependency-sources/bc-java"
    checkout_exact https://github.com/google/gson.git \
        257bee9eff81889893ca02a6925aa1b620378e9e "$tmp/dependency-sources/gson"
    checkout_exact https://github.com/ByteHamster/SearchPreference.git \
        0c5669a6423292f1653abd9259a4040dad96f84e "$tmp/dependency-sources/SearchPreference"
    checkout_exact https://github.com/PhilJay/MPAndroidChart.git \
        0c2ac2d9cc169af2d5a8226d128fe90762f80a52 "$tmp/dependency-sources/MPAndroidChart"
    checkout_exact https://github.com/material-components/material-components-android.git \
        84c0e6d6d493fcf176d2099683245b78afbeb78d "$tmp/dependency-sources/material"
    cp "$root/platforms/android/ENGINEERING-ARTIFACT.md" "$tmp/dependency-sources/"
    tar --exclude='.git' -czf "$output_dir/MoonlightHK-Android-dependency-sources.tar.gz" -C "$tmp" dependency-sources

    # Resolve and record the complete runtime graph; preserve original notices
    # and POM metadata bundled in Gradle's downloaded Java dependencies.
    (
        cd "$source_dir"
        ./gradlew --offline --no-daemon :app:dependencies --configuration "$configuration"
    ) > "$output_dir/RUNTIME-DEPENDENCIES.txt"
    python3 "$root/platforms/android/collect-gradle-notices.py" \
        "${GRADLE_USER_HOME:-$HOME/.gradle}/caches/modules-2/files-2.1" "$output_dir/Java-dependency-notices.zip"
    cp "$root/platforms/android/ENGINEERING-ARTIFACT.md" "$output_dir/README.md"
    cp "$source_dir/LICENSE.txt" "$output_dir/LICENSE.txt"
    (
        cd "$output_dir"
        sha256sum ./*.apk ./*.tar.gz ./*.txt ./*.zip README.md > SHA256SUMS.txt
        sha256sum --check SHA256SUMS.txt
    )
    ;;
  *) echo "Unknown mode: $mode" >&2; exit 2;;
esac
