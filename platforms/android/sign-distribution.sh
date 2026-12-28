#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-only
set -euo pipefail
umask 077
source_dir="${1:?prepared source}"
: "${HK_ANDROID_KEYSTORE_B64:?Configure the project signing key}"
: "${HK_ANDROID_KEYSTORE_PASSWORD:?Configure the project signing password}"
expected="${HK_ANDROID_CERT_SHA256,,}"
[[ "$expected" =~ ^[a-f0-9]{64}$ ]] || { echo 'Invalid pinned certificate fingerprint'; exit 1; }
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
printf '%s' "$HK_ANDROID_KEYSTORE_B64" | base64 --decode > "$tmp/key.p12"
unset HK_ANDROID_KEYSTORE_B64
signer="$(find "$ANDROID_HOME/build-tools" -type f -name apksigner | sort -V | tail -n 1)"
test -x "$signer"
dir="$source_dir/app/build/outputs/apk/nonRoot/release"
"$signer" sign --ks "$tmp/key.p12" --ks-type PKCS12 --ks-key-alias moonlighthk \
    --ks-pass env:HK_ANDROID_KEYSTORE_PASSWORD --key-pass env:HK_ANDROID_KEYSTORE_PASSWORD \
    --out "$dir/app-nonRoot-release-signed.apk" "$dir/app-nonRoot-release-unsigned.apk"
unset HK_ANDROID_KEYSTORE_PASSWORD
"$signer" verify --verbose --print-certs "$dir/app-nonRoot-release-signed.apk" > "$tmp/cert.txt"
grep -Fx "Signer #1 certificate SHA-256 digest: $expected" "$tmp/cert.txt"
[[ "$(grep -c '^Signer #[0-9]* certificate SHA-256 digest:' "$tmp/cert.txt")" == 1 ]]
echo 'Distribution APK signature verified.'
