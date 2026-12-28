#!/usr/bin/env python3
"""Static Noir release gates (including Test 4); not an Android runtime test."""
import sys
from pathlib import Path
import xml.etree.ElementTree as ET
r=Path(sys.argv[1]); main=r/"app/src/main"
j=main/"java/com/limelight"; res=main/"res"
ns="{http://schemas.android.com/apk/res/android}"
app=ET.parse(main/"AndroidManifest.xml").getroot().find("application")
assert app.attrib[ns+"label"] == "@string/app_label"
launcher=next(a for a in app.findall("activity") if a.attrib.get(ns+"name")==".PcView")
assert launcher.attrib[ns+"label"] == "@string/app_label"
for path in ("jni/moonlight-core/libopus", "jni/moonlight-core/openssl",
             "assets/midas-midas-v2-w8a8.tflite",
             "java/com/limelight/utils/Stereo3DRenderer.java"):
    assert not (main/path).exists(), path
for path in (res/"layout/activity_pc_view.xml", res/"layout-land/activity_pc_view.xml",
             res/"layout/activity_app_view.xml"):
    xml=ET.parse(path)
    ids={x.attrib.get("{http://schemas.android.com/apk/res/android}id") for x in xml.iter()}
    assert "@+id/hkMenuButton" in ids, path
    assert "@+id/hkExitButton" not in ids, path
    assert not list(xml.iter("HorizontalScrollView")), path
    if path.name=="activity_app_view.xml": assert "@+id/hkBackButton" in ids
    assert "@+id/profilesButton" in ids
xml=ET.parse(res/"xml/preferences.xml")
keys={x.attrib.get("{http://schemas.android.com/apk/res/android}key") for x in xml.iter()}
assert {"hk_browse_layout","checkbox_ultra_low_latency","mouse_mode_list",
        "checkbox_enable_fullexdisplay","checkbox_smart_clipboard_sync",
        "checkbox_enable_perf_overlay_lite","checkbox_enable_perf_logging","hk_update_channel"} <= keys
assert "render_mode_list" not in keys
category_keys={x.attrib.get(ns+"key") for x in xml.getroot()}
assert None not in category_keys and len(category_keys)==len(xml.getroot())
settings=(j/"preferences/StreamSettings.java").read_text()
assert all('"' + key + '"' in settings for key in category_keys)
assert "pref.setVisible(visible.contains(pref.getKey()))" in settings
assert "getListView().scrollToPosition(0)" in settings
assert "hk_settings_section" in settings
assert "hkSettingsMenu" in settings and "hkSettingsRail" in settings
assert "settingsDrawer.openDrawer(settingsDrawerPane)" in settings
assert "menu.setVisibility(wide ? View.GONE : View.VISIBLE)" in settings
assert "androidx.drawerlayout.widget.DrawerLayout" in (res/"layout/activity_stream_settings.xml").read_text()
assert "MoonlightHK GitHub 릴리즈" in (res/"values-ko/hk_strings.xml").read_text()
assert "Artemis Nior Version by ClassicOldSong" not in (res/"values/strings.xml").read_text()
ui=(j/"HkUi.java").read_text()
assert "R.string.hk_end_session" in ui and "quitHost.run()" in ui
assert "confirmExit" not in ui
assert "this::confirmHkHostQuit" in (j/"AppView.java").read_text()
assert "hk_update_channel" in keys
from pathlib import Path
import re
root=Path(__file__).resolve().parents[2]
number=int((root/"release/test-build.txt").read_text())
version=re.search(r"^\+(\d+\.\d+\.\d+)$", (root/"Build1.patch").read_text().split("diff --git a/app/version.txt b/app/version.txt",1)[1].split("diff --git",1)[0],re.M).group(1)
assert f"TEST_BUILD = {number};" in (j/"HkUpdateChecker.java").read_text()
assert (j/"HkUpdatePolicy.java").is_file()
assert (res/"drawable/hk_launcher_foreground.xml").is_file()
assert (res/"drawable/hk_launcher_monochrome.xml").is_file()
assert "tryNumber >= 6" in (j/"binding/video/MediaCodecHelper.java").read_text()
assert "newExtendedLaunch" in (j/"nvstream/http/NvHTTP.java").read_text()
assert "vendor.qti-ext-output-sw-fence-enable.value" in (j/"binding/video/MediaCodecHelper.java").read_text()
assert "io.github.huyukaonline.moonlighthk" in (r/"app/build.gradle").read_text()
assert f'versionName "{version}"' in (r/"app/build.gradle").read_text()
sys.path.insert(0,str(root/"release"))
from version_policy import version_code, validate_channel
validate_channel(version, number, "test" if number else "candidate")
assert f"versionCode = {version_code(version)}" in (r/"app/build.gradle").read_text()
print("Noir source, version, resource and policy invariants passed")
