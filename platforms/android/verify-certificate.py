#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Check the verified APK signer digest using apksigner 36 and 37 output formats."""
from pathlib import Path
import re
import sys

# Build Tools 37 identifies signers by signing scheme rather than just an index.
# A source stamp is not the app's signing certificate; intentionally exclude it.
CERT_LINE = re.compile(
    r"(?P<signer>Signer #[1-9]\d*|V[1-9]\d*(?:\.\d+)? Signer(?: #[1-9]\d*)?:)"
    r"\s+certificate SHA-256 digest:\s*(?P<digest>[0-9a-fA-F]{64})"
)
FINGERPRINT = re.compile(r"[0-9a-fA-F]{64}")


def verify(text: str, expected: str) -> None:
    if not FINGERPRINT.fullmatch(expected):
        raise ValueError("Invalid pinned certificate fingerprint")
    if "DOES NOT VERIFY" in text:
        raise ValueError("APK signature does not verify")
    matches = [m for line in text.splitlines() if (m := CERT_LINE.fullmatch(line.strip()))]
    if not matches:
        raise ValueError("No recognized APK signer certificate SHA-256 digest")
    seen = set()
    for m in matches:
        signer = m["signer"]
        if "#" in signer and signer.rstrip(":").rsplit("#", 1)[1] != "1":
            raise ValueError("Unexpected additional APK signer")
        if signer in seen:
            raise ValueError("Duplicate APK signer entry")
        seen.add(signer)
        actual = m["digest"].lower()
        if actual != expected.lower():
            raise ValueError(f"APK signing certificate mismatch: {actual} (expected {expected.lower()})")


def self_test() -> None:
    good, bad = "a" * 64, "b" * 64
    legacy = f"Signer #1 certificate SHA-256 digest: {good}"
    v2 = f"V2 Signer: certificate SHA-256 digest: {good}"
    v3 = f"V3.0 Signer: certificate SHA-256 digest: {good.upper()}"
    stamp = f"Source Stamp Signer certificate SHA-256 digest: {bad}"
    verify(legacy, good)
    verify(v2 + "\n" + v3 + "\n" + stamp, good)
    verify("V1 Signer #1: certificate SHA-256 digest: " + good, good)
    for invalid in (
        "", "DOES NOT VERIFY\n" + legacy, stamp, legacy.replace(good, bad),
        legacy + "\n" + legacy.replace("#1", "#2"),
        v2 + "\n" + v3.replace(good.upper(), bad), legacy + "\n" + legacy,
    ):
        try:
            verify(invalid, good)
        except ValueError:
            continue
        raise AssertionError("Accepted invalid certificate metadata")
    print("Certificate format and rejection tests passed.")


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        self_test()
    elif len(sys.argv) == 3:
        try:
            verify(Path(sys.argv[1]).read_text(encoding="utf-8"), sys.argv[2])
        except ValueError as exc:
            sys.exit(str(exc))
        print("Verified APK signing certificate matches the pinned fingerprint.")
    else:
        sys.exit("Usage: verify-certificate.py APK-METADATA.txt SHA256 | --self-test")
