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
#ifdef __cplusplus
}
#endif
#endif
