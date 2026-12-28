# MoonlightHK Test 3 Android engineering bundle
Android is based on original Artemis Android (Moonlight Noir), pinned to
c5cf27f4dc822db0e863c4691e7a70c74bea977a; its Common C submodule is
c999436858471dfefa7617af3b7dc03ec1644ce4 (recursive ENet included).
Desktop remains Moonlight Qt 6.2.0. Earlier Android 12.2 patches remain historical.
The upstream GPLv3 license and original notices are retained. Debug APK ID
io.github.huyukaonline.moonlighthk.debug; debug signing is ephemeral.
Signed distribution APK ID io.github.huyukaonline.moonlighthk.unofficial;
shared project certificate is required by the distribution workflow.
Back up earlier debug settings; migration is not guaranteed.

Build using JDK 21, Android platform 36, NDK 30.0.16248370 and the pinned
Gradle wrapper: in prepared hk-android, run ./gradlew :app:assembleNonRootDebug.
The APK carries four ABIs. The upstream Moonlight mobile-deps v4 archive
is SHA-256 pinned in app/build.gradle. Original Noir prebuilt Opus/OpenSSL,
MiDaS weights and 3D-specific code/deps, branding and store assets were removed.
The native library exact source is the previously reviewed
https://github.com/moonlight-stream/moonlight-mobile-deps/tree/0bf2944dde1dbdfbce8d60d33bfb39efd0c5e7a9
plus recursive Opus/OpenSSL/Expat submodules and original build recipes.

The bundled corresponding source tar includes the actual prepared project and
recursive application submodules, modification patch and provenance; binary
deletion payloads are deliberately omitted from the diagnostic diff. Dependency
archive includes exact native sources and Java direct-source snapshots for
OkHttp 4.12.0, JmDNS 3.6.5, ShieldControllerExtensions, Bouncy Castle 1.81,
Gson 2.13.1, SearchPreference v2.5.1, MPAndroidChart v3.1.0, Material 1.13.0.
JCodec 0.2.5 and AndroidX direct/transitive Maven source coordinates are recorded
with their original POMs and embedded notices; consult original releases and
matching Maven sources. APK-METADATA, RUNTIME-DEPENDENCIES,
Java-dependency-notices.zip and SHA256SUMS identify the exact engineering output.
Full redistribution audit remains pending; distribution signing requires the maintainer's fixed certificate.

## Device validation
- AYN Thor: compare stock/Noir/HK with H.264/HEVC/AV1, Ultra Low Latency off/on,
  60/120 Hz, frame pacing; record decoder attempt and actual decode latency.
  Configure success alone is not proof that firmware honors vendor keys.
- Windows and Android: test startup notifications and manual update buttons.
- Android: regular Sunshine then Apollo/Vibepollo; native multitouch, mouse
  modes, rotation, scaling, custom dimensions/bitrate, profile migration,
  virtual pads, quick menu, HUD, external-display controller and host Quit App.
- Test portrait, landscape, controller D-pad and touch, focus and rotation.
  External display mode uses one remote stream, not concurrent dual video.
- Clipboard is paired-HTTPS with a bounded text payload and opt-in auto sync;
  server commands require explicit confirmation. OTP pairing UI is disabled.
- MiDaS 3D, fully unified themes/console controller navigation and Rust rewrite
  deferred. Android core is the older Artemis fork: newer upstream fixes
  need selective porting and device/protocol regression checks.
