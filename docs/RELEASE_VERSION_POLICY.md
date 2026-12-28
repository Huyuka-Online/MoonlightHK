# Version and release policy

Maintainer decision following Test 6 (0.5.9), 2026-12-28. Apply this policy to newly published versions; do not rename, delete, reclassify, or replace historical releases and tags.

| Application version | Channel | GitHub release |
| --- | --- | --- |
| 0.X.0 | Regular stable | v0.X.0, approved stable, marked Latest |
| 0.X.1 through 0.X.9 | Numbered public test | test-N (monotonically increasing global test number), prerelease, never Latest |
| 0.X.10 and above | Stable hotfix | v0.X.10, v0.X.11, etc., approved stable, marked Latest |

All components (Windows, Android, and other platform sources) use the same application version for a release. Test numbers are independent of the third version component and never reset or reuse a published tag. Test and stable Android distribution packages retain the same package ID and permanent signing certificate.

## Progression and hotfix handling

- A normal cycle begins with an approved stable 0.X.0. Subsequent public test builds are 0.X.1–0.X.9; a successful tested feature cycle can be promoted to the next minor stable 0.(X+1).0 after maintainer approval and all release gates.
- If the stable line needs an urgent fix during testing, branch from the actual current stable source, backport only the required correction and reviewed dependencies, and release the next free hotfix version: 0.X.10, 0.X.11, etc. Do not promote unrelated, unverified test features merely to fix stable. Merge/port the correction back into the development line and shared platform sources.
- Compare the version components numerically, not lexicographically. 0.X.10 is higher than 0.X.9 and any same-minor test version. Preserve the rule that newly distributed tests must be newer than the current stable: once a hotfix closes the same-minor public test range, do not publish a lower-numbered test in that cycle. Continue internal validation until the next approved minor stable and its test cycle. This avoids downgrade/update dead ends.
- Regular releases and hotfixes use the stable channel and require release/approved-version.txt approval and release/test-build.txt = 0. Tests use a positive, unused global test number, release/test-build.txt > 0, and GitHub prerelease status. Existing CI approval, signature, artifact integrity and source gates remain mandatory.
- Stable-only users receive regular stable and stable hotfixes. Temporarily enrolled test users return to stable when a strictly newer stable/hotfix is installed under the existing update policy. Continuous-test users remain on the numbered test channel; do not silently switch their channel or downgrade.
- Android currently computes versionCode as major × 1,000,000 + minor × 1,000 + patch. Reserve patch 10–999 for hotfixes in this encoding; revisit the encoding before any component would overflow its allocated range. Keep versionCode strictly increasing.

## Transition from 0.5.x

The existing stable v0.5.6 and Test 6 (0.5.9, tag test-6) are historical exceptions to the new naming rule and remain immutable. The next planned regular stable would be 0.6.0 if approved. If a stable hotfix is necessary first, use 0.5.10 (then 0.5.11 if needed), not a new 0.5.6 or a reclassified test. No new build or stable promotion is authorized by this policy document alone.
