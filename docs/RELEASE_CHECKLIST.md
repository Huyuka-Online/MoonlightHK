# Release checklist

A successful build is not release approval. Verify the actual payload:

- [ ] Original license, copyrighted notices, additional permissions and dated changes.
- [ ] Exact application source archive including recursive submodules,
  build/install scripts, source inputs and version; free source access beside
  binaries, sustained for as long as required by the applicable license.
- [ ] Corresponding dependency sources, patches, build scripts and source URL
  availability. Mirror source if otherwise unavailable.
- [ ] Actual DLLs, Qt plugins and statically linked libraries against attribution
  files; review Qt configuration, LGPL/GPL requirements, indirect native
  components including Vulkan SDK shader dependencies. Collected Qt notices
  are source-level, not a verified per-binary SBOM.
- [ ] Embedded fonts, inherited artwork and branding, redistribution terms and
  applicable codec patent obligations (separate from copyright licenses).
- [ ] All required notices are inside portable and installed payloads.
- [ ] Toolchain redistributable terms; users can replace compatible LGPL
  shared libraries and rebuild modified software.
- [ ] Public source/history, package and logs contain no private keys, tokens,
  credentials or other sensitive data. Never embed signing keys.
- [ ] Verify exact packages and SHA256SUMS; recheck after any asset replacement.
- [ ] Clean Windows installation/uninstallation, portable operation,
  independent settings, pairing, streaming, input, audio/video,
  Apollo launch/quit and clipboard.
- [ ] Test 0.5.0 to 0.5.1 in-app upgrade and settings/pairing retention.
- [ ] State unsigned-publisher status; do not silently bypass warnings.
- [ ] Publish only after applicable checks pass; never overwrite a published
  release or reuse its tag for changed assets. Increment the version.

## 0.5.0 audit

Initial Build 3 Windows distribution compiled and all three SHA-256 file
hashes matched. The actual source archive included patched source and
recursive submodules. The initial portable ZIP omitted some submodule
license texts and the font notice. These and additional Qt/SDL_ttf dependency
notices are included in the next packaging run. Installer payload, final
artifact hashes, actual runtime dependency/notice coverage, branding and
device testing still require verification. This checklist is a technical
review, not a legal certification.
