# Artemis Android reference integration (experimental)

Reviewed 2026-12-28. Keep the existing Moonlight Qt 6.2.0 desktop base and the
separate Moonlight Android 12.2 native base. Do not replace either streaming core.

## Provenance and license

- [Artemis Android (formerly Moonlight Noir), revision c5cf27f](https://github.com/ClassicOldSong/moonlight-android/tree/c5cf27f4dc822db0e863c4691e7a70c74bea977a), provided as source snapshot by the maintainer.
- [Moonlight Android, revision ac38957](https://github.com/moonlight-stream/moonlight-android/tree/ac389578b6f2bfca107f21e6756355f48f56d81b).
- Artemis root LICENSE.txt is GNU GPL v3; the unmodified copy is
  [Artemis-LICENSE.txt](Artemis-LICENSE.txt). Retain upstream and dependency
  notices, not replace their licenses with MoonlightHK authorship or terms.
  The supplied archive lacks the contents of its moonlight-common-c submodule
  and includes prebuilt native libraries and MiDaS model weights. None of
  those payloads, fork branding, or fork JNI source are imported here.
- Reference files: Artemis's NvHTTP.java launchApp(), StreamConfiguration.java
  virtualDisplay field, and Game.java/preference screen. The patch independently
  adapts the request to the newer upstream URL builder. The core is unchanged.
- Before distributing APKs, package exact Android corresponding source and
  recursive submodule source, native dependency provenance/build recipes and
  licenses, local modification notices, and APK/source SHA-256 checksums.
  The engineering workflow builds and may upload a temporary test bundle with corresponding source, dependency notices and SHA-256 checksums. It does not publish a GitHub Release.

## Portability review

| Feature | Android | Windows/macOS/Linux (shared Qt) |
| --- | --- | --- |
| Apollo virtual display | Added opt-in request on launch; no native core swap | Already in desktop cumulative patch |
| App UUID | Follow-up: app list, persistence, intent, launch; validate UUID | Already in desktop cumulative patch |
| Clipboard | Follow-up: paired HTTPS, foreground lifecycle, opt-in, verify limits | Existing experimental desktop implementation; validate host API |
| Native multitouch | Test 1: opt-in, gesture routing and cancellation; device validation pending | Existing Qt native SDL support; Test 1 native-vs-mouse option |
| Custom resolution / bitrate / scaling | Review current native implementation and Artemis options | Test 1 negotiated resolution scale; fractional FPS deferred |
| Fit/fill/stretch, pan/zoom, quick menu | Review UI code and gesture conflicts | Adapt concepts in Qt frontend, not Java UI |
| DeX, Joy-Con, foldable, virtual buttons | Android-specific tests | Desktop controller support remains its own implementation |
| MiDaS SBS 3D | Excluded; model/dependency licensing and performance not reviewed | Excluded |

The request remains independent of app UUID forwarding. It sends
`virtualDisplay=1` only for a new non-NVIDIA launch when explicitly enabled;
the setting is false by default, and resume and normal GFE requests are untouched.
Host support, permission and driver readiness are not guaranteed by the client.
Leave disabled on normal Sunshine hosts; it is a global per-client preference,
not automatic host detection.

## Engineering verification

1. Prepare from repository root:
   `python3 platforms/prepare.py android --output ../MoonlightHK-android`.
2. Confirm the settings screen has the Apollo experimental section in English
   and Korean; the switch starts disabled. Java package and JNI names remain
   upstream, debug APK has its independent MoonlightHK ID.
3. Run the pure Java launch-policy test (the engineering workflow does this):
   ```sh
   mkdir -p /tmp/hk-launch-test
   javac -d /tmp/hk-launch-test \
     ../MoonlightHK-android/app/src/main/java/com/limelight/nvstream/http/ApolloLaunchOptions.java \
     platforms/android/ApolloLaunchOptionsTest.java
   java -cp /tmp/hk-launch-test com.limelight.nvstream.http.ApolloLaunchOptionsTest
   ```
4. With JDK 25, SDK package android-37.0 and NDK 30.0.16248370, build
   `./gradlew :app:assembleNonRootDebug` in the prepared source checkout.
   The SDK name correction passed :app:assembleNonRootDebug on 2026-12-28 (run 52147582661). The separate test bundle is documented in ENGINEERING-ARTIFACT.md; no production APK or GitHub Release is published.
5. Real-device tests: regular Sunshine with switch off; compatible Apollo and
   Vibepollo with switch on and a ready driver; disconnect/resume with switch
   on; new launch with switch off; test paired host, resolution and refresh
   rate. Verify existing Moonlight/Artemis can coexist. Test Android phone and
   AYN Thor before broad distribution.
6. Desktop: Windows x64 and macOS arm64/x86_64 use the current Qt patch; no
   changes to its shipped 0.5.0–0.5.2 releases. Later cross-platform ports
   must advance a version only after review and builds.

## Version tags

Use `vMAJOR.MINOR.PATCH` for published releases, optionally SemVer
prerelease suffixes when applicable. Preserve the original commit and
corresponding binaries for each existing version; never retag a released
version to newer source. Engineering branches are not release tags.

## Test 1

The second patch adds native touch, Qualcomm and MediaTek decoder profiles, and the startup update notification. See [feature matrix](../../docs/FEATURE_PORTS.md) for design and real-device test criteria. The existing first patch and its tests are retained.

Test 2 staging: additional third Artemis-parity.patch adds optional paired app UUID lookup, fractional Apollo host display request and per-axis virtual trackpad sensitivity. Device/compile verification pending.
