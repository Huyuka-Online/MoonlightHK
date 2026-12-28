#!/usr/bin/env python3
"""Static Test 3 release gates; not an Android runtime test."""
import sys
from pathlib import Path
import xml.etree.ElementTree as ET
r=Path(sys.argv[1]); main=r/"app/src/main"
j=main/"java/com/limelight"; res=main/"res"
for path in ("jni/moonlight-core/libopus", "jni/moonlight-core/openssl",
             "assets/midas-midas-v2-w8a8.tflite",
             "java/com/limelight/utils/Stereo3DRenderer.java"):
    assert not (main/path).exists(), path
for path in (res/"layout/activity_pc_view.xml", res/"layout-land/activity_pc_view.xml",
             res/"layout/activity_app_view.xml"):
    xml=ET.parse(path)
    ids={x.attrib.get("{http://schemas.android.com/apk/res/android}id") for x in xml.iter()}
    assert "@+id/hkUpdateButton" in ids and "@+id/settingsButton" in ids, path
    if path.name=="activity_app_view.xml": assert "@+id/hkQuitButton" in ids
    assert "@+id/profilesButton" in ids
xml=ET.parse(res/"xml/preferences.xml")
keys={x.attrib.get("{http://schemas.android.com/apk/res/android}key") for x in xml.iter()}
assert {"hk_browse_layout","checkbox_ultra_low_latency","mouse_mode_list",
        "checkbox_enable_fullexdisplay","checkbox_smart_clipboard_sync",
        "checkbox_enable_perf_overlay_lite","checkbox_enable_perf_logging"} <= keys
assert "render_mode_list" not in keys
assert "TEST_BUILD = 3" in (j/"HkUpdateChecker.java").read_text()
assert "tryNumber >= 6" in (j/"binding/video/MediaCodecHelper.java").read_text()
assert "newExtendedLaunch" in (j/"nvstream/http/NvHTTP.java").read_text()
assert "vendor.qti-ext-output-sw-fence-enable.value" in (j/"binding/video/MediaCodecHelper.java").read_text()
assert "io.github.huyukaonline.moonlighthk" in (r/"app/build.gradle").read_text()
assert 'versionName "0.5.5"' in (r/"app/build.gradle").read_text()
print("Test 3 source, resource and policy invariants passed")
