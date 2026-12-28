#!/usr/bin/env python3
"""MoonlightHK release-slot version parser shared by packaging and release gates."""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAX_CODE = 2_100_000_000
VERSION_RE = re.compile(r"(0|[1-9][0-9]{0,4})\.(0|[1-9][0-9]{0,4})\.(0|[1-9][0-9]{0,4})")

def parse_version(version: str) -> tuple[int, int, int, int]:
    match = VERSION_RE.fullmatch(version)
    if not match:
        raise ValueError(f"Invalid version: {version}")
    major, minor = map(int, match.groups()[:2])
    patch = match.group(3)
    slot = int(patch[0])
    if len(patch) > 1 and patch[1] == "0":
        raise ValueError("Hotfix revision must be positive with no leading zero")
    revision = int(patch[1:]) if len(patch) > 1 else 0
    code = major * 100_000_000 + minor * 100_000 + slot * 10_000 + revision
    if minor > 999 or revision > 9999 or code > MAX_CODE:
        raise ValueError("Version exceeds Android code range")
    return major, minor, slot, revision

def version_code(version: str) -> int:
    major, minor, slot, revision = parse_version(version)
    code = major * 100_000_000 + minor * 100_000 + slot * 10_000 + revision
    if not 0 < code <= MAX_CODE:
        raise ValueError("Version code out of range")
    return code

def ordering_version(version: str) -> str:
    return ".".join(map(str, parse_version(version)))

def validate_channel(version: str, test_number: int, channel: str):
    _, _, slot, revision = parse_version(version)
    if not 0 <= test_number <= 999_999_999:
        raise ValueError("Invalid global test number")
    if channel == "test":
        if test_number == 0 or not 1 <= slot <= 9 or revision != 0:
            raise ValueError("Public tests must have a single-digit nonzero slot and positive test number")
    elif channel in ("stable", "candidate"):
        if test_number != 0 or (slot != 0 and revision == 0):
            raise ValueError("Stable/candidate builds require test number 0 and regular stable or hotfix version")
    else:
        raise ValueError("Unknown channel")

def self_test():
    ordered = ["0.5.6","0.5.9","0.6.0","0.6.1","0.6.3","0.6.31","0.6.32","0.6.39","0.6.310","0.6.4","0.6.41","0.7.0"]
    assert [parse_version(v) for v in ordered] == sorted(parse_version(v) for v in ordered)
    codes = [version_code(v) for v in ordered]
    assert len(set(codes)) == len(codes) and codes == sorted(codes)
    assert version_code("0.6.0") > 5009
    assert version_code("0.6.3") == 630000
    assert version_code("0.6.31") == 630001
    assert version_code("0.6.4") == 640000
    assert ordering_version("0.6.31") == "0.6.3.1"
    for v in ["0.6.10","0.6.301","0.06.3","0.6.031","0.6.3.1","0.1000.0","21.1.0","0.6.310000"]:
        try: parse_version(v)
        except ValueError: continue
        raise AssertionError(f"Accepted invalid {v}")
    for v,n,c in [("0.6.0",0,"candidate"),("0.6.1",7,"test"),("0.6.31",0,"stable"),("0.6.4",8,"test")]:
        validate_channel(v,n,c)
    for v,n,c in [("0.6.31",7,"test"),("0.6.4",0,"stable"),("0.6.0",1,"test")]:
        try: validate_channel(v,n,c)
        except ValueError: continue
        raise AssertionError(f"Accepted invalid channel {v}")
    print("Version ordering, channel allocation and Android versionCode tests passed")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("version", nargs="?")
    parser.add_argument("--channel", choices=["stable","test","candidate"])
    parser.add_argument("--test-number", type=int)
    parser.add_argument("--version-code", action="store_true")
    parser.add_argument("--ordering-version", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test: self_test()
    if args.version:
        parse_version(args.version)
        if args.channel:
            if args.test_number is None: parser.error("--test-number required with --channel")
            validate_channel(args.version, args.test_number, args.channel)
        if args.version_code: print(version_code(args.version))
        if args.ordering_version: print(ordering_version(args.version))
