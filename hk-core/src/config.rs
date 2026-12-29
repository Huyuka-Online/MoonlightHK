// SPDX-License-Identifier: GPL-3.0-only
//! Shared streaming-configuration policy; storage and device capability
//! decisions remain in the native frontends.
//!
//! The default bitrate table and interpolation are ported from Moonlight Qt
//! app/settings/streamingpreferences.cpp and Artemis/Moonlight Android
//! PreferenceConfiguration.java (original GPL-3.0 notices preserved).

const DESKTOP: i32 = 0;
const ANDROID: i32 = 1;
const PRESETS: [(i32, i32, f32); 6] = [
    (640, 360, 1.0),
    (854, 480, 2.0),
    (1280, 720, 5.0),
    (1920, 1080, 10.0),
    (2560, 1440, 20.0),
    (3840, 2160, 40.0),
];

// The production archive has no Rust std; use the platform's standard math
// primitives. Both frontends retain their old rounding precision.
#[cfg(feature = "ffi")]
fn sqrt32(value: f32) -> f32 {
    extern "C" { fn sqrtf(value: f32) -> f32; }
    unsafe { sqrtf(value) }
}
#[cfg(not(feature = "ffi"))]
fn sqrt32(value: f32) -> f32 { value.sqrt() }

#[cfg(feature = "ffi")]
fn sqrt64(value: f64) -> f64 {
    extern "C" { fn sqrt(value: f64) -> f64; }
    unsafe { sqrt(value) }
}
#[cfg(not(feature = "ffi"))]
fn sqrt64(value: f64) -> f64 { value.sqrt() }

fn positive_or(value: i32, fallback: i32) -> i32 {
    if value > 0 { value } else { fallback }
}

pub fn resolution_factor(width: i32, height: i32) -> f32 {
    // Use a wide product; invalid/large imported settings must not overflow.
    let pixels = i64::from(width) * i64::from(height);
    let mut previous_pixels = 0i64;
    let mut previous_factor = 0f32;
    for (index, &(w, h, factor)) in PRESETS.iter().enumerate() {
        let preset_pixels = i64::from(w) * i64::from(h);
        if pixels == preset_pixels || (index == 0 && pixels < preset_pixels) {
            return factor;
        }
        if pixels < preset_pixels {
            return (pixels - previous_pixels) as f32 / (preset_pixels - previous_pixels) as f32
                * (factor - previous_factor) + previous_factor;
        }
        previous_pixels = preset_pixels;
        previous_factor = factor;
    }
    previous_factor
}

pub fn default_bitrate(platform: i32, width: i32, height: i32, fps: i32, yuv444: bool) -> i32 {
    let (default_width, default_height) = if platform == ANDROID { (1280, 720) } else { (1920, 1080) };
    let width = positive_or(width, default_width);
    let height = positive_or(height, default_height);
    let fps = positive_or(fps, 60);
    let mut factor = resolution_factor(width, height);
    // Android's original estimator did not double bitrate for YUV 4:4:4.
    if platform != ANDROID && yuv444 { factor *= 2.0; }
    let scaled = if platform == ANDROID {
        // Java: Math.sqrt receives a value after the original f32 fps/60 division.
        let frame = (if fps <= 60 { f64::from(fps) } else { sqrt64(f64::from(fps as f32 / 60.0)) * 60.0 }) / 30.0;
        f64::from(factor) * frame
    } else {
        // Qt: qSqrt(float) and its subsequent arithmetic use f32.
        let frame = (if fps <= 60 { fps as f32 } else { sqrt32(fps as f32 / 60.0) * 60.0 }) / 30.0;
        f64::from(factor * frame)
    };
    // Both old estimators round positive values to the nearest whole Mbps.
    // Saturate only impossible imported values instead of integer overflow.
    ((scaled + 0.5) as i32).saturating_mul(1000)
}

pub fn sensitivity(platform: i32, value: i32) -> i32 {
    // Android intentionally permits negative and zero sensitivity (axis
    // reversal/disable). Do not impose the desktop slider's 50..200 range.
    let min = if platform == ANDROID { -200 } else { 50 };
    value.clamp(min, 200)
}

pub fn scale(platform: i32, value: i32) -> i32 {
    if platform == ANDROID {
        // Original Android host scale-factor preference: 20..200%, step 1.
        // Invalid imported values request the original neutral default.
        if (20..=200).contains(&value) { value } else { 100 }
    } else if (50..=100).contains(&value) && value % 5 == 0 {
        value
    } else { 100 }
}

pub fn scaled_dimension(dimension: i32, percent: i32) -> i32 {
    // Desktop negotiates the scaled stream dimensions locally; Android
    // instead passes its host-specific scaleFactor and never calls this.
    let percent = scale(DESKTOP, percent);
    if percent == 100 { dimension } else {
        (((i64::from(dimension) * i64::from(percent) / 100) & !1).max(128)) as i32
    }
}

pub fn fractional_rate_milli(value: i32) -> i32 {
    match value { 59940 | 119880 | 239760 => value, _ => 0 }
}

pub fn android_fps(value: f32) -> f32 {
    if value.is_finite() && value > 0.0 { value } else { 60.0 }
}

pub fn is_native_resolution(width: i32, height: i32) -> bool {
    !PRESETS.iter().any(|&(w, h, _)| width == w && height == h)
}

fn positive_decimal(bytes: &[u8]) -> Option<i32> {
    // Preserve Java Integer.parseInt's accepted leading plus and zeroes.
    let bytes = if bytes.first() == Some(&b'+') { &bytes[1..] } else { bytes };
    if bytes.is_empty() { return None; }
    let mut result = 0i32;
    for &b in bytes {
        if !b.is_ascii_digit() { return None; }
        result = result.checked_mul(10)?.checked_add(i32::from(b - b'0'))?;
    }
    if result > 0 { Some(result) } else { None }
}

pub fn parse_resolution(value: &[u8]) -> Option<(i32, i32)> {
    let mut parts = value.split(|&b| b == b'x');
    let w = positive_decimal(parts.next()?)?;
    let h = positive_decimal(parts.next()?)?;
    if parts.next().is_none() { Some((w, h)) } else { None }
}

#[no_mangle]
pub extern "C" fn hk_config_default_bitrate(platform: i32, width: i32, height: i32, fps: i32, yuv444: i32) -> i32 {
    default_bitrate(platform, width, height, fps, yuv444 != 0)
}
#[no_mangle]
pub extern "C" fn hk_config_sensitivity(platform: i32, value: i32) -> i32 { sensitivity(platform, value) }
#[no_mangle]
pub extern "C" fn hk_config_scale(platform: i32, value: i32) -> i32 { scale(platform, value) }
#[no_mangle]
pub extern "C" fn hk_config_scaled_dimension(dimension: i32, percent: i32) -> i32 { scaled_dimension(dimension, percent) }
#[no_mangle]
pub extern "C" fn hk_config_fractional_rate_milli(value: i32) -> i32 { fractional_rate_milli(value) }
#[no_mangle]
pub extern "C" fn hk_config_positive_or(value: i32, fallback: i32) -> i32 { positive_or(value, fallback) }
#[no_mangle]
pub extern "C" fn hk_config_android_fps(value: f32) -> f32 { android_fps(value) }
#[no_mangle]
pub extern "C" fn hk_config_is_native_resolution(width: i32, height: i32) -> i32 {
    if is_native_resolution(width, height) { 1 } else { 0 }
}
/// # Safety
/// With a non-null pointer and accepted length, the caller supplies len
/// readable bytes for the duration of this call. Returns packed positive
/// width and height; 0 means invalid. No pointer is retained.
#[no_mangle]
pub unsafe extern "C" fn hk_config_parse_resolution(value: *const u8, len: usize) -> u64 {
    if value.is_null() || !(1..=64).contains(&len) { return 0; }
    let bytes = unsafe { core::slice::from_raw_parts(value, len) };
    match parse_resolution(bytes) {
        Some((w, h)) => ((w as u64) << 32) | h as u64,
        None => 0,
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn bitrate_defaults_and_platform_precision() {
        for &(w, h, factor) in &PRESETS {
            assert_eq!(default_bitrate(DESKTOP, w, h, 60, false), factor as i32 * 2000);
            assert_eq!(default_bitrate(ANDROID, w, h, 60, false), factor as i32 * 2000);
            assert_eq!(default_bitrate(DESKTOP, w, h, 60, true), factor as i32 * 4000);
            assert_eq!(default_bitrate(ANDROID, w, h, 60, true), factor as i32 * 2000);
            assert_eq!(default_bitrate(DESKTOP, w, h, 240, false), factor as i32 * 4000);
        }
        assert_eq!(default_bitrate(DESKTOP, 0, 0, 0, false), 20000);
        assert_eq!(default_bitrate(ANDROID, 0, 0, 0, false), 10000);
        assert_eq!(default_bitrate(DESKTOP, 1080, 1920, 60, false), 20000);
        assert_eq!(default_bitrate(DESKTOP, i32::MAX, i32::MAX, 60, false), 80000);
    }
    #[test]
    fn valid_and_invalid_preferences() {
        assert_eq!(sensitivity(ANDROID, -200), -200);
        assert_eq!(sensitivity(ANDROID, 0), 0);
        assert_eq!(sensitivity(ANDROID, -300), -200);
        assert_eq!(sensitivity(DESKTOP, -1), 50);
        assert_eq!(scale(ANDROID, 137), 137);
        assert_eq!(scale(ANDROID, 200), 200);
        assert_eq!(scale(ANDROID, 0), 100);
        assert_eq!(scale(DESKTOP, 70), 70);
        assert_eq!(scale(DESKTOP, 71), 100);
        assert_eq!(scaled_dimension(1921, 75), 1440);
        assert_eq!(scaled_dimension(1081, 75), 810);
        assert_eq!(scaled_dimension(1921, 100), 1921);
        assert_eq!(fractional_rate_milli(119880), 119880);
        assert_eq!(fractional_rate_milli(120000), 0);
        assert_eq!(android_fps(59.94), 59.94);
        assert_eq!(android_fps(f32::NAN), 60.0);
        assert_eq!(parse_resolution(b"1920x1080"), Some((1920,1080)));
        assert_eq!(parse_resolution(b"+01920x1080"), Some((1920,1080)));
        assert_eq!(parse_resolution(b"2147483648x1080"), None);
        assert_eq!(parse_resolution(b"1920x1080x1"), None);
        assert_eq!(parse_resolution(b"0x1080"), None);
        assert_eq!(parse_resolution(b"x"), None);
        assert!(!is_native_resolution(1920,1080));
        assert!(is_native_resolution(1080,1920));
    }
}
