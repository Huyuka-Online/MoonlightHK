// SPDX-License-Identifier: GPL-3.0-only
//! Pure, allocation-free update rules shared by desktop and Android.
#![cfg_attr(all(feature = "ffi", not(test)), no_std)]
#![deny(unsafe_op_in_unsafe_fn)]

pub mod config;

const INVALID: i32 = -1;
const MAX_VERSION_CODE: i32 = 2_100_000_000;
const STABLE: i32 = 0;
const UNTIL_STABLE: i32 = 1;
const CONTINUOUS_TEST: i32 = 2;
const PARTICIPATED: i32 = 4;

fn digits(part: &[u8]) -> Option<i32> {
    if part.is_empty() || part.len() > 5 || (part.len() > 1 && part[0] == b'0') {
        return None;
    }
    let mut value = 0i32;
    for &byte in part {
        if !byte.is_ascii_digit() {
            return None;
        }
        value = value * 10 + i32::from(byte - b'0');
    }
    Some(value)
}

/// Parse the canonical display version into the sortable Android ordering code.
/// 0.6.3, 0.6.31, and 0.6.4 become 630000, 630001, and 640000.
pub fn parse_version(input: &[u8]) -> Option<i32> {
    if input.len() > 17 {
        return None;
    }
    let mut sections = input.split(|&byte| byte == b'.');
    let major = digits(sections.next()?)?;
    let minor = digits(sections.next()?)?;
    let patch = sections.next()?;
    digits(patch)?;
    if sections.next().is_some() || major > 20 || minor > 999 {
        return None;
    }
    let slot = i32::from(patch[0] - b'0');
    let revision = if patch.len() == 1 { 0 } else {
        if patch[1] == b'0' {
            return None;
        }
        digits(&patch[1..])?
    };
    let code = i64::from(major) * 100_000_000
        + i64::from(minor) * 100_000 + i64::from(slot) * 10_000
        + i64::from(revision);
    if code > i64::from(MAX_VERSION_CODE) {
        None
    } else {
        Some(code as i32)
    }
}

fn valid(code: i32) -> bool {
    (0..=MAX_VERSION_CODE).contains(&code)
}

pub fn eligible(mode: i32, installed: i32, installed_test: i32, candidate: i32, candidate_test: i32) -> bool {
    if !valid(installed) || !valid(candidate) || candidate <= installed ||
        candidate_test < 0 || (candidate_test > 0 && candidate_test <= installed_test) {
        return false;
    }
    match mode {
        STABLE => candidate_test == 0,
        CONTINUOUS_TEST => candidate_test > 0,
        _ => true,
    }
}

pub fn prefer(mode: i32, installed_test: i32, candidate: i32, candidate_test: i32, best: i32, best_test: i32) -> bool {
    if !valid(candidate) {
        return false;
    }
    if !valid(best) {
        return true;
    }
    if mode == UNTIL_STABLE && installed_test > 0 && (candidate_test == 0) != (best_test == 0) {
        return candidate_test == 0;
    }
    if candidate != best {
        return candidate > best;
    }
    if (candidate_test == 0) != (best_test == 0) {
        return candidate_test == 0;
    }
    candidate_test > best_test
}

/// Return channel in bits 0..1, and the persisted participation flag in bit 2.
pub fn normalize(stored: i32, installed_test: i32, participated: bool) -> i32 {
    let mut mode = if (STABLE..=CONTINUOUS_TEST).contains(&stored) {
        stored
    } else if installed_test > 0 {
        UNTIL_STABLE
    } else {
        STABLE
    };
    if mode == UNTIL_STABLE {
        if installed_test > 0 {
            return mode | PARTICIPATED;
        }
        if participated {
            mode = STABLE;
        }
    }
    mode
}

/// # Safety
/// For a non-null pointer and a length in the accepted range, the caller must
/// provide that many readable bytes for this call. No pointer is retained.
#[no_mangle]
pub unsafe extern "C" fn hk_update_parse(data: *const u8, len: usize) -> i32 {
    if data.is_null() || !(1..=17).contains(&len) {
        return INVALID;
    }
    // SAFETY: the caller provides valid readable bytes during this call; the
    // range check bounds the read and the slice never leaves this function.
    let bytes = unsafe { core::slice::from_raw_parts(data, len) };
    parse_version(bytes).unwrap_or(INVALID)
}

#[no_mangle]
pub extern "C" fn hk_update_eligible(mode: i32, installed: i32, installed_test: i32, candidate: i32, candidate_test: i32) -> i32 {
    if eligible(mode, installed, installed_test, candidate, candidate_test) { 1 } else { 0 }
}

#[no_mangle]
pub extern "C" fn hk_update_prefer(mode: i32, installed_test: i32, candidate: i32, candidate_test: i32, best: i32, best_test: i32) -> i32 {
    if prefer(mode, installed_test, candidate, candidate_test, best, best_test) { 1 } else { 0 }
}

#[no_mangle]
pub extern "C" fn hk_update_normalize(stored: i32, installed_test: i32, participated: i32) -> i32 {
    normalize(stored, installed_test, participated != 0)
}

// Production artifacts have no Rust std or third-party crate dependencies.
// A panic is unrecoverable (never unwind across the C ABI).
#[cfg(all(feature = "ffi", not(test)))]
fn abort_process() -> ! {
    extern "C" { fn abort() -> !; }
    unsafe { abort() }
}

#[cfg(all(feature = "ffi", not(test)))]
#[panic_handler]
fn panic(_: &core::panic::PanicInfo<'_>) -> ! {
    abort_process()
}

// The precompiled core library retains a reference to its unwind personality
// even in panic-abort builds. There is no unwinder in this no-std archive;
// any attempt to enter it is fatal, never an exception through C/JNI.
#[cfg(all(feature = "ffi", not(test)))]
#[no_mangle]
pub extern "C" fn rust_eh_personality() -> ! {
    abort_process()
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn versions() {
        let values = [("0.5.6",560000),("0.5.9",590000),("0.6.0",600000),
            ("0.6.3",630000),("0.6.31",630001),("0.6.39",630009),
            ("0.6.310",630010),("0.6.4",640000),("0.7.0",700000),
            ("20.999.99999",2099999999)];
        for (version,code) in values {
            // Historical single-patch names use the new sortable code, not
            // the historical installed APK's actual versionCode.
            assert_eq!(parse_version(version.as_bytes()), Some(code));
        }
        for invalid in ["", "0.6", "0.6.0.1", "0.06.3", "0.6.031",
            "0.6.10","0.6.301","0.6.3-1","0.1000.1","21.0.0","0.6.310000",
            "0.6.３","0.6.1\0","0.6.1\n"] {
            assert_eq!(parse_version(invalid.as_bytes()), None, "{invalid:?}");
        }
        assert_eq!(parse_version(b"0.0.0"), Some(0));
    }

    #[test]
    fn policy() {
        let old = 590000; let stable = 600000; let test = 610000;
        assert!(eligible(STABLE, old, 6, stable, 0));
        assert!(!eligible(STABLE, stable, 0, test, 7));
        assert!(eligible(CONTINUOUS_TEST, stable, 0, test, 7));
        assert!(!eligible(CONTINUOUS_TEST, stable, 7, test, 7));
        assert!(!eligible(UNTIL_STABLE, test, 7, stable, 0));
        assert!(eligible(UNTIL_STABLE, 630000, 9, 630001, 0));
        assert!(eligible(CONTINUOUS_TEST, 630001, 0, 640000, 10));
        assert!(prefer(UNTIL_STABLE, 6, stable, 0, test, 7));
        assert!(!prefer(UNTIL_STABLE, 6, test, 7, stable, 0));
        assert!(prefer(UNTIL_STABLE, 0, test, 7, stable, 0));
        assert_eq!(normalize(-1, 0, false), STABLE);
        assert_eq!(normalize(-1, 7, false), UNTIL_STABLE | PARTICIPATED);
        assert_eq!(normalize(UNTIL_STABLE, 0, true), STABLE);
        assert_eq!(normalize(CONTINUOUS_TEST, 7, true), CONTINUOUS_TEST);
        assert_eq!(unsafe { hk_update_parse(core::ptr::null(), 3) }, INVALID);
    }
}
