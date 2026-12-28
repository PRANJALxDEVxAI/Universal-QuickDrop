"""Adds the camera/QR-scanner settings to the generated Android project."""
import re
import shutil
from pathlib import Path

root = Path(__file__).parent / "android" / "app"

# --- AndroidManifest.xml ---
mf = root / "src/main/AndroidManifest.xml"
s = mf.read_text()
if "android.permission.CAMERA" not in s:
    s = s.replace("<application", '<uses-permission android:name="android.permission.CAMERA" />\n    <application', 1)
if "com.google.mlkit.vision.DEPENDENCIES" not in s:
    s = re.sub(r"(<application[^>]*>)",
               r'\1\n        <meta-data android:name="com.google.mlkit.vision.DEPENDENCIES" android:value="barcode_ui"/>',
               s, count=1)
mf.write_text(s)

# --- app/build.gradle (data binding is required by the scanner plugin) ---
bg = root / "build.gradle"
s = bg.read_text()
if "dataBinding" not in s:
    s = s.replace("android {", "android {\n    buildFeatures {\n        dataBinding true\n    }", 1)
bg.write_text(s)
# --- launcher icon (replace Capacitor's default one) ---
shutil.copytree(Path(__file__).parent / "icons", root / "src/main/res", dirs_exist_ok=True)
print("Android project patched OK")
