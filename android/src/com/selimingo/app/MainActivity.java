package com.selimingo.app;

import android.Manifest;
import android.app.Activity;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.content.res.Configuration;
import android.graphics.Color;
import android.graphics.Insets;
import android.os.Build;
import android.os.Bundle;
import android.speech.tts.TextToSpeech;
import android.speech.tts.UtteranceProgressListener;
import android.view.WindowInsets;
import android.view.WindowInsetsController;
import android.webkit.*;
import android.widget.FrameLayout;
import java.io.ByteArrayInputStream;
import java.io.IOException;
import java.util.Locale;

/** Uygulama sayfasını cihazdaki dosyadan açar; telaffuzu telefonun metin okuma motoru söyler. İnternet izni yoktur. */
public class MainActivity extends Activity {
    static final String HOST = "selimingo.local";
    WebView web;
    TextToSpeech tts;
    volatile String durum = "bekle";
    PermissionRequest bekleyen;

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        FrameLayout kok = new FrameLayout(this);
        web = new WebView(this);
        kok.addView(web);
        setContentView(kok);
        boolean gece = (getResources().getConfiguration().uiMode & Configuration.UI_MODE_NIGHT_MASK) == Configuration.UI_MODE_NIGHT_YES;
        int zemin = gece ? Color.rgb(21, 24, 28) : Color.WHITE;
        kok.setBackgroundColor(zemin);
        web.setBackgroundColor(zemin);
        if (Build.VERSION.SDK_INT >= 30) {
            int acik = WindowInsetsController.APPEARANCE_LIGHT_STATUS_BARS | WindowInsetsController.APPEARANCE_LIGHT_NAVIGATION_BARS;
            getWindow().getInsetsController().setSystemBarsAppearance(gece ? 0 : acik, acik);
            getWindow().setDecorFitsSystemWindows(false);
            kok.setOnApplyWindowInsetsListener((v, w) -> {
                Insets i = w.getInsets(WindowInsets.Type.systemBars() | WindowInsets.Type.displayCutout() | WindowInsets.Type.ime());
                v.setPadding(i.left, i.top, i.right, i.bottom);
                return WindowInsets.CONSUMED;
            });
        }
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(false);
        s.setMediaPlaybackRequiresUserGesture(false);
        web.addJavascriptInterface(new Ses(), "SelimingoSes");
        web.setWebViewClient(new WebViewClient() {
            @Override public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) {
                if (HOST.equals(r.getUrl().getHost()) && "/index.html".equals(r.getUrl().getPath())) {
                    try { return new WebResourceResponse("text/html", "utf-8", getAssets().open("index.html")); }
                    catch (IOException e) { throw new RuntimeException(e); }
                }
                return "blob".equals(r.getUrl().getScheme()) ? null
                    : new WebResourceResponse("text/plain", "utf-8", 404, "Yok", null, new ByteArrayInputStream(new byte[0]));
            }
            @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) { return !HOST.equals(r.getUrl().getHost()); }
        });
        web.setWebChromeClient(new WebChromeClient() {
            @Override public void onPermissionRequest(PermissionRequest r) { runOnUiThread(() -> mikrofon(r)); }
        });
        tts = new TextToSpeech(this, k -> { hazirla(k); js("window.sesHazir&&sesHazir()"); });
        tts.setOnUtteranceProgressListener(new UtteranceProgressListener() {
            @Override public void onStart(String id) {}
            @Override public void onDone(String id) { js("sesBitti(" + id + ")"); }
            @Override public void onError(String id) { js("sesBitti(" + id + ")"); }
        });
        web.loadUrl("https://" + HOST + "/index.html");
        if (Build.VERSION.SDK_INT >= 33)
            getOnBackInvokedDispatcher().registerOnBackInvokedCallback(0, this::geri);
    }

    void hazirla(int k) { durum = k == TextToSpeech.SUCCESS && ingilizce() != null ? "ok" : "yok"; }
    Locale ingilizce() {
        for (Locale l : new Locale[]{Locale.UK, Locale.US, Locale.ENGLISH}) if (tts.isLanguageAvailable(l) >= TextToSpeech.LANG_AVAILABLE) return l;
        return null;
    }
    void js(String k) { runOnUiThread(() -> { if (web != null) web.evaluateJavascript(k, null); }); }

    void mikrofon(PermissionRequest r) {
        boolean ses = HOST.equals(r.getOrigin().getHost());
        for (String x : r.getResources()) ses &= PermissionRequest.RESOURCE_AUDIO_CAPTURE.equals(x);
        if (!ses) { r.deny(); return; }
        if (checkSelfPermission(Manifest.permission.RECORD_AUDIO) == PackageManager.PERMISSION_GRANTED) r.grant(r.getResources());
        else { bekleyen = r; requestPermissions(new String[]{Manifest.permission.RECORD_AUDIO}, 1); }
    }
    @Override public void onRequestPermissionsResult(int k, String[] p, int[] g) {
        if (bekleyen == null) return;
        if (g.length > 0 && g[0] == PackageManager.PERMISSION_GRANTED) bekleyen.grant(bekleyen.getResources()); else bekleyen.deny();
        bekleyen = null;
    }

    void geri() { web.evaluateJavascript("geri()", v -> { if (!"true".equals(v)) finish(); }); }
    @Override public void onBackPressed() { geri(); }
    @Override protected void onResume() { super.onResume(); web.onResume(); if ("yok".equals(durum)) { hazirla(TextToSpeech.SUCCESS); js("window.sesHazir&&sesHazir()"); } }
    @Override protected void onPause() { tts.stop(); web.onPause(); super.onPause(); }
    @Override protected void onDestroy() { tts.shutdown(); WebView w = web; web = null; w.destroy(); super.onDestroy(); }

    class Ses {
        @JavascriptInterface public String durum() { return durum; }
        @JavascriptInterface public void konus(String metin, String dil, float hiz, int id) {
            Locale l = "tr".equals(dil) ? new Locale("tr", "TR") : ingilizce();
            if (l == null || tts.setLanguage(l) < TextToSpeech.LANG_AVAILABLE) { js("sesBitti(" + id + ")"); return; }
            tts.setSpeechRate(hiz);
            if (tts.speak(metin, TextToSpeech.QUEUE_FLUSH, null, String.valueOf(id)) != TextToSpeech.SUCCESS) js("sesBitti(" + id + ")");
        }
        @JavascriptInterface public void sus() { tts.stop(); }
        @JavascriptInterface public void yukle() {
            runOnUiThread(() -> { try { startActivity(new Intent(TextToSpeech.Engine.ACTION_INSTALL_TTS_DATA)); } catch (Exception e) { try { startActivity(new Intent("com.android.settings.TTS_SETTINGS")); } catch (Exception x) { } } });
        }
    }
}
