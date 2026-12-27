// SPDX-License-Identifier: GPL-3.0-only
package com.limelight;
import com.limelight.binding.video.HkDecoderOptions;
import java.util.Map;

public final class HkFeaturePolicyTest {
    private static int checks;
    private static void check(boolean result, String name) {
        if (!result) throw new AssertionError(name);
        checks++;
    }
    public static void main(String[] args) {
        HkTouchRoute route = new HkTouchRoute();
        check(!route.consumes(), "initial legacy");
        route.begin(false);
        check(!route.consumes(), "unsupported host fallback");
        check(!route.cancel(), "no legacy cancellation");
        route.begin(true);
        check(route.isNative() && route.consumes(), "native gesture");
        check(route.cancel(), "cancel once");
        check(!route.isNative() && route.consumes(), "never switch mid-gesture");
        check(!route.cancel(), "no repeated cancel");
        route.end();
        check(!route.consumes(), "end resets");
        route.begin(true);
        route.end();
        check(!route.isNative(), "up resets");
        check(HkDecoderOptions.forDecoder("c2.qti.avc.decoder", false, false).isEmpty(), "all off");
        Map<String, Integer> qcom = HkDecoderOptions.forDecoder("c2.qti.avc.decoder", true, true);
        check(qcom.size() == 3 && qcom.get("vendor.qti-ext-output-fence.fence_type") == 1, "QTI sw fencing");
        check(HkDecoderOptions.forDecoder("OMX.qcom.video.decoder.avc", true, false).size() == 3, "OMX prefix");
        check(HkDecoderOptions.forDecoder("c2.qcom.hevc.decoder", true, false).size() == 3, "C2 qcom prefix");
        check(HkDecoderOptions.forDecoder("c2.mtk.hevc.decoder", false, true).size() == 4, "MTK profile");
        check(HkDecoderOptions.forDecoder("c2.mtk.hevc.decoder", true, false).isEmpty(), "manufacturer isolation");
        check(HkDecoderOptions.forDecoder("c2.android.avc.decoder", true, true).isEmpty(), "software isolation");
        check(HkDecoderOptions.forDecoder("c2.exynos.avc.decoder", true, true).isEmpty(), "other manufacturer");
        check(HkDecoderOptions.forDecoder(null, true, true).isEmpty(), "null safe");
        System.out.println("HK input and decoder policy: " + checks + " checks passed");
    }
}
