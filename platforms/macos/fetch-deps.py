"""Fetch the pinned upstream macOS universal dependency archive, verifying GitHub's digest."""
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import tempfile
import urllib.request
import zipfile

REPO = "moonlight-stream/moonlight-qt-deps"
TAG = "v19"
REV = "79621271459ebb945343f58d7acd6ad24d402c38"
NAME = "macos-universal.zip"
URL = f"https://github.com/{REPO}/releases/download/{TAG}/{NAME}"

def request(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent":"MoonlightHK-macOS-build"}), timeout=90)

def main():
    src = pathlib.Path(sys.argv[1]).resolve()
    dest = src / "libs/mac"
    if dest.exists():
        raise SystemExit("Refusing to overwrite existing macOS dependency directory; prepare a fresh tree")
    # An annotated tag has a peeled ref; a lightweight tag does not.
    refs = subprocess.check_output(["git","ls-remote",f"https://github.com/{REPO}.git",
        f"refs/tags/{TAG}",f"refs/tags/{TAG}^{{}}"],text=True)
    tags = {ref: sha for sha,ref in (line.split() for line in refs.splitlines())}
    if tags.get(f"refs/tags/{TAG}^{{}}",tags.get(f"refs/tags/{TAG}")) != REV:
        raise SystemExit("Upstream dependency tag revision mismatch")
    with request(f"https://api.github.com/repos/{REPO}/releases/tags/{TAG}") as response:
        release = json.loads(response.read(4*1024*1024))
    assets = [a for a in release["assets"] if a["name"] == NAME and a["state"] == "uploaded"]
    if len(assets)!=1:
        raise SystemExit("Missing or ambiguous dependency asset")
    asset=assets[0]
    digest=asset.get("digest","") or ""
    size=asset["size"]
    if (asset["browser_download_url"]!=URL or not re.fullmatch(r"sha256:[0-9a-f]{64}",digest)
            or not 0 < size < 2*1024**3):
        raise SystemExit("Missing trusted dependency asset digest/size or unexpected URL")
    with tempfile.TemporaryDirectory() as tmp:
        archive=pathlib.Path(tmp)/NAME
        h=hashlib.sha256();total=0
        with request(URL) as response, archive.open("wb") as f:
            if not response.geturl().startswith("https://"):
                raise SystemExit("Insecure dependency download redirect")
            while chunk:=response.read(1024*1024):
                total+=len(chunk)
                if total>size:
                    raise SystemExit("Dependency archive exceeds expected size")
                h.update(chunk);f.write(chunk)
        if total!=size or "sha256:"+h.hexdigest()!=digest:
            raise SystemExit("Dependency archive integrity check failed")
        # Upstream setup-deps.py uses zipfile.extractall as well. Validate paths first.
        with zipfile.ZipFile(archive) as z:
            for entry in z.infolist():
                p=pathlib.PurePosixPath(entry.filename)
                if p.is_absolute() or ".." in p.parts or "\\" in entry.filename:
                    raise SystemExit("Unsafe dependency ZIP entry")
            dest.mkdir(parents=True)
            z.extractall(dest)
        (src/"macos-dependencies.json").write_text(json.dumps({
              "repository":REPO,"tag":TAG,"revision":REV,"asset":NAME,"url":URL,
              "sha256":h.hexdigest(),"bytes":size},indent=2)+"\n")
        print(f"Verified pinned dependency archive: {NAME} {digest}")

if __name__=="__main__":
    main()
