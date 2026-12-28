# MoonlightHK macOS universal engineering build

The macOS integration branch uses the same MoonlightHK Qt client source as Test 5 (0.5.8), not a new public release. It retains the existing separate HK settings namespace, update channels, and mint HK icon. The bundle and executable are MoonlightHK with bundle ID `io.github.huyukaonline.MoonlightHK`.

## Build and artifacts

- Xcode 26 SDK on macOS 15 CI, Qt 6.11.2, pinned Moonlight Qt 6.2.0, pinned universal native dependencies v19.
- The fetched upstream binary archive is verified against the GitHub release asset's SHA-256 digest, size and pinned dependency tag revision.
- The app, frameworks and plugins are checked for both x86_64 and arm64; all runtime Mach-O candidates are checked for build-machine-specific absolute dependencies and actual minimum deployment versions. macOS 13 is the intended baseline, not an acceptance claim.
- Ad hoc signing only; no Developer ID, not notarized. Gatekeeper may block downloaded artifacts. Do not disable system security settings. Use only after confirming the artifact provenance and SHA-256.
- DMG and ZIP are tested for mount/extraction and code-signature validity. Runtime streaming/hardware decoding, both Mac architectures, minimum OS, controller input, pairing persistence, and update notifications still require device tests.
- Artifact includes exact prepared application source with submodules, build scripts, notices, dependency binary digest, pinned dependency build recipe and Git tree/source pointers, and SHA256SUMS. The native recipe is not a complete archive of all dependency sources.

## Build locally

Install Xcode and Qt 6.11.2 desktop Universal from the official tooling. With Git and Python 3:

```sh
python3 platforms/prepare.py macos --output ../MoonlightHK-mac
bash platforms/macos/package-engineering.sh ../MoonlightHK-mac ../MoonlightHK-mac-artifacts
```

Use fresh source and output folders. For a quick local build only, run `bash platforms/macos/build-local.sh ../MoonlightHK-mac`.

## Dependency provenance and public release gate

- [Qt 6.11.2 source](https://download.qt.io/archive/qt/6.11/6.11.2/single/)
- [Qt open-source licensing](https://www.qt.io/licensing/open-source-lgpl-obligations)
- [Moonlight Qt dependencies v19](https://github.com/moonlight-stream/moonlight-qt-deps/tree/79621271459ebb945343f58d7acd6ad24d402c38) — recursively check out these gitlinks for matching native source and build recipes, including applicable upstream license texts.

Review the actual bundled framework/plugin notices, third-party native library source and license obligations before public distribution. Provide full corresponding source where required. A Mac Developer ID application certificate and Apple's notarization service are a separate future step for friction-free downloads. No Apple signing credentials are required or configured for engineering CI. Do not overwrite the existing stable or Test 4/5 assets with the engineering packages.
