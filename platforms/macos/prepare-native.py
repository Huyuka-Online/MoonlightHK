"""Prepare macOS-only updater asset selection; no shared source or release tag changes."""
import pathlib
import sys

OLD = '    suffixes << QStringLiteral("macOS-Universal.dmg") << QStringLiteral("macOS-Universal.zip");'
NEW = '''    // Each native MoonlightHK build selects only its own architecture.
    const QString arch = QSysInfo::buildCpuArchitecture();
    if (arch == QStringLiteral("arm64") || arch == QStringLiteral("aarch64")) {
        suffixes << QStringLiteral("macOS-arm64.dmg") << QStringLiteral("macOS-arm64.zip");
    } else if (arch == QStringLiteral("x86_64")) {
        suffixes << QStringLiteral("macOS-x64.dmg") << QStringLiteral("macOS-x64.zip");
    }
    // A future Universal package remains compatible with either native build.
    suffixes << QStringLiteral("macOS-Universal.dmg") << QStringLiteral("macOS-Universal.zip");'''

def update(path):
    text = path.read_text(encoding="utf-8")
    if NEW in text:
        return False
    if text.count(OLD) != 1:
        raise RuntimeError("Unexpected macOS asset-selection source; review before packaging")
    path.write_text(text.replace(OLD, NEW), encoding="utf-8")
    return True

if __name__ == "__main__":
    path = pathlib.Path(sys.argv[1]).resolve() / "app/backend/autoupdatechecker.cpp"
    print("Configured macOS native update assets" if update(path) else "macOS native update assets already configured")
