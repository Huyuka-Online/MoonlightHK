# License and corresponding source

MoonlightHK is an independent, unofficial adaptation of Moonlight Qt, distributed
under the GNU GPL version 3 in [LICENSE](LICENSE). Original copyright notices
and applicable third-party licenses remain in the corresponding source. Nothing
here changes the license of any dependency. There is no endorsement by the
original projects or their contributors.

## MoonlightHK source for each binary release

The release contains `MoonlightHK-<version>-Source.tar.gz`: the **actual patched
source tree** from the build, including the recursively pinned application
submodules, the original license, and our build and installer scripts. The
root repository also contains the cumulative `Build1.patch`, the pinned
upstream revision and the preparation script. Rebuild from the extracted source
using the stated Qt version, VS C++ build tools, Inno Setup 6 and
`Build-Windows-x64.ps1`. All source is provided without a fee. The source
archive is not merely the historical Build 1 snapshot.

- Moonlight Qt 6.2.0, [commit de2467e](https://github.com/moonlight-stream/moonlight-qt/tree/de2467e433821664cdd2224aad8c89a625be1ad9).
- Moonlight Common C, SDL GameControllerDB and qmdnsengine: the upstream pinned
  application submodules are included in the source archive.
- Artemis Qt [commit afe2de7](https://github.com/wjbeckett/artemis/tree/afe2de7f2b24a2f6161f5672e8aa38450fa793ef)
  is a design/protocol reference; it is not substituted for Moonlight Common C.
- [Apollo](https://github.com/ClassicOldSong/Apollo),
  [Sunshine](https://github.com/LizardByte/Sunshine) and
  [Vibepollo](https://github.com/Nonary/Vibepollo) are host compatibility
  references; no host executable is included.

## Windows runtime dependencies

The pinned upstream `setup-deps.ps1` obtains **moonlight-qt-deps v19** x64
libraries. Their exact build scripts, patches, and pinned submodule source
revisions are available publicly at:

- [moonlight-qt-deps commit 7962127](https://github.com/moonlight-stream/moonlight-qt-deps/tree/79621271459ebb945343f58d7acd6ad24d402c38)
- [v19 upstream binary release](https://github.com/moonlight-stream/moonlight-qt-deps/releases/tag/v19)

To inspect/rebuild the native dependency sources, clone the exact revision
and recursively initialize the submodules; use the repository's Windows build
scripts and workflows. The upstream dependency licenses and original notices
apply to FFmpeg, SDL, SDL_ttf, sdl2-compat, libplacebo, dav1d, OpenSSL, Opus,
Discord RPC, Detours, and their own dependencies. The pinned revision contains
the individual dependency source/license pointers, patches and build scripts.

```sh
git clone https://github.com/moonlight-stream/moonlight-qt-deps.git
cd moonlight-qt-deps
git checkout --detach 79621271459ebb945343f58d7acd6ad24d402c38
git submodule update --init --recursive
```

Qt 6.12.0 is distributed as shared libraries. Source, license terms, and build
instructions are available at the official Qt sources and documentation:

- [Qt 6.12.0 source archives](https://download.qt.io/archive/qt/6.12/6.12.0/single/)
- [Qt open source licensing](https://www.qt.io/licensing/open-source-lgpl-obligations)
- [Qt Windows build instructions](https://doc.qt.io/qt-6/windows-building.html)

The `licenses/` directory contains verbatim license files from the pinned
project revisions, including GPL/LGPL texts, and key Qt library licenses. See
`licenses/README.md` for exact origins and further attribution sources.

Users may replace compatible Qt shared libraries and rebuild the application
from source. No anti-tamper or signature requirement is imposed on user builds.
Microsoft Visual C++ runtime files are Microsoft's redistributable system
runtime, subject to Microsoft's redistribution terms, not the MoonlightHK GPL.

## Release gate

Keep the source archive, dependency source links, original license notices, and
SHA-256 checksums available alongside each published binary. Review the exact
bundled dependency notices and redistribution requirements before publishing
a draft. Do not imply that the GPL grants rights to unrelated trademarks or
third-party works. The historical `Modified_Source_Snapshot.zip` is not the
corresponding source for later releases.

## Indirect dependency follow-up

The v19 SDL_ttf dependency build enables vendored FreeType and HarfBuzz.
Their exact revisions and licenses are in licenses/README.md. Qt source-level
attributions are in licenses/Qt-attributions; compare them against the actual
deployed Qt libraries and plugins. The v19 Windows dependency workflow
selects Vulkan SDK 1.4.363.0 ([official SDK sources](https://vulkan.lunarg.com/sdk/home)).
The libplacebo recipe enables shaderc: verify actual linked shaderc,
glslang, SPIR-V tooling and other SDK component source revisions and notices.
Review FFmpeg's actual binary configuration, codec redistribution and any
applicable patent obligations. Keep any required corresponding source
available, including by mirroring it if original links cease to work.
See [release checklist](docs/RELEASE_CHECKLIST.md); matching application
source and hashes alone do not certify every dependency's compliance.

## Experimental Android source

The separate native Android source preparation pins [Moonlight Android 12.2](https://github.com/moonlight-stream/moonlight-android/tree/ac389578b6f2bfca107f21e6756355f48f56d81b)
and incorporates an original, small virtual-display request overlay informed by
[Artemis Android](https://github.com/ClassicOldSong/moonlight-android/tree/c5cf27f4dc822db0e863c4691e7a70c74bea977a).
The verbatim Artemis GPLv3 text is preserved in
[platforms/android/Artemis-LICENSE.txt](platforms/android/Artemis-LICENSE.txt).
Do not import the Android fork's binaries, model weights, icons, trademarks or
native core by inference from its root license. Keep inherited notices and
separate dependency terms unchanged. Before publishing an APK, provide the
exact matching Android source tree, pinned submodules, build scripts, native
dependency source/build provenance, notices and hashes; Windows source alone
is not corresponding source for an Android APK. See
[Android review](platforms/android/ARTEMIS_REVIEW.md).

## Test 1 feature provenance

The second Android patch adapts input gesture routing and selected vendor MediaCodec parameters from the supplied Artemis Android revision. The upstream Android native core remains pinned and intact. Desktop resolution scaling is informed by Artemis Qt; desktop native touch is already implemented by Moonlight Qt. See docs/FEATURE_PORTS.md and NOTICE.md. Android debug test bundles include the exact prepared source, native dependency sources, Java dependency source references/snapshots and notices. Further dependency distribution audit and production signing remain pending.

## Test 3 Android source change
Test 3 uses original Artemis Android c5cf27f and its pinned native core c9994368
rather than the historical Moonlight Android 12.2 overlay. The binary matching
source, original license and recursive dependencies must accompany the APK.
Test 3 rebuilds with the SHA-256-pinned Moonlight mobile-deps v4 archive, not
Noir prebuilt libraries. No MiDaS model or 3D runtime is included.
See [Android engineering bundle](platforms/android/ENGINEERING-ARTIFACT.md)
for exact sources, coordinates, notices and remaining redistribution review.

## Rust toolchain runtime core (Test 7)

- Pinned Rust source/toolchain: https://github.com/rust-lang/rust/tree/1.85.1 ; associated library dependencies/submodules pinned by that release. Upstream Apache-2.0/MIT and copyright notices: `hk-core/licenses/`.
- Project-specific Rust library: `hk-core/` (GPL-3.0-only, dependency-free Cargo manifest, `ffi` feature no-std). The two prepared frontend source trees copy the same allowlisted source bytes; distribution source archives include it. No prebuilt project Rust binaries are trusted.
