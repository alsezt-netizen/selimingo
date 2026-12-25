#!/usr/bin/env bash
# Hepsini derler: web sayfası, PDF defter, Windows programı, Android uygulaması. (Windows + Git Bash)
# Gerekenler: Python 3, Chrome, JDK 17, Android SDK (platform 36, build-tools 36.0.0)
# İmza: SELIMINGO_KEY (keystore yolu) ve SELIMINGO_PASS ortam değişkenleri
set -e
cd "$(dirname "$0")"; export PYTHONUTF8=1 MSYS_NO_PATHCONV=1; mkdir -p cikti
( cd kaynak && python uygulama.py && python defter.py )
pdf() { D=$(cygpath -m "$PWD"); "/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu --user-data-dir="$(cygpath -m "$(mktemp -d)")" --no-pdf-header-footer --print-to-pdf="$D/cikti/Selimingo-Defter.pdf" "file:///$D/cikti/defter.html" >/dev/null 2>&1; }
win() { /c/Windows/Microsoft.NET/Framework64/v4.0.30319/csc.exe /nologo /codepage:65001 /target:winexe /win32icon:windows\\selimingo.ico /resource:cikti\\Selimingo.html,app /out:cikti\\Selimingo.exe windows\\Program.cs; }
apk() {
  local SDK BT AJ B; SDK=$(cygpath -m "${ANDROID_HOME:-$LOCALAPPDATA/Android/Sdk}"); BT="$SDK/build-tools/36.0.0"; AJ="$SDK/platforms/android-36/android.jar"
  B=$(cygpath -m "$(mktemp -d)"); cp -r android/. "$B/"; mkdir -p "$B/assets" "$B/cls" "$B/dex"; cp cikti/Selimingo.html "$B/assets/index.html"
  "$BT/aapt2.exe" compile --dir "$B/res" -o "$B/res.zip"
  "$BT/aapt2.exe" link -o "$B/a.apk" -I "$AJ" --manifest "$B/AndroidManifest.xml" -A "$B/assets" "$B/res.zip"
  javac -nowarn -encoding UTF-8 --release 11 -cp "$AJ" -d "$B/cls" "$B"/src/com/selimingo/app/*.java 2>&1 | grep -vE "^Note:|^warning" || true
  java -cp "$BT/lib/d8.jar" com.android.tools.r8.D8 --release --min-api 24 --lib "$AJ" --output "$B/dex" $(find "$B/cls" -name '*.class')
  python -c "import zipfile,sys;zipfile.ZipFile(sys.argv[1],'a',zipfile.ZIP_DEFLATED).write(sys.argv[2],'classes.dex')" "$B/a.apk" "$B/dex/classes.dex"
  "$BT/zipalign.exe" -f 4 "$B/a.apk" "$B/b.apk"
  java -jar "$BT/lib/apksigner.jar" sign --ks "$SELIMINGO_KEY" --ks-pass env:SELIMINGO_PASS --out cikti/Selimingo.apk "$B/b.apk"
  java -jar "$BT/lib/apksigner.jar" verify cikti/Selimingo.apk; rm -rf "$B"
}
pdf & P=$!; win & W=$!; apk & A=$!; wait $P; wait $W; wait $A
ls -l cikti
