# Version and release policy

Maintainer decision following Test 6 (0.5.9), 2026-12-28. Apply to newly published releases. Existing release tags and artifacts remain immutable.

| Application version | Channel | GitHub release |
| --- | --- | --- |
| 0.X.0 | Regular stable | v0.X.0, approved stable, marked Latest |
| 0.X.1 through 0.X.9 | Numbered public test | test-N (monotonically increasing global test number), prerelease, never Latest |
| 0.X.TH | Stable hotfix continued from test T with hotfix revision H | v0.X.TH, approved stable, marked Latest |

In the final component, T is a single digit 1–9 (the originating test slot); H is a positive decimal hotfix revision with no leading zero. For example, 0.6.3 is a test, 0.6.31 is its first hotfix, 0.6.32 is its second hotfix, and 0.6.310 is its tenth hotfix. Additional public test development then advances to 0.6.4 (not 0.7.x solely because a hotfix occurred). Hotfixes use the **current test source as their baseline**, not an independent older stable-source backport. Apply the fix, validate the resulting integrated build and obtain approval before publishing it as a stable hotfix. Retain the corrections when continuing test development.

All platforms share the application version of the release. The global test number N is distinct from T and never reuses an existing tag. Android stable and test distributions retain the same package ID and permanent signing certificate.

## Standing approval at the final test slot

The maintainer granted standing approval on 2026-12-28: after the last numbered test slot (`0.X.9`), promote the integrated source to the next regular stable (`0.(X+1).0`) without requesting a separate approval. Set the normal stable approval marker to that version, keep the test number at zero, and run all mandatory build, signature, source, asset and remote-integrity gates before publication. Do not create another test slot or reuse a test tag. Hotfixes during earlier slots retain the existing policy. Real-device coverage is recorded separately and must not be claimed without evidence.

## Project-specific version ordering

The display version is not ordinary SemVer precedence. Parse the first two components numerically. Interpret the third component as (test slot, hotfix revision): 0 becomes (0,0), a single nonzero digit T becomes (T,0), and a multi-digit component TH becomes (T,H). Reject ambiguous zero or leading-zero revisions. Compare the tuple (major, minor, test slot, hotfix revision) lexicographically as integers.

Examples (oldest to newest): 0.6.0, 0.6.1, 0.6.2, 0.6.3, 0.6.31, 0.6.32, 0.6.310, 0.6.4, 0.6.41, 0.6.5, 0.7.0. A hotfix of an earlier slot is not an upgrade from a later slot. Continue the current test slot rather than issue out-of-order fixes.

- Stable and hotfix releases require an approval marker in release/approved-version.txt (the next regular release after slot 9 is already authorized; other stable hotfixes require their applicable approval) and release/test-build.txt = 0. Numbered tests use release/test-build.txt > 0, unused test tags, and prerelease status. All existing build, signature, source and integrity gates remain mandatory.
- Stable-only users receive newer stable and hotfix releases. Temporary testers return to stable on installation of a newer stable/hotfix; continuous-test users remain on their selected test channel. The ordering logic and channel filter are independent.
- The 0.6.0 candidate implements the Qt and Android update-checker parsers and comparators, release and installer checks, and the Android versionCode generator. Record outstanding real-device regression checks; standing approval permits release after the mandatory distribution gates even when broad physical-device coverage remains pending. Do not compare the final component as a single integer or rely on generic SemVer comparisons. Confirm installation and retained settings on both platforms.
- Android candidate versionCode encoding: major × 100,000,000 + minor × 100,000 + test slot × 10,000 + hotfix revision. Validate minor 0–999, revision 0–9999 and the Android versionCode limit; reject overflow or invalid suffixes. Example: 0.6.3=630000, 0.6.31=630001, 0.6.32=630002, 0.6.4=640000. It stays strictly increasing across the new scheme and the existing 0.5.x codes. Changing the version label alone is not sufficient.
- Test cases must cover 0.6.31 < 0.6.4, 0.6.39 < 0.6.310 < 0.6.4, 0.6.4 > 0.6.31, 0.7.0 > 0.6.99, no downgrade/equal-version offers, channel selection, Android migration from the existing 0.5.9 versionCode 5009, and transition from hotfix to later test. Use the same ordering in CI and release gating. Keep the existing published clients and release assets intact.

## Transition from 0.5.x

Published v0.5.6 and Test 6 (0.5.9, tag test-6) remain immutable. The maintainer granted promotion of 0.6.0 under the final-slot rule on 2026-12-28. The version ordering/encoding is implemented and CI-tested. [Public v0.6.0](https://github.com/Huyuka-Online/MoonlightHK/releases/tag/v0.6.0) was published after the matching [Windows/Android release pipeline](https://github.com/Huyuka-Online/MoonlightHK/actions/runs/52292937673) passed; the maintainer reported UI acceptance; physical-device update and other runtime validation remain pending. Future regular releases following slot 9 have standing approval under the same rule.

Test 7 / 0.6.1 replaces the application update policy with a shared Rust implementation. The Python release/installer/versionCode checks remain independent and retain the same ordering; existing published releases and channel settings are unchanged.

## Release description format

Every stable and test release uses the bilingual 0.5.2 layout: the complete English section first, then the complete Korean section. Each has Downloads, Changes, Notes, and Source and credits. Provide direct asset links and the version-specific implementation summary, with concrete code/module changes for tests. Changelog/help links are supporting detail only. Maintain release/notes/<version>.md before publication; see [release checklist](RELEASE_CHECKLIST.md). Reviewed description-only corrections do not allocate a new version, change Latest, or permit replacing tags, assets, or signatures.
