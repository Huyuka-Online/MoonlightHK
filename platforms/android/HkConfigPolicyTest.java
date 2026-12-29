// SPDX-License-Identifier: GPL-3.0-only
package com.limelight.preferences;

import java.util.Arrays;

/** Exercise the actual JNI binding, comparing against the shipped Java formula. */
public final class HkConfigPolicyTest {
    private static int legacyBitrate(int width, int height, float fpsValue) {
        int fps = Math.round(fpsValue);
        double frame = (fps <= 60 ? fps : (Math.sqrt(fps / 60.f) * 60.f)) / 30.f;
        int[] pixels = {640*360,854*480,1280*720,1920*1080,2560*1440,3840*2160};
        int[] factors = {1,2,5,10,20,40};
        int area = width*height;
        float factor = 40;
        for (int i=0; i<pixels.length; ++i) {
            if (area == pixels[i]) { factor = factors[i]; break; }
            if (area < pixels[i]) {
                factor = i == 0 ? factors[0] :
                    ((float)(area-pixels[i-1])/(pixels[i]-pixels[i-1]))*(factors[i]-factors[i-1])+factors[i-1];
                break;
            }
        }
        return (int)Math.round(factor * frame) * 1000;
    }

    private static void require(boolean okay, String label) {
        if (!okay) throw new AssertionError(label);
    }

    public static void main(String[] args) {
        int[][] resolutions = {{640,360},{854,480},{1280,720},{1920,1080},{2560,1440},
            {3840,2160},{1921,1081},{1080,1920},{1920,1200},{2560,1080},{3440,1440},
            {800,600},{960,544},{3200,1800},{7680,4320},{160,120},{2048,1536}};
        int tested=0;
        for(int[] res:resolutions) {
            String size=res[0]+"x"+res[1];
            for(int fps=1;fps<=1000;fps++) {
                for(float rate:new float[]{fps, fps + 0.49f, fps + 0.50f, fps + 0.94f}) {
                    int expected=legacyBitrate(res[0],res[1],rate);
                    int actual=HkConfigPolicy.defaultBitrate(size, Float.toString(rate));
                    require(expected == actual, size+" @"+rate+" expected "+expected+" got "+actual);
                    tested++;
                }
            }
        }
        require(Arrays.equals(HkConfigPolicy.resolution("1921x1081"),new int[]{1921,1081}),"custom size");
        require(Arrays.equals(HkConfigPolicy.resolution("1920x"),new int[]{1280,720}),"corrupt size fallback");
        require(Arrays.equals(HkConfigPolicy.resolution("2147483648x720"),new int[]{1280,720}),"overflow fallback");
        require(HkConfigPolicy.fps("59.94")==59.94f,"fractional fps");
        require(HkConfigPolicy.fps("NaN")==60.0f && HkConfigPolicy.fps("bogus")==60.0f,"corrupt fps fallback");
        require(HkConfigPolicy.sensitivity(-200)==-200 && HkConfigPolicy.sensitivity(0)==0,"negative/zero sensitivity");
        require(HkConfigPolicy.sensitivity(-300)==-200,"invalid imported sensitivity");
        require(HkConfigPolicy.scale(20)==20 && HkConfigPolicy.scale(137)==137 && HkConfigPolicy.scale(200)==200,"Noir scale range");
        require(HkConfigPolicy.scale(201)==100,"invalid scale fallback");
        require(!HkConfigPolicy.isNativeResolution(1920,1080) && HkConfigPolicy.isNativeResolution(1080,1920),"resolution presets");
        System.out.println("Android JNI configuration parity passed: "+tested+" bitrate cases and validation rules");
    }
}
