# MoonlightHK macOS native engineering builds

The macOS integration branch uses the MoonlightHK Qt client source from 0.6.2 Test 8 Rust migration candidate (shared configuration policy) with macOS-only identity and compatible update-asset overlays, not a new public release. It retains the HK settings namespace and mint HK icon. The bundle and executable are MoonlightHK with bundle ID `io.github.huyukaonline.MoonlightHK`.

Native builds are on hold at the maintainer's request. The workflow runs only on manual dispatch; source updates do not require macOS runners. Native Intel and Apple Silicon targets remain separate.

## Separate builds

The previous Universal CI jobs were cancelled without runner execution, so CI submits two independent native jobs:

| Target | GitHub-hosted runner | Package suffix |
| --- | --- | --- |
| Apple Silicon (arm64) | macos-15 | macOS-arm64.dmg / .zip |
| Intel (x86_64) | macos-15-intel | macOS-x64.dmg / .zip |

One job failing does not cancel the other. Separate builds reduce per-job compile workload and use different runner pools, but do not guarantee runner availability. Each main executable must have exactly the requested slice. The pinned upstream dependency archive contains universal libraries; these may remain universal, and the chosen architecture's slice, minimum deployment target and linkage paths are checked. The macOS-only updater overlay accepts its matching native package suffix or a compatible future Universal package, never the other native architecture.

## Build and artifacts

- Xcode 26 SDK on macOS 15 CI, Qt 6.11.2, pinned Moonlight Qt 6.2.0, pinned native dependency archive v19. Each native runner verifies its physical build architecture using `uname -m`.
- The upstream binary archive is verified against the GitHub release asset SHA-256 digest, size and pinned dependency tag revision. macOS 13 is the intended baseline, not a tested compatibility claim.
- Ad hoc signing only; no Developer ID, not notarized. Gatekeeper may block downloaded artifacts. Do not disable system security settings. Use only after confirming provenance and SHA-256.
- DMG and ZIP are tested for mount/extraction and code-signature validity. Runtime streaming, hardware decoding, both Mac architectures, minimum OS, controller input, pairing persistence, and update notifications still require device tests.
- Artifacts include exact prepared application source with submodules, build scripts, notices, dependency binary digest, pinned dependency build recipe and Git tree/source pointers, and SHA256SUMS. The native recipe is not a complete archive of all dependency sources.

## Build locally

Install Xcode and Qt 6.11.2 desktop from the official tooling. Install Rustup as well (the shared core builds the pinned Rust 1.85.1 static library for the selected native architecture). Run from a Mac with Git and Python 3:

```sh
python3 platforms/prepare.py macos --output ../MoonlightHK-mac
bash platforms/macos/package-engineering.sh ../MoonlightHK-mac ../MoonlightHK-mac-artifacts "$(uname -m)"
```

Use fresh source and output folders. On a native ARM Mac use arm64; on an Intel Mac use x86_64. For a quick local build only, run `bash platforms/macos/build-local.sh ../MoonlightHK-mac "$(uname -m)"`.

## Dependency provenance and public release gate

- [Qt 6.11.2 source](https://download.qt.io/archive/qt/6.11/6.11.2/single/)
- [Qt open-source licensing](https://www.qt.io/licensing/open-source-lgpl-obligations)
- [Moonlight Qt dependencies v19](https://github.com/moonlight-stream/moonlight-qt-deps/tree/79621271459ebb945343f58d7acd6ad24d402c38) — recursively check out the gitlinks for matching native source and build recipes, including applicable upstream license texts.

Review bundled framework/plugin notices, third-party native library source and license obligations before public distribution. Provide full corresponding source where required. A Mac Developer ID application certificate and notarization are separate future steps. No Apple signing credentials are required or configured for engineering CI. Do not overwrite stable or Test 4/5 release assets with engineering packages.
