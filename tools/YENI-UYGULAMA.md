# hyapps.app: yeni uygulama (ya da büyük sürüm) kontrol listesi

Arama motorları ve yapay zekâ asistanları (ChatGPT, Copilot, Claude, Perplexity) uygulamayı bulup önersin diye. Yeni bir
uygulama siteye eklenince ya da gizliliği/fiyatı/özellikleri değiştiren bir sürüm çıkınca baştan sona geç. (2026-11-28)

## Sayfalar
- [ ] `tools/build_<app>.py` tanıtım sayfası (EN + TR): `VideoGame`/`MobileApplication` şeması (`softwareVersion`,
      `datePublished`, `contentRating`, `availableLanguage`, `screenshot`), FAQPage, rehber bağlantıları. Onay gelince `LIVE = True`.
- [ ] `<app>/privacy.html` (EN + TR): uygulamanın **şu anki** davranışıyla aynı olmalı. ATT, reklam, analitik, CloudKit
      değişince politikayı ve yürürlük tarihini güncelle (Birbdoku 1.2'de ATT eklenmişti ama politika "izleme izni istemez" diyordu).
- [ ] Stüdyo genelindeki iddialar (`index.html`, `tr/index.html`, `tools/build_press.py`, `llms.txt`): "takip yok", "reklamsız"
      gibi cümleler yeni uygulamayla çelişmesin.
- [ ] Rehberler `tools/build_guides.py` (`EXTRA` listesi kalıbı):
  - **SSS sayfası** `/<app>/faq/` + `/<app>/tr/sss/` (bir bakış listesi + 15–18 soru: fiyat, reklam, iPad, internetsiz,
    iCloud, diller, çocuklar, iletişim). Fiyat ve reklam sıklığı yazma (değişir).
  - **Dürüst karşılaştırma** ("Best … for iPhone": nasıl seçilir listesi + 4–6 seçenek). Rakiplerin puanı/fiyatı yok,
    yalnız doğrulanmış bilinen bilgiler; bizim uygulama "bizim oyunumuz" diye belirtilir. Rakip adı sitede serbest,
    mağaza kelimelerinde yasak.
  - "X alternatifi", "X gibi oyunlar", başlangıç rehberi, kurallar/strateji.
- [ ] OG görselleri `swift tools/og.swift`.

## Yapay zekâ dosyaları
- [ ] `llms.txt` **elle yazılır**: "Games and apps" satırı (ne olduğu, özellikler, fiyat modeli, "Good fit for people who …",
      FAQ adresi) + "Guides" altına yeni rehberler + "Privacy" satırı.
- [ ] `tools/build_llms.py` `APPS` listesine ekle → `llms-full.txt` (tanıtım sayfasının şemasından okunur).
- [ ] `robots.txt` zaten tüm yapay zekâ botlarına açık; dokunma.

## Üret ve yayınla
```
python3 -I tools/build_<app>.py && python3 -I tools/build_guides.py && python3 -I tools/build_llms.py
```
- [ ] Meta açıklamalar ≤ 160 karakter (Bing hata sayar; 2026-11-28'de 52 rehber sayfası uzundu, ana sayfa düzeltildi).
- [ ] Commit + push, 1–2 dk bekle, `python3 -I tools/indexnow.py <değişen adresler>`.

## Bing Webmaster Tools (ChatGPT araması ve Copilot Bing dizinini kullanır)
Hesap: Hakan'ın Microsoft hesabı, site Google Search Console'dan içe aktarıldı (2026-11-28). Tarayıcı: Hakan'ın Chrome'u
(Claude in Chrome); uygulamadaki tarayıcıda Microsoft girişi yok.
- [ ] **Sitemaps:** `https://hyapps.app/sitemap.xml` gönderildi (2026-11-28). Yeni sitemap gerekmez, kendiliğinden okunur.
- [ ] **URL Submission** (`bing.com/webmasters/submiturl?siteUrl=https://hyapps.app/`): yeni tanıtım sayfası + SSS +
      önemli rehberler (günde 100 adres kotası).
- [ ] **URL Inspection:** tanıtım sayfası "Indexed successfully" olana dek haftada bir bak; değilse Request indexing.
- [ ] **IndexNow** ekranı Bing'e doğrudan gelen gönderimleri gösterir; `indexnow.py` api.indexnow.org'a gönderir (Bing'e de
      ulaşır, ekranda geç/az görünebilir).

### Durum 2026-11-28
Bing dizininde yalnız ana sayfa vardı; `/birbdoku/` (25 Kas'tan beri) ve `/brickhaven/` (1 Kas'tan beri) "Discovered but
not crawled". Sitemap gönderildi, 16 adres URL Submission ile, 311 adres doğrudan Bing IndexNow ile gönderildi. Birkaç gün
sonra URL Inspection'da tekrar bak. Yeni alan adında taramayı en çok dış bağlantılar (backlink) hızlandırır.

### Piecefully 2026-11-30
İncelemeye gönderildi; site "yakında" ile eklendi (tanıtım EN/TR, SSS, kırık cam rehberi, en iyi yapboz uygulamaları,
başlangıç rehberi, llms.txt, basın, ana sayfa). 13 adres URL Submission, 18 adres IndexNow. Aynı gün kalan kotayla 87 adres daha (tüm uygulama ana sayfaları ve
rehberler, EN+TR) gönderildi: URL Submission'da toplam 115 adres. Gönderilmeyen ~210 adres düşük öncelikli (Besmele 99×2 isim
sayfası, kısa dua/hadis/ayet alt sayfaları, gizlilik/destek, Crownly yönlendirmeleri); IndexNow ile zaten bildirildiler. Onay gelince:
`build_piecefully.py` `LIVE = True` → build_piecefully + build_press + build_guides + build_llms; llms.txt ve ana sayfalardaki
(`index.html`, `tr/index.html`) "Coming soon/Yakında" elle kaldırılır; push + indexnow.

### URL Submission 2026-12-01
100 adres daha: `/birbdoku/tr/sss/`, Pyramid Craft TR rehberleri (3), Esmaül Hüsna 1–48 TR (`/besmele/esma/`) + EN
(`/besmele/en/names/`). Toplam ~212 gönderildi.
**2026-12-03:** 100 adres daha: Esmaül Hüsna 49–99 TR + 49–97 EN; Bing'de toplam 312. **Kalan:** ~~98–99~~ (2026-12-05'te gönderildi) + gizlilik/destek sayfaları (10, düşük öncelikli, gerekmez). Geçmiş liste Bing'de "Submitted Urls list"te.

### Birbdoku 2026-11-30
Sayfa 1.2.1'e göre (12 dil). Gizlilik: Game Center takma adının profil adına bir kez kopyalanması (1.2.1) eklendi.
**Yapıldı 2026-11-30 (1.3 onayından önce, Hakan):** `build_birbdoku.py` `softwareVersion` 1.3 + `availableLanguage` 23 dil, SSS'deki
dil cevabı (EN+TR, `build_guides.py` BIRB faq), `llms.txt` "12 languages" → 23; build_birbdoku + build_guides + build_llms, push, indexnow.
Meta açıklamalar artık bütün builder'larda `meta_desc()` ile 160'a kısalır (tam metin görünür girişte ve şemada kalır).

### Quick Wits 2026-12-05
1.1 yayında (Parti Paketi dahil). `build_quickwits.py` `LIVE = True` (+ `VERSION`, `RELEASED`, zengin şema: iPad, 1–12 oyuncu,
9+, EN/TR, installUrl/sameAs); davet sayfası `/quickwits/join/` mağaza düğmesi; yeni rehberler (QW_NEW): SSS `/quickwits/faq/` +
`/quickwits/tr/sss/`, karşılaştırma `/quickwits/best-party-games-iphone/` + `/quickwits/tr/en-iyi-parti-oyunlari/`; llms.txt satırı
genişletildi; ana sayfalarda "Coming soon/Yakında" yerine "No ads/Reklamsız"; basın sayfası mağaza bağlantısı. IndexNow gönderildi.
Bing URL Submission 2026-12-05: 15 adres (tanıtım EN/TR, SSS EN/TR, karşılaştırma EN/TR, 3+3 rehber, llms.txt ve Besmele'nin
kalan iki isim sayfası 98–99). Bing'de toplam ~327; gönderilmeyen yalnız gizlilik/destek sayfaları (gerekmez).

### Million Lemons + Antvale yayında 2026-12-25
İkisi de 1.0 (mağaza yayın tarihi 2026-12-24). İki builder `LIVE = True` (şemaya `datePublished`, `softwareVersion`), SSS'de
"ne zaman çıkıyor" yerine "nereden indirilir", llms.txt ve ana sayfalardaki "Coming soon/Yakında" kaldırıldı.
Bing URL Submission 2026-12-26: 24 adres (iki oyunun gizlilik hariç tüm sayfaları, ana sayfalar, basın EN/TR).

## Site dışı (Hakan)
- [ ] AlternativeTo, Product Hunt, ilgili Reddit toplulukları (önce yorumlarla karma biriktir; haftalık self-promotion
      başlıkları), basın kitiyle küçük bloglar.

### Glowfly 1.5 2026-12-07
Tanıtım (EN/TR): 30 bölüm kartı (11–30 FLUX sahneleri `img/ch11…30.jpg`), "30 chapters, nights without end", yıldız tozu
özelliği, 5 beceri yuvası, 9 dil, chillhop; SSS'ye "oyun bitiyor mu / yıldız tozu / diller"; şemaya `softwareVersion` (VERSION),
`availableLanguage`, `datePublished`. Yeni ikon (`img/icon.png`) + OG görselleri; rehberler, basın, llms.txt "1,000 nights"tan
arındı. Sayfalar 1.5'i anlatıyor (1.5 yayına girmeden yayınlandı, Hakan istedi).

### Pyramid Craft: "How They Built the Pyramids" arayanlar 2026-12-22
Yeni karşılaştırma sayfası (`PC_NEW` key="similar"): `/pyramidcraft/games-like-how-they-built-the-pyramids/` +
`/pyramidcraft/tr/how-they-built-the-pyramids-benzeri-oyunlar/` (tablo, dürüst "hangisini seç", bağlantımız yok notu). SSS'ye soru,
llms.txt satırı, tanıtım sayfası bağlantısı. Bilgiler Steam sayfasından (uygulama 5458210, yalnız Windows, Aralık 2026).
**Oyunun mobil/Mac sürümü çıkarsa sayfayı, SSS'yi ve llms.txt'yi güncelle.** Mağaza metni/kelimelerinde bu ad kullanılmaz.
`build_guides.py` bölümleri artık `{"table": satırlar}` ve `{"html": …}` da alır.
Bing 2026-12-22: 7 adres URL Submission + 9 IndexNow. **Durum:** `/pyramidcraft/` 19 Kas'tan beri "Discovered but not crawled",
`site:hyapps.app/pyramidcraft` 0 sonuç, Backlinks boş; AI Performance (Copilot alıntıları) 28 Kas – 19 Ara toplam 1. Yani eksik olan içerik
değil, dış bağlantı: Bing'de asıl engel bu görünüyor. AI Performance ekranı ilerlemeyi ölçmek için.

### Million Lemons 2026-12-22, 2026-12-23
"Yakında" ile eklendi. 2026-12-23: gerçek ikon ve oyundan 9 görsel (`Store/raw` karelerinden), 23 dil, 52 yükseltme (altın limon oyundan ve siteden kaldırıldı, 2026-12-23); beş rehber EN/TR
(`tools/millionlemons_guides.py`): SSS, "Too Many Lemons benzeri oyunlar" karşılaştırması, en iyi incremental oyunlar, başlangıç rehberi, 52 yükseltmenin
listesi (`tools/export_millionlemons.py` oyunun verisinden üretir; denge değişen sürümde yeniden çalıştır). llms.txt, basın, OG, sitemap, IndexNow tamam.
Too Many Lemons bilgileri patch.gg sayfasından (Aralık 2026); **o oyunun iPhone/iPad sürümü çıkarsa** `similar` + SSS + llms.txt güncellenir. Bu ad yalnız sitede, mağaza alanlarında asla.
Bing URL Submission 2026-12-23: 13 adres. Onay gelince `build_millionlemons.py` `LIVE = True` → build_millionlemons + build_press + build_guides + build_llms;
`llms.txt` ve ana sayfalardaki "Coming soon/Yakında" elle kaldırılır; push + indexnow.

### Pet Shop Boss 2026-12-22
Oyunun kendi verisinden iki rehber (EN/TR): 70 ürünün listesi (seviye, reyon, piyasa fiyatı) ve fiyat/eleman/seviye sayıları
(`tools/petshopboss_guides.py`, veri `tools/petshopboss_products.json`; oyun dengesi değişen sürümde yenile). Rehberlere görsel eklendi,
sürüm 1.0.1, SSS'de kasiyer/danışma bilgisi düzeltildi. **iPad:** `build_petshopboss.py` `IPAD = False`; iPad'li sürüm yayınlanınca
`True` + `VERSION`, sonra build_petshopboss + build_guides + build_press + build_llms, `llms.txt` elle (iPhone → iPhone and iPad), push, indexnow.

### Antvale 2026-12-23
"Yakında" ile eklendi (tanıtım EN/TR = destek sayfası, gizlilik, ana sayfa, basın, llms, OG). Görseller oyunun Snap aracından
(`AntMill/Tools/Snap`: home, siegefar, lion). **Kalan:** mağaza ekran görüntüleri, SSS/karşılaştırma rehberleri, Bing URL Submission.
Onay gelince `build_antvale.py` `LIVE = True` + ana sayfalar ve llms.txt'de "Coming soon/Yakında" kaldırılır. iCloud ya da Game Center
eklenirse gizlilik politikası güncellenir.

### Antvale 2026-12-23
Rehberler `tools/antvale_guides.py`: SSS, "en iyi karınca oyunları" karşılaştırması, başlangıç rehberi (EN + TR, 6 sayfa); gizlilik politikasına Game Center ve
hatırlatmalar; llms.txt satırı ve rehberleri. IndexNow gönderildi; Bing URL Submission 2026-12-26'da yapıldı. Onay gelince: `build_antvale.py`
`LIVE = True` → antvale + press + guides + llms; llms.txt ve ana sayfalardaki "Coming soon/Yakında" elle kaldırılır. Denge değişirse süre (2,5 saat), yenilgi kuralı
ve başarım sayısı (14) SSS, rehber, tanıtım ve llms.txt'te güncellenir.

### Quick Wits 2026-12-24 (1.2 onayından önce, Hakan istedi)
- Kart modu (Alnımda Ne Var?) tanıtımda, SSS'de, karşılaştırmada, llms.txt'de, basında ve ana sayfalarda; "1.2 ile geliyor" notuyla.
- 9 yeni rehber × EN/TR (`tools/quickwits_guides.py`): Ben Kimim (tarayıcıda çalışan kelime kartları + 360 kelime), evet/hayır soruları (kart verisinden
  ölçülmüş), Heads Up/Nebuu benzerleri, görüntülü konuşma, kişi sayısı, malzemesiz, yılbaşı, tanışma, 87 oyunun listesi. Konular Google arama önerilerinden seçildi.
- 23 dilde tanıtım sayfası `/quickwits/<dil>/` (`tools/quickwits_langs.py`, metinler mağaza metinlerinden).
- Veri `tools/quickwits_data.json` ← `python3 -I tools/export_quickwits.py` (oyun, kart ya da mağaza metni değişince yeniden çalıştır).
- **1.2 haline 2026-12-24'te onaydan önce çevrildi** (Hakan istedi; onayda yapılacak iş yok, ret gelirse `v12_live` false + llms.txt notu). Kullanılan betik: `python3 -I tools/quickwits_release.py --force` (sürümü App Store'dan denetler, "geliyor" notlarını kaldırır, yeniden üretir) → push → yazdırdığı indexnow komutu.
- Bing URL Submission 2026-12-24: 53 adres (hepsi). Kutu form doldurmayı kabul etmiyor, klavyeyle yazmak gerekiyor.
- Yılbaşı rehberi her yıl kasımda gözden geçirilsin.

### Quick Wits: "Stuck On Me" araması 2026-12-25
Stuck On Me, Flintfeather'ın Steam'deki (yalnız Windows, 10 Aralık 2026) alın kartı oyunu. `/quickwits/games-like-stuck-on-me/` +
`/quickwits/tr/stuck-on-me-benzeri-oyunlar/` (karşılaştırma, `quickwits_guides.py` "stuckonme"), SSS'ye birer soru, llms.txt. Bilgiler
Steam sayfasından; telefona/Mac'e çıkarsa "yalnız Windows" cümlelerini güncelle. Bing URL Submission 2026-12-25: bu iki adres gönderildi.

### Untangle the Cables rehberleri 2026-12-27
`tools/untanglethecables_guides.py`: SSS, "games like Untangle the Internet", tür seçme rehberi, başlangıç rehberi (EN + TR, 8 sayfa); llms.txt, basın sayfası.
- Referans oyunun adı yalnız karşılaştırma sayfası, SSS ve llms.txt'de; tanıtım sayfası App Store destek adresi olduğu için orada ne adı ne bağlantısı var.
- Loudbox telefon sürümü duyurursa ya da App Store'daki aynı adlı uygulama (başka satıcı, 2026-12-23 çıkışlı) değişirse karşılaştırmayı güncelle.
- Oyun yayına girince `LIVE = True` rehberlerdeki "henüz çıkmadı"yı da çevirir; `build_press.py` ve `llms.txt`'deki "Coming soon/Yakında" elle.
- Bing URL Submission 2026-12-27: 10 adres (tanıtım EN/TR + 8 rehber).

### Outspin 2026-12-27
"Yakında" ile eklendi (tanıtım EN/TR = destek sayfası, gizlilik, ana sayfa, basın, llms, OG, `version.json`). Görseller oyundan (`Topac/Tools/shot.py`, arenalar `-nohud`).
Oyunun klasörü, bundle id'si ve oda sunucusu `topac`, site adresi `/outspin/`. **Kalan:** SSS/karşılaştırma/başlangıç rehberleri, Bing URL Submission; çeviriler bitince
SSS'deki dil cevabı, şemadaki `availableLanguage`, basın ve llms.txt satırı. Onay gelince `build_outspin.py` `LIVE = True` + `LIVE_SINCE` → outspin + press + guides + llms;
ana sayfalar ve llms.txt'de "Coming soon/Yakında" elle kaldırılır; push + indexnow. "Let it fly/rip" gibi sloganlar kullanılmaz (Beyblade'e yakın).
