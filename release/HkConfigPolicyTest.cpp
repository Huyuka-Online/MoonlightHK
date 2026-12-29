// SPDX-License-Identifier: GPL-3.0-only
#include "hk_update_core.h"
#include <array>
#include <cassert>
#include <cmath>
#include <iostream>
#include <string>
#include <utility>

// Independent reference for the previously shipped Qt 0.6.1 estimator.
static int legacyBitrate(int width, int height, int fps, bool yuv444) {
    const int pixels[] = {640*360, 854*480, 1280*720, 1920*1080, 2560*1440, 3840*2160};
    const int factors[] = {1, 2, 5, 10, 20, 40};
    int area = width * height;
    float factor = 40.f;
    for (int i = 0; i < 6; ++i) {
        if (area == pixels[i]) { factor = factors[i]; break; }
        if (area < pixels[i]) {
            factor = i == 0 ? factors[0] : float(area-pixels[i-1])/(pixels[i]-pixels[i-1])*(factors[i]-factors[i-1])+factors[i-1];
            break;
        }
    }
    if (yuv444) factor *= 2;
    float frame = (fps <= 60 ? fps : std::sqrt(fps / 60.f) * 60.f) / 30.f;
    return int(std::round(factor * frame)) * 1000;
}

int main() {
    const std::pair<int,int> resolutions[] = {{640,360},{854,480},{1280,720},{1920,1080},
      {2560,1440},{3840,2160},{1921,1081},{1080,1920},{1920,1200},{2560,1080},
      {3440,1440},{800,600},{960,544},{3200,1800},{7680,4320},{160,120},{2048,1536}};
    int tested = 0;
    for (auto res : resolutions) {
        for (int fps=1; fps<=1000; ++fps) {
            for (int yuv=0; yuv<=1; ++yuv) {
                auto expected=legacyBitrate(res.first,res.second,fps,yuv!=0);
                auto actual=hk_config_default_bitrate(HK_CONFIG_DESKTOP,res.first,res.second,fps,yuv);
                if (expected != actual) {
                    std::cerr << "Desktop bitrate mismatch " << res.first << "x" << res.second << "@" << fps
                              << " yuv=" << yuv << ": " << expected << " != " << actual << "\n";
                    return 1;
                }
                ++tested;
            }
        }
    }
    assert(hk_config_sensitivity(HK_CONFIG_DESKTOP,49)==50);
    assert(hk_config_sensitivity(HK_CONFIG_DESKTOP,201)==200);
    assert(hk_config_sensitivity(HK_CONFIG_ANDROID,-200)==-200);
    assert(hk_config_scale(HK_CONFIG_DESKTOP,55)==55);
    assert(hk_config_scale(HK_CONFIG_DESKTOP,56)==100);
    assert(hk_config_scale(HK_CONFIG_ANDROID,137)==137);
    assert(hk_config_scaled_dimension(1921,75)==1440);
    assert(hk_config_scaled_dimension(1921,100)==1921);
    assert(hk_config_fractional_rate_milli(59940)==59940);
    assert(hk_config_fractional_rate_milli(60000)==0);
    assert(hk_config_positive_or(-1,60)==60);
    std::cout << "Qt configuration parity passed: " << tested << " bitrate cases and validation rules\n";
}
