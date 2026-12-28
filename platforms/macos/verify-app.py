"""Validate native executable/selected runtime slice, linkage and independent app identity."""
import pathlib
import plistlib
import re
import subprocess
import sys

def run(*args):
    return subprocess.check_output(args, text=True, stderr=subprocess.STDOUT)

def version_tuple(v):
    pieces=v.split(".")
    if not 1<=len(pieces)<=3 or not all(p.isdecimal() for p in pieces):
        raise ValueError(v)
    return tuple(map(int,pieces))+(0,)*(3-len(pieces))

def min_versions(loadcmds):
    out=[]
    section=""
    for line in loadcmds.splitlines():
        line=line.strip()
        if line.startswith("cmd "):
            section=line.split()[1]
        if section=="LC_BUILD_VERSION" and line.startswith("minos "):
            out.append(version_tuple(line.split()[1]))
        if section=="LC_VERSION_MIN_MACOSX" and line.startswith("version "):
            out.append(version_tuple(line.split()[1]))
    return out

def library_paths(otool_output):
    for line in otool_output.splitlines():
        m=re.match(r"\s+(.+?)\s+\(compatibility version ",line)
        if m:
            yield m.group(1)

def audit(app, expected_version, arch):
    if arch not in ("arm64","x86_64"):
        raise ValueError(f"Unsupported architecture: {arch}")
    contents=app/"Contents"
    info=plistlib.loads((contents/"Info.plist").read_bytes())
    assert info["CFBundleIdentifier"]=="io.github.huyukaonline.MoonlightHK"
    assert info["CFBundleExecutable"]=="MoonlightHK"
    assert info["CFBundleDisplayName"]=="MoonlightHK"
    assert info["CFBundleShortVersionString"]==expected_version
    assert info["CFBundleVersion"]==expected_version
    icon=info["CFBundleIconFile"]
    assert icon in ("moonlighthk","moonlighthk.icns")
    assert (contents/"Resources/moonlighthk.icns").is_file()
    executable=contents/"MacOS/MoonlightHK"
    assert executable.is_file()
    app_arches=run("lipo","-archs",str(executable)).strip().split()
    if app_arches != [arch]:
        raise RuntimeError(f"Expected a single {arch} app executable, found {app_arches}")
    assert (contents/"Resources/Notices/LICENSE").is_file()
    declared=version_tuple(info["LSMinimumSystemVersion"])
    maximum=(0,0,0); count=0
    print("Bundle:",info["CFBundleIdentifier"],expected_version,"architecture:",arch)
    for f in sorted(contents.rglob("*")):
        if not f.is_file() or f.is_symlink():
            continue
        # Dylibs, executable and bundles use Mach-O magic; skip images and data without spawning file.
        with f.open("rb") as inp:
            magic=inp.read(4)
        if magic not in (b"\xcf\xfa\xed\xfe",b"\xfe\xed\xfa\xcf",b"\xce\xfa\xed\xfe",b"\xfe\xed\xfa\xce",
                         b"\xca\xfe\xba\xbe",b"\xbe\xba\xfe\xca",b"\xca\xfe\xba\xbf",b"\xbf\xba\xfe\xca"):
            continue
        # Java class files can also begin CAFEBABE, and static archives are not runtime objects.
        if "Mach-O" not in run("file","-b",str(f)):
            continue
        # Runtime libraries may retain upstream universal slices; the requested native slice is mandatory.
        run("lipo","-verify_arch",arch,str(f))
        deps=list(library_paths(run("otool","-arch",arch,"-L",str(f))))
        for dep in deps:
            if not dep.startswith(("@rpath/","@loader_path/","@executable_path/","/usr/lib/","/System/Library/")):
                raise RuntimeError(f"Non-relocatable dependency: {f.relative_to(app)}: {dep}")
        versions=min_versions(run("otool","-arch",arch,"-l",str(f)))
        if not versions:
            raise RuntimeError(f"Missing minimum OS load command: {f.relative_to(app)}")
        maximum=max(maximum,*versions);count+=1
        print(f"{arch} {f.relative_to(app)} min {'.'.join(map(str,max(versions)))}")
        for dep in deps:print(f"  {dep}")
    if count<2:
        raise RuntimeError("Missing bundled Mach-O libraries")
    if maximum>declared:
        raise RuntimeError(f"Bundle minimum {declared} understates actual dependency minimum {maximum}")
    print(f"Verified {arch} Mach-O files:",count,"actual minimum:",maximum,"declared minimum:",declared)
    print(run("codesign","--verify","--deep","--strict","--verbose=2",str(app)))
    signature=run("codesign","-dv","--verbose=4",str(app))
    if "Signature=adhoc" not in signature:
        raise RuntimeError("Unexpected signature; engineering artifact requires ad hoc signing")
    print(signature)
    print("Ad hoc signature verified; no Developer ID, no notarization.")

if __name__=="__main__":
    if sys.argv[1]=="--self-test":
        assert min_versions(" cmd LC_BUILD_VERSION\n  minos 13.0\n cmd LC_VERSION_MIN_MACOSX\n version 10.15.7")==[(13,0,0),(10,15,7)]
        assert list(library_paths("a:\n\t@rpath/libA.dylib (compatibility version 1.0.0, current version 1.2.0)"))==["@rpath/libA.dylib"]
        print("macOS metadata parser self-test passed")
    else:
        audit(pathlib.Path(sys.argv[1]).resolve(),sys.argv[2],sys.argv[3])
