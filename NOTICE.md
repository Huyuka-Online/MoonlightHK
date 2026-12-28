# Copyright, upstream credits and modification notice

MoonlightHK is an independent, unofficial derivative of Moonlight Qt,
maintained by Huyuka-Online with ChatGPT-assisted development. The original
projects, contributors and third-party authors retain their copyrights.

- [Moonlight Qt](https://github.com/moonlight-stream/moonlight-qt), base 6.2.0,
  revision de2467e433821664cdd2224aad8c89a625be1ad9.
- [Moonlight Common C](https://github.com/moonlight-stream/moonlight-common-c)
  and the recursively pinned upstream submodules.
- [Artemis Qt](https://github.com/wjbeckett/artemis), reference revision
  afe2de7f2b24a2f6161f5672e8aa38450fa793ef.
- [Artemis Android](https://github.com/ClassicOldSong/moonlight-android),
  reference revision c5cf27f4dc822db0e863c4691e7a70c74bea977a. See
  platforms/android/ARTEMIS_REVIEW.md and the verbatim reference license.
- [Apollo](https://github.com/ClassicOldSong/Apollo),
  [Sunshine](https://github.com/LizardByte/Sunshine) and
  [Vibepollo](https://github.com/Nonary/Vibepollo): host compatibility and
  protocol references, not host binaries distributed by MoonlightHK.
- Original dependency, embedded font and artwork authors: see licenses/
  and the corresponding upstream source. Inherited Moonlight and Discord
  branding belongs to its respective owners.

## Modification notice

Modified 2026-12-27 through 2026-12-28 (Builds 1–5): Apollo virtual display and
app UUID requests, explicit host app quit action, independent application
settings identity, Korean labels, opt-in clipboard sync, versioning, Windows
installer/portable packaging and release check/update workflow. Build 4 bumps the Windows application version only and adds
separate experimental platform preparation scripts and release automation.
Build 5 replaces in-app documentation links with original MoonlightHK help
and removes the upstream Discord community button pending a dedicated server.
Build1.patch records the exact changed files and modifications; see
CHANGELOG.md and SOURCE_INFO.txt. Original copyright and license notices,
including upstream additional permissions, are preserved.

Experimental Android source preparation (2026-12-28): independent
Moonlight Android 12.2 baseline with a new opt-in virtual-display request
informed by Artemis Android; the pinned upstream native core is unchanged.
This overlay was verified in the previous engineering APK; production release
approval remains pending.

Test 1 candidate (2026-12-28; 0.5.3): selected original Artemis Android
Game.java / MediaCodecHelper.java input and MediaCodec parameter concepts,
independently adapted to pinned newer Moonlight Android in
platforms/android/Artemis-input-decoder.patch. The Qt resolution scaling concept
is informed by Artemis Qt session/preferences; native touch/pen is existing
Moonlight Qt protocol support, now selectable. Startup checks restore original
Moonlight behavior using the independent MoonlightHK release feed. New code is
GPLv3-compatible and original notices remain unchanged. No older fork core,
prebuilt fork libraries, proprietary assets or model weights are imported.

Test 2 staged changes: Android app UUID forwarding and trackpad sensitivity concepts from original Artemis Android; fractional host display request informed by Artemis Qt and Apollo src/nvhttp.cpp (mode parser accepts fractional rates as millihertz). Current Moonlight Common C integer stream FPS is unchanged. No fork code/core replacement.

The application is distributed under GNU GPL version 3 (LICENSE). Existing
GPLv3-or-later or more-permissive terms remain applicable to their respective
material. Third-party licenses apply separately. No warranty is provided
except as required by applicable law.

No affiliation or endorsement by any upstream project is implied. The GPL does
not grant trademark rights. Inherited artwork and branding require a separate
review before broad distribution. Names identify origins and compatibility.

Matching application source: https://github.com/Huyuka-Online/MoonlightHK/releases
See THIRD_PARTY_SOURCES.md for dependency sources and build instructions.

## Test 3 modification notice (Android)
The original Artemis Android (formerly Moonlight Noir) revision listed above is
the Android application source base, including its pinned Common C fork and
recursive ENet. Moonlight Android 12.2 is retained as an earlier integration and
mobile dependency/build reference. Test 3 patches the original code for bounded
decoder retries, diagnostic logging, paired certificate checking, clipboard
bounds, explicit command confirmation, host quit and update actions,
portrait/landscape selection, identity and configuration migration.
Original contributors and license terms are unchanged; original prebuilt
native libraries, model weights, optional AI 3D dependencies and branded
launcher/store assets are not redistributed. See platforms/android/ENGINEERING-ARTIFACT.md.


### Test 4 modifications
MoonlightHK radial HK artwork adapts the Moonlight visual motif with project-specific mint HK lettering; desktop SVG and generated platform icon formats, and Android vector artwork are supplied in the corresponding patches. Existing Moonlight attribution and GPL terms remain. Test 4 update policy, UI, input and guide changes are MoonlightHK modifications.


0.6.0 candidate: UI navigation and version/update ordering revisions. Artemis Android/Noir copyright and license remain preserved. The original Vietnamese update label credited ZeronX for localization; retain that attribution here when changing the label to the MoonlightHK release page. No original streaming core replacement.

## Shared Rust update core (Test 7)

Original MoonlightHK `hk-core` source is GPL-3.0-only. The pinned Rust 1.85.1 compiler/runtime core and compiler-builtins have upstream license and copyright notices in `hk-core/licenses/` from https://github.com/rust-lang/rust/tree/1.85.1. Production library uses no Rust std or third-party Cargo crates. Windows and Android distribution bundles retain these notices and corresponding project source.
