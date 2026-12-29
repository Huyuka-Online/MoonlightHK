#!/usr/bin/env python3
"""Copy only the exact shared Rust source/notice files to a prepared tree."""
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parent
FILES = (
    ".gitignore", "Cargo.toml", "Cargo.lock", "rust-toolchain.toml",
    "src/lib.rs", "src/config.rs", "include/hk_update_core.h", "build.py", "copy_source.py",
    "README.md", "licenses/LICENSE-APACHE", "licenses/LICENSE-MIT", "licenses/COPYRIGHT",
)
def copy(destination: Path):
    if destination.exists():
        raise SystemExit(f"Refusing to overwrite {destination}")
    for name in FILES:
        target = destination / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / name, target)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: copy_source.py DESTINATION")
    copy(Path(sys.argv[1]))
