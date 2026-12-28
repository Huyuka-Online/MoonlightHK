"""Retain license notices and POM metadata from resolved Gradle module archives."""
import io
import re
import sys
from pathlib import Path, PurePosixPath
from zipfile import ZipFile, ZIP_DEFLATED, is_zipfile

cache, destination = map(Path, sys.argv[1:])
if not cache.is_dir():
    raise SystemExit(f"Missing Gradle dependency cache: {cache}")

notice = re.compile(r"^(?:licen[cs]e|notice|copying|copyright|third[-_]party|dependencies|assembly_exception|additional_license_info)(?:[._-].*)?$", re.I)

def extract(archive, prefix, output, nested=True):
    with ZipFile(archive) as source:
        for item in source.infolist():
            path = PurePosixPath(item.filename)
            if item.is_dir() or path.is_absolute() or ".." in path.parts:
                continue
            if notice.fullmatch(path.name):
                output.writestr(f"{prefix}/{path.as_posix()}", source.read(item))
            elif nested and path.name.endswith(".jar") and path.name == "classes.jar":
                payload = io.BytesIO(source.read(item))
                if is_zipfile(payload):
                    extract(payload, f"{prefix}/{path.as_posix()}", output, nested=False)

with ZipFile(destination, "w", ZIP_DEFLATED) as bundle:
    for artifact in sorted(cache.glob("*/*/*/*/*")):
        if not artifact.is_file():
            continue
        prefix = artifact.relative_to(cache).as_posix()
        if artifact.suffix == ".pom":
            bundle.write(artifact, prefix)
        elif artifact.suffix in (".aar", ".jar") and is_zipfile(artifact):
            extract(artifact, prefix, bundle)
    bundle.writestr("README.txt", "Original POMs and notices from the resolved Gradle cache (including build-tool dependencies). See RUNTIME-DEPENDENCIES.txt to distinguish APK runtime dependencies. Each upstream license still applies.\n")
with ZipFile(destination) as bundle:
    assert bundle.testzip() is None
    print("Collected Gradle notices/POMs:", len(bundle.namelist()))
