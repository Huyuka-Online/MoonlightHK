// SPDX-License-Identifier: GPL-3.0-only
#ifndef HK_UPDATE_CORE_H
#define HK_UPDATE_CORE_H
#include <stdint.h>
#include <stddef.h>
#ifdef __cplusplus
extern "C" {
#endif
/* Negative parse result means invalid. No pointer is retained. */
int32_t hk_update_parse(const uint8_t *data, size_t len);
int32_t hk_update_eligible(int32_t mode, int32_t installed, int32_t installed_test, int32_t candidate, int32_t candidate_test);
int32_t hk_update_prefer(int32_t mode, int32_t installed_test, int32_t candidate, int32_t candidate_test, int32_t best, int32_t best_test);
int32_t hk_update_normalize(int32_t stored, int32_t installed_test, int32_t participated);
/* Platform-specific configuration profiles preserve native frontend semantics. */
enum { HK_CONFIG_DESKTOP = 0, HK_CONFIG_ANDROID = 1 };
int32_t hk_config_default_bitrate(int32_t platform, int32_t width, int32_t height, int32_t fps, int32_t yuv444);
int32_t hk_config_sensitivity(int32_t platform, int32_t value);
int32_t hk_config_scale(int32_t platform, int32_t value);
int32_t hk_config_scaled_dimension(int32_t dimension, int32_t percent);
int32_t hk_config_fractional_rate_milli(int32_t value);
int32_t hk_config_positive_or(int32_t value, int32_t fallback);
float hk_config_android_fps(float value);
int32_t hk_config_is_native_resolution(int32_t width, int32_t height);
uint64_t hk_config_parse_resolution(const uint8_t *data, size_t len);

#ifdef __cplusplus
}
#endif
#endif
