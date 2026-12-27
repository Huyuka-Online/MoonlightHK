# Third-party license files

These files are copied verbatim from the exact source revisions used by the upstream dependency build, or from the Qt 6.12.0 source release. They do not replace the copyright and attribution information in each corresponding source tree. Qt's bundled third-party attributions are listed in the [Qt 6.12 licensing documentation](https://doc.qt.io/qt-6/licenses-used-in-qt.html). Review the attribution pages for the modules and actual deployed DLLs, including indirect dependencies. The repository [THIRD_PARTY_SOURCES.md](../THIRD_PARTY_SOURCES.md) explains how to obtain and rebuild the source.

| Library | Exact source |
| --- | --- |
| SDL | [Source revision](https://github.com/libsdl-org/SDL/tree/829a65d769d935c4852f8159e964312c0957260a) |
| SDL_ttf | [Source revision](https://github.com/libsdl-org/SDL_ttf/tree/a883e490e30fb44a5336ea3dcb990c6982c5216f) |
| sdl2-compat | [Source revision](https://github.com/libsdl-org/sdl2-compat/tree/e4df8a55f20da762290a78c2bbe8f8d89d01486a) |
| FFmpeg | [Source revision](https://github.com/FFmpeg/FFmpeg/tree/946fcce07b6dcd0331c8cc609192aeff5e1924f8) |
| OpenSSL | [Source revision](https://github.com/openssl/openssl/tree/c8bd5a57108599ac650bbae77fcabe3109dab2e8) |
| Opus | [Source revision](https://github.com/xiph/opus/tree/22244de5a79bd1d6d623c32e72bf1954b56235be) |
| Discord-RPC | [Source revision](https://github.com/cgutman/discord-rpc/tree/7bcf3b3fdd02d4d5072971ef1d5b4e6dd3a765dc) |
| Detours | [Source revision](https://github.com/microsoft/Detours/tree/9764cebcb1a75940e68fa83d6730ffaf0f669401) |
| Vulkan-Headers | [Source revision](https://github.com/KhronosGroup/Vulkan-Headers/tree/6802bb4733b63ed5efd3adb308a6c885ef180ea1) |
| QtBase | [Source revision](https://github.com/qt/qtbase/tree/v6.12.0) |
| QtDeclarative | [Source revision](https://github.com/qt/qtdeclarative/tree/v6.12.0) |
| QtSvg | [Source revision](https://github.com/qt/qtsvg/tree/v6.12.0) |
| dav1d | [Source revision](https://github.com/videolan/dav1d/tree/54706fc6bc0cdecab7e9593974a4039cc038fca7) |
| libplacebo | [Source revision](https://github.com/haasn/libplacebo/tree/92b5ac6db79f4d680eb656692f7bf51e9606f42a) |

## Application components

application/ includes the original texts from the actual Build 3 source:
h264bitstream, SDL_GameControllerDB, Moonlight Common C, ENet, nanors and
qmdnsengine. ModeSeven/NOTICE.txt preserves the embedded font notice; it
does not grant additional rights.

## SDL_ttf vendored components

- [FreeType exact revision](https://github.com/libsdl-org/freetype/tree/535d2993d2cab67cc8b270132b1b1bcb62f269aa): LICENSE.TXT, FTL.TXT and GPLv2.TXT.
- [HarfBuzz exact revision](https://github.com/libsdl-org/harfbuzz/tree/950d232cdcd29e2e83a2099307e5624a8f1aa937): COPYING and src/ms-use/COPYING.

## Qt source-level attributions

Qt-attributions/ contains selected Windows-relevant source attribution
records (readable .txt) from QtBase and QtDeclarative v6.12.0, their referenced
license files and common license texts. This is a conservative source-level
collection, not a verified binary-specific SBOM. The actual deployed modules,
Qt kit and [Qt attribution documentation](https://doc.qt.io/qt-6/licenses-used-in-qt.html)
must be checked before final distribution; in particular review Wintab,
indirect Vulkan SDK/shader dependencies and platform-specific redistributables.
