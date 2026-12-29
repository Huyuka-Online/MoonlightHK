"""Build a source archive from the patched Git tree and *all* pinned submodules.
Archives the Git tree, explicit patch paths and allowlisted project files.
Review tracked source for sensitive content before public distribution.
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
patch = (ROOT / "Build1.patch").read_bytes().replace(b"\r\n", b"\n")
numstat = subprocess.check_output(
    ["git", "-C", str(UPSTREAM), "apply", "--numstat", "-z", "--binary"],
    input=patch,
)
patch_paths = set()
for entry in numstat.split(b"\0"):
    if not entry:
        continue
    _, _, raw = entry.split(b"\t", 2)
    path = raw.decode("utf-8")
    if not path or path.startswith(("/", "\\")) or ".." in Path(path).parts:
        raise RuntimeError(f"Unexpected patch path: {path!r}")
    patch_paths.add(path)
# The shared Rust source is copied outside the upstream patch by the exact,
# allowlisted source preparation helper; verify byte-for-byte before staging.
import sys
sys.path.insert(0, str(ROOT / "hk-core"))
from copy_source import FILES as RUST_FILES
for relative in RUST_FILES:
    path = "hk-core/" + relative
    if (UPSTREAM / path).read_bytes() != (ROOT / path).read_bytes():
        raise RuntimeError("Rust source mismatch: " + path)
    patch_paths.add(path)
changed = set()
for args in (
    ("diff", "--name-only", "-z"),
    ("diff", "--cached", "--name-only", "-z"),
    ("ls-files", "--others", "--exclude-standard", "-z"),
):
    changed.update(x.decode("utf-8") for x in git(UPSTREAM, *args).split(b"\0") if x)
if changed - patch_paths:
    raise RuntimeError(f"Unexpected upstream changes: {sorted(changed - patch_paths)}")
if not patch_paths:
    raise RuntimeError("Patch contains no file paths")
git(UPSTREAM, "add", "--", *sorted(patch_paths))
tree = git(UPSTREAM, "write-tree").decode().strip()
with tarfile.open(ARCHIVE, "w:gz", compresslevel=6) as out:
    copy_tree_into(out, UPSTREAM, tree, PREFIX + "upstream/")
    # Explicitly allowlisted project-specific scripts and license/provenance files.
    for name in (
        "LICENSE", "Build1.patch", "Prepare-Source.ps1", "Build-Windows-x64.ps1",
        "Build-Source-Archive.py", "Run-Preview.cmd", "README.md", "README_KO.md",
        "SOURCE_INFO.txt", "THIRD_PARTY_SOURCES.md", "installer/MoonlightHK.iss",
        "installer/installed.dat", ".github/workflows/build-windows-x64.yml",
        "docs/PLATFORM_PLAN.md", "docs/RELEASE_CHECKLIST.md", "docs/HELP.md",
        "NOTICE.md", "CHANGELOG.md", "CONTRIBUTING.md", "SECURITY.md",
        "platforms/README.md", "platforms/prepare.py",
        "platforms/macos/build-local.sh", "platforms/linux/build-local.sh",
        "platforms/windows-x86/Test-Toolchain.ps1",
        ".github/workflows/platform-readiness.yml", "release/approved-version.txt",
        "release/test-build.txt", ".github/workflows/test-release.yml",
        "release/publish-test.sh", "release/render_release_notes.py", f"release/notes/{VERSION}.md", ".github/workflows/linux-engineering.yml",
        "release/HkUpdatePolicyTest.cpp", "release/HkConfigPolicyTest.cpp", "release/version_policy.py", "docs/RELEASE_VERSION_POLICY.md",
        "docs/FEATURE_PORTS.md", "docs/ANDROID_SIGNING.md", "release/Initialize-AndroidSigning.ps1",
    ):
        out.add(ROOT / name, arcname=PREFIX + name, recursive=False)
    out.add(ROOT / "licenses", arcname=PREFIX + "licenses")
    for relative in RUST_FILES:
        path = "hk-core/" + relative
        out.add(ROOT / path, arcname=PREFIX + path, recursive=False)

with tarfile.open(ARCHIVE, "r:gz") as check:
    names = set(check.getnames())
    for expected in (
        "LICENSE", "upstream/LICENSE", "upstream/app/version.txt",
        "upstream/app/backend/autoupdatechecker.cpp", "upstream/hk-core/src/lib.rs", "hk-core/src/lib.rs", "upstream/hk-core/src/config.rs", "hk-core/src/config.rs",
        "upstream/moonlight-common-c/moonlight-common-c/src/Limelight.h",
        "Build-Windows-x64.ps1", "THIRD_PARTY_SOURCES.md", "NOTICE.md", "docs/HELP.md", "release/version_policy.py",
        "licenses/application/ModeSeven/NOTICE.txt", "release/render_release_notes.py", f"release/notes/{VERSION}.md",
    ):
        if PREFIX + expected not in names:
            raise RuntimeError(f"Missing corresponding source: {expected}")
print(f"Corresponding source archive ready: {ARCHIVE.name}")
