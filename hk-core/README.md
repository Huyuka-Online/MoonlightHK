# MoonlightHK shared Rust core — migration phase 1

The application update policy (version parser, ordering, channel eligibility,
candidate preference and participation normalization) is now implemented here.
Qt/C++ and Android/Java call a common C ABI via native adapters. No runtime
fallback reimplements the policy if the native library is absent.

Rust 1.85.1 is pinned. Production builds use the `ffi` feature, no Rust
standard library, no third-party Cargo dependencies, panic abort and no heap
allocation across the ABI. Ordinary native HTTP, platform signing, storage,
decoding, networking, input and UI stay in their existing implementations.

Run `cargo +1.85.1 test --locked` here for pure logic checks. From a prepared
source tree, qmake builds the target Rust archive using Python and Rustup.
Android Gradle builds all four Rust archives before NDK configuration; the
JNI shim is packaged as libhkupdate.so. Install Python and Rustup before
building. CI also exercises C++ and JNI callers against the actual Rust archive.

Project source: GPL-3.0-only. The linked compiler/runtime core and compiler
builtins originate from the pinned Rust toolchain; upstream copyright and
Apache-2.0/MIT license texts are in licenses/. Toolchain source:
https://github.com/rust-lang/rust/tree/1.85.1 (including the locked library
submodules/dependencies at that tag). No externally generated Rust code or
precompiled project core is shipped in the source archive.

ABI values are signed 32-bit integers. A negative parsed code is invalid;
valid versions use the project-specific sortable code. The input pointer is
borrowed only during parsing. The API is internal, not a stable external SDK.
