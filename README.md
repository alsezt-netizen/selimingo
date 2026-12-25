# SELİMİNGO

5. sınıf İngilizce için telaffuzlu, Türkçe açıklamalı çalışma uygulaması. İngilizcede zorlanan öğrenciler için hazırlandı; Türkiye Yüzyılı Maarif Modeli'nin 8 temasını izler ve ders kitabının sayfa numaralarını gösterir.

**Hemen aç:** https://alsezt-netizen.github.io/selimingo/

| Cihaz | Nasıl? |
|---|---|
| Android | [Selimingo.apk](https://github.com/alsezt-netizen/selimingo/releases/latest/download/Selimingo.apk) dosyasını indirip aç, "bilinmeyen kaynak" iznini ver |
| Windows | [Selimingo.exe](https://github.com/alsezt-netizen/selimingo/releases/latest/download/Selimingo.exe) dosyasını indir, çift tıkla |
| iPhone, iPad, diğer | Yukarıdaki adresi aç, "Ana Ekrana Ekle"yi seç |
| Kâğıt | [48 sayfalık PDF defter](https://github.com/alsezt-netizen/selimingo/releases/latest/download/Selimingo-Defter.pdf) |

## İçinde ne var?

- 730 kelime: ses, okunuş, Türkçe karşılık
- Türkçeden İngilizceye ve İngilizceden Türkçeye sözlük
- Altı çeşit alıştırma, okuma metinleri, konuşma ve yazma bölümü
- Yanlış yapılan kelimeler için tekrar listesi

Puanlar ve yazılanlar yalnızca kullanılan cihazda saklanır. Android uygulamasının internet izni yoktur. Bilgisayarda ve tarayıcıda seçilen sese göre okunan metin ses sağlayıcısına (örneğin Microsoft veya Google) gidebilir.

Bu, resmî bir Millî Eğitim Bakanlığı uygulaması değildir. Metinler ve alıştırmalar özgün olarak yazılmıştır; kelime seçiminde öğretim programı ile ders kitabının sözlüğünden yararlanılmıştır. Yazılı okunuşlar yaklaşıktır.

## Geliştirme

- `kaynak/`: kelimeler (`data.py`, `extra.py`, `more.py`), çeviriler (`tr.py`), uygulama sayfası (`app.html`), testler (`test.js`)
- `android/`, `windows/`: uygulama kabukları
- `docs/`: web adresinde yayınlanan sayfa

`./derle.sh` hepsini derler. Android imzası için `SELIMINGO_KEY` ve `SELIMINGO_PASS` ortam değişkenleri gerekir; anahtar bu depoda yoktur.
