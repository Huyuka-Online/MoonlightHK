"""Build a source archive from the patched Git tree and *all* pinned submodules.
Never archive working-directory secrets, .git metadata, caches or binaries.
Requires a freshly prepared upstream checkout, before dependency/build creation.
"""
from pathlib import Path
import io
import re
import subprocess
import tarfile

ROOT = Path(__file__).resolve().parent
UPSTREAM = ROOT / "upstream"
OUTPUT = ROOT / "dist"
OUTPUT.mkdir(exist_ok=True)
VERSION = (UPSTREAM / "app/version.txt").read_text().strip()
if re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", VERSION) is None:
    raise SystemExit("Invalid app/version.txt")
ARCHIVE = OUTPUT / f"MoonlightHK-{VERSION}-Source.tar.gz"
PREFIX = f"MoonlightHK-{VERSION}-Source/"


def git(repository, *args):
    return subprocess.check_output(["git", "-C", str(repository), *args])


def copy_tree_into(archive, repo, tree, prefix):
    # git archive preserves original Git modes and symbolic links on Windows.
    data = git(repo, "archive", "--format=tar", tree)
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:") as src:
        for member in src:
            member.name = prefix + member.name
            archive.addfile(member, src.extractfile(member) if member.isfile() else None)
    # Enumerate gitlinks, never rely on archive's empty submodule directories.
    for entry in git(repo, "ls-tree", "-rz", tree).split(b"\0"):
        if not entry:
            continue
        info, rawpath = entry.split(b"\t", 1)
        mode, kind, sha = info.decode("ascii").split()
        if kind != "commit":
            continue
        path = rawpath.decode("utf-8")
        subrepo = repo / path
        actual = git(subrepo, "rev-parse", "HEAD").decode().strip()
        if actual != sha:
            raise RuntimeError(f"Submodule revision mismatch: {path}")
        copy_tree_into(archive, subrepo, sha, prefix + path + "/")


# Stage the applied patch (including new files) only in the disposable upstream
# clone, not the private/public host repository or its Git history.
git(UPSTREAM, "add", "-A")
tree = git(UPSTREAM, "write-tree").decode().strip()
with tarfile.open(ARCHIVE, "w:gz", compresslevel=6) as out:
    copy_tree_into(out, UPSTREAM, tree, PREFIX + "upstream/")
    # Explicitly allowlisted project-specific scripts and license/provenance files.
    for name in (
        "LICENSE", "Build1.patch", "Prepare-Source.ps1", "Build-Windows-x64.ps1",
        "Build-Source-Archive.py", "Run-Preview.cmd", "README.md", "README_KO.md",
        "SOURCE_INFO.txt", "THIRD_PARTY_SOURCES.md", "installer/MoonlightHK.iss",
        "installer/installed.dat", ".github/workflows/build-windows-x64.yml",
        "docs/PLATFORM_PLAN.md",
    ):
        out.add(ROOT / name, arcname=PREFIX + name, recursive=False)
    out.add(ROOT / "licenses", arcname=PREFIX + "licenses")

with tarfile.open(ARCHIVE, "r:gz") as check:
    names = set(check.getnames())
    for expected in (
        "LICENSE", "upstream/LICENSE", "upstream/app/version.txt",
        "upstream/app/backend/autoupdatechecker.cpp",
        "upstream/moonlight-common-c/moonlight-common-c/src/Limelight.h",
        "Build-Windows-x64.ps1", "THIRD_PARTY_SOURCES.md",
    ):
        if PREFIX + expected not in names:
            raise RuntimeError(f"Missing corresponding source: {expected}")
print(f"Corresponding source archive ready: {ARCHIVE.name}")
