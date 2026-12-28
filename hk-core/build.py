#!/usr/bin/env python3
"""Build dependency-free Rust static libraries for the existing native frontends."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
PIN = "1.85.1"
ANDROID = {
    "arm64-v8a": "aarch64-linux-android",
    "armeabi-v7a": "armv7-linux-androideabi",
    "x86": "i686-linux-android",
    "x86_64": "x86_64-linux-android",
}
DESKTOP = {
    "windows": {"x86_64": "x86_64-pc-windows-msvc", "i386": "i686-pc-windows-msvc", "x86": "i686-pc-windows-msvc", "arm64": "aarch64-pc-windows-msvc", "aarch64": "aarch64-pc-windows-msvc"},
    "linux": {"x86_64": "x86_64-unknown-linux-gnu", "i386": "i686-unknown-linux-gnu", "x86": "i686-unknown-linux-gnu", "arm64": "aarch64-unknown-linux-gnu", "aarch64": "aarch64-unknown-linux-gnu"},
    "macos": {"x86_64": "x86_64-apple-darwin", "arm64": "aarch64-apple-darwin", "aarch64": "aarch64-apple-darwin"},
}

def run(*args):
    subprocess.run(args, cwd=ROOT, check=True)

def build(triple):
    if not shutil.which("rustup"):
        raise SystemExit("Rustup is required; install the pinned toolchain in rust-toolchain.toml.")
    run("rustup", "toolchain", "install", PIN, "--profile", "minimal")
    run("rustup", "target", "add", "--toolchain", PIN, triple)
    # Avoid environment overrides silently changing the path or panic mode.
    env = os.environ.copy()
    for key in ("RUSTFLAGS", "CARGO_ENCODED_RUSTFLAGS", "CARGO_BUILD_TARGET"):
        env.pop(key, None)
    subprocess.run(["cargo", "+" + PIN, "build", "--locked", "--release", "--features", "ffi",
                    "--target", triple, "--target-dir", str(ROOT / "target")], cwd=ROOT, env=env, check=True)
    filename = "hk_update_core.lib" if triple.endswith("-msvc") else "libhk_update_core.a"
    archive = ROOT / "target" / triple / "release" / filename
    if not archive.is_file():
        raise SystemExit(f"Missing Rust archive: {archive}")
    return archive

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("platform", choices=["android", "windows", "linux", "macos"])
    parser.add_argument("arch", nargs="*")
    args = parser.parse_args()
    if args.platform == "android":
        if args.arch:
            parser.error("Android builds always produce all four ABIs")
        for abi, triple in ANDROID.items():
            library = build(triple)
            dest = ROOT / "target" / "android-libs" / abi / library.name
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(library, dest)
    else:
        arches = args.arch
        if not arches or any(arch not in DESKTOP[args.platform] for arch in arches):
            parser.error("Unsupported or missing desktop architecture")
        targets = list(dict.fromkeys(DESKTOP[args.platform][arch] for arch in arches))
        libraries = [build(triple) for triple in targets]
        target = ROOT / "target" / "desktop" / libraries[0].name
        target.parent.mkdir(parents=True, exist_ok=True)
        if len(libraries) == 1:
            shutil.copyfile(libraries[0], target)
        elif args.platform == "macos":
            subprocess.run(["lipo", "-create", *(str(lib) for lib in libraries), "-output", str(target)], check=True)
        else:
            parser.error("Multiple architectures require separate libraries outside macOS")
        print(target)

if __name__ == "__main__":
    main()
