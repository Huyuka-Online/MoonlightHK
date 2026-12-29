# Release checklist

A successful compilation alone is not a release gate. The next regular stable after test slot 9 has standing maintainer approval; set the approval marker and verify the actual payload:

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
- [ ] Publish only a reviewed version recorded in release/approved-version.txt, after applicable checks and local/remote digest/size verification; never overwrite a published
  release or reuse its tag for changed assets. Increment the version.

## Version allocation (required for new releases)

- [ ] Confirm channel and version range in [version and release policy](RELEASE_VERSION_POLICY.md): regular stable patch 0, test slot 1–9, stable hotfix TH (test slot T and positive revision H); compare project-specific version tuples, not raw patch numbers; no reused tags or lower updates.
- [ ] Stable hotfix continues from the current test source; verify the full integrated build and obtain stable approval, then retain the fix in the test/platform sources.
- [ ] Confirm matching application version, global test number, channel, project-specific version ordering, strictly increasing Android versionCode and existing signing identity on the released artifacts; verify hotfix-to-next-test upgrade (e.g. 0.6.31 to 0.6.4).
- [ ] Confirm stable/hotfix approval marker, or numbered prerelease status for a test; never mark a test Latest.

## 0.5.0 audit

Initial Build 3 Windows distribution compiled and all three SHA-256 file
hashes matched. The actual source archive included patched source and
recursive submodules. The initial portable ZIP omitted some submodule
license texts and the font notice. These and additional Qt/SDL_ttf dependency
notices were included in the licensing refresh build (Actions run 52136147461). Its package checksums passed and the 0.5.0 release draft was refreshed successfully. Installed payload, actual runtime dependency/notice coverage, branding and
device-specific details still require verification. As of 2026-12-28, the
maintainer has signed off on the 0.5.0 development/initial device-test baseline;
this is not a separate confirmation of every publication or dependency audit
item. Actual 0.5.0-to-0.5.1 update verification remains open. This checklist is a technical
review, not a legal certification.

## 0.5.1 upgrade release

The maintainer approved direct publication of subsequent checked releases and
published 0.5.0. Windows 0.5.1 changes only the application version; no new native
Windows dependencies or features are introduced. Platform preparation jobs
must not attach their experimental binaries to the Windows release. Record
actual upgrade results after publication; do not represent unverified platforms
as supported. Outstanding distribution/license reviews remain applicable.

## 0.5.2 help and community maintenance

- Verify toolbar help/shortcut, pairing/troubleshooting, decoder and controller help destinations.
- Verify the community button is absent; Discord Rich Presence remains unchanged.
- Confirm independent help is publicly accessible and included in matching source.
- Test installation/update and preservation of existing settings and pairing on real devices.

## Final test slot promotion

The maintainer granted standing approval on 2026-12-28: after the last numbered test slot (`0.X.9`), promote the integrated source to the next regular stable (`0.(X+1).0`) without requesting a separate approval. Set the normal stable approval marker to that version, keep the test number at zero, and run all mandatory build, signature, source, asset and remote-integrity gates before publication. Do not create another test slot or reuse a test tag. Hotfixes during earlier slots retain the existing policy. Real-device coverage is recorded separately and must not be claimed without evidence.

## Bilingual release descriptions (required)

Restore the 0.5.2 release layout with a complete English section followed by a complete Korean section. Both sections include direct links to every published asset, concrete version-specific changes (including code/module changes for tests), notes and limitations, and source/credits. Link the changelog, feature review and help for further detail; those links do not replace the release summary. Distinguish compilation/CI from real-device acceptance and distinguish experimental source preparation from shipped packages.

Before building a new version, add or update release/notes/<version>.md with exactly four headings: English changes, English notes, Korean changes, Korean notes (each a level-two heading). Both changes sections require concrete bullet points. The publisher renders the bilingual release body from this file and the exact packaged asset names, and refuses missing or malformed notes or mismatched assets. Never republish or change existing assets or tags to correct release wording; a reviewed description-only edit is permitted if tag, title, channel, signing and all file identities/digests remain unchanged.
