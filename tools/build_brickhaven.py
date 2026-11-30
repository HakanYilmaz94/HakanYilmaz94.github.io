#!/usr/bin/env python3
"""Builds the Brickhaven landing pages (EN + TR) and its privacy policy (EN + TR on one page).

Usage: python3 -I tools/build_brickhaven.py   (run from the site repo root)
Writes brickhaven/index.html, brickhaven/tr/index.html and brickhaven/privacy.html; style in brickhaven/brickhaven.css.
Until the app is on the App Store, LIVE is False: the store button is a "coming soon" badge.
Pictures: brickhaven/img/icon.png (the app icon, 512) and <lang>-<building>.jpg (the game's postcards, 720 wide).
"""
import html
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP_ID = "6826958666"
LIVE = True
BUILDINGS = ["firin", "ahir", "ev", "kafe", "dondurmaci", "kitapci", "saat", "itfaiye", "istasyon"]
ANALYTICS = ("<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' "
             "data-cf-beacon='{\"token\": \"89e9ceae59114244a972f60af4a20851\"}'></script><!-- End Cloudflare Web Analytics -->")


def meta_desc(text, limit=160):
    """Meta description for search engines (Bing flags > 160 chars): whole sentences that fit, else cut at a word."""
    if len(text) <= limit:
        return text
    out = ""
    for sent in text.replace("! ", "!|").replace(". ", ".|").replace("? ", "?|").split("|"):
        if len(out) + len(sent) + (1 if out else 0) > limit:
            break
        out = f"{out} {sent}".strip()
    return out if len(out) >= 90 else text[:limit - 1].rsplit(" ", 1)[0].rstrip(",;:") + "…"

T = {
    "en": dict(
        lang="en", path="/brickhaven/", img="img/", other_href="tr/", other_label="Türkçe", privacy_href="privacy.html",
        name="Brickhaven",
        store=f"https://apps.apple.com/app/apple-store/id{APP_ID}?pt=129592179&ct=web&mt=8",
        title="Brickhaven: Cozy Brick Builder · Build a seaside town one brick at a time (iPhone & iPad)",
        desc="Brickhaven is a cozy first-person building game for iPhone and iPad. Find the right brick, carry it, lay it, "
             "and rebuild Grandma Rose's seaside town one building at a time. Offline, no timers.",
        eyebrow="A cozy building game for iPhone & iPad",
        h1="Rebuild a seaside town, <em>one brick at a time.</em>",
        lead="Grandma Rose left you Brickhaven, a little town by the sea that has fallen to ruin. Pick the right brick from "
             "the pile, carry it to the wall and lay it in place, until the bakery smells of bread again.",
        soon="Coming soon to the App Store", cta="Download on the App Store",
        note="iPhone & iPad · Offline · No timers",
        nav_town="The town", nav_support="Support",
        town_kicker="Nine buildings, nine stories", town_h="Every building has its owner waiting.",
        captions={"firin": "Bakery", "ahir": "Red Barn", "ev": "Flower Shop", "kafe": "Seaside Café",
                  "dondurmaci": "Ice Cream Parlor", "kitapci": "Bookshop", "saat": "Clock Tower", "itfaiye": "Fire Station", "istasyon": "Train Station"},
        features=[
            ("🧱", "Every brick by hand", "Find the right shape and color in the pile, carry up to twenty at a time, and lay every one yourself."),
            ("🏡", "A story to finish", "Each building brings its owner back: Martha's bakery, Joe's barn, Daisy's flowers, all the way to the station."),
            ("📐", "Your own design", "At the Architect's Table you draw your own house, café or shop, then build it on your lot."),
            ("🌷", "Decorate the town", "Benches, lamps, flower beds, trees, cats and chickens: make the streets your own."),
            ("🛠️", "Skills that grow", "Stronger arms, faster hands, a quicker lift, a higher jump and a magnet that pulls bricks to you."),
            ("☕", "Calm by design", "Play offline at your own pace. No timers, no energy. The first two buildings are free; the rest of the town is a one-time purchase that also removes the ads."),
        ],
        support_h="Support",
        contact="A bug, an idea or a question? Write to us at {mail}. We read every message.",
        faq=[
            ("Is Brickhaven free?",
             "The first two buildings, the Bakery and the Red Barn, are free. The Whole Town is a one-time purchase that opens every other building, the Architect's Table and Decorate. There is no subscription; the free buildings may show a short ad between sections, and the Whole Town removes all ads."),
            ("Does it need an internet connection?",
             "No. Brickhaven plays fully offline. Purchases, iCloud sync and Game Center use the internet when it is there."),
            ("Will my town move to my new phone or iPad?",
             "Yes. Your saves are kept in your own iCloud, so signing in with the same Apple Account brings them along."),
            ("I bought it on another device. How do I get it back?",
             "Open the purchase screen and tap Restore. Purchases are also shared with your Family Sharing group."),
            ("Is there a mode for color blindness?",
             "Yes: Settings → Color-blind mode prints a small symbol on every brick color, so shapes, not colors alone, tell them apart."),
        ],
        made="Made with care by an independent developer.", footer_privacy="Privacy policy",
    ),
    "tr": dict(
        lang="tr", path="/brickhaven/tr/", img="../img/", other_href="../", other_label="English", privacy_href="../privacy.html#tr",
        name="Brickhaven",
        store=f"https://apps.apple.com/tr/app/apple-store/id{APP_ID}?pt=129592179&ct=web&mt=8",
        title="Brickhaven: Tuğla Yapı Ustası · Sahil kasabasını tuğla tuğla yeniden kur (iPhone & iPad)",
        desc="Brickhaven, iPhone ve iPad için rahat, birinci şahıs bir inşa oyunu. Doğru tuğlayı bul, taşı, yerine koy ve "
             "Büyükanne Rose'un sahil kasabasını bina bina yeniden kur. İnternetsiz, zamanlayıcısız.",
        eyebrow="iPhone ve iPad için rahat bir inşa oyunu",
        h1="Bir sahil kasabasını <em>tuğla tuğla</em> yeniden kur.",
        lead="Büyükannen Rose sana Brickhaven'ı bıraktı: deniz kenarında, yıkılıp gitmiş küçük bir kasaba. Yığından doğru tuğlayı "
             "seç, duvara taşı, yerine koy; fırından yine ekmek kokusu gelene kadar.",
        soon="Yakında App Store'da", cta="App Store'dan indir",
        note="iPhone ve iPad · İnternetsiz · Zamanlayıcısız",
        nav_town="Kasaba", nav_support="Destek",
        town_kicker="Dokuz bina, dokuz hikâye", town_h="Her binanın sahibi geri dönmeyi bekliyor.",
        captions={"firin": "Fırın", "ahir": "Kırmızı Ahır", "ev": "Çiçekçi", "kafe": "Sahil Kafesi",
                  "dondurmaci": "Dondurmacı", "kitapci": "Kitapçı", "saat": "Saat Kulesi", "itfaiye": "İtfaiye", "istasyon": "Tren İstasyonu"},
        features=[
            ("🧱", "Tuğla tuğla", "Yığında doğru şekli ve rengi bul, bir seferde yirmiye kadar taşı, her birini kendin yerine koy."),
            ("🏡", "Bitirilecek bir hikâye", "Her bina sahibini geri getirir: Martha'nın fırını, Joe'nun ahırı, Daisy'nin çiçekleri, istasyona kadar."),
            ("📐", "Kendi tasarımın", "Mimar Masası'nda kendi evini, kafeni ya da dükkânını çiz, sonra arsana kur."),
            ("🌷", "Kasabayı süsle", "Bank, fener, çiçek tarhı, ağaç, kedi ve tavuk: sokakları kendine göre donat."),
            ("🛠️", "Gelişen ustalık", "Daha güçlü kollar, daha hızlı eller, daha hızlı asansör, daha yüksek zıplama ve tuğlaları çeken mıknatıs."),
            ("☕", "Sakin oyun", "İnternetsiz, kendi hızında oyna. Zamanlayıcı yok, enerji yok. İlk iki bina ücretsiz; kasabanın geri kalanı reklamları da kaldıran tek seferlik satın alma."),
        ],
        support_h="Destek",
        contact="Bir hata, bir fikir ya da bir soru mu var? {mail} adresine yaz. Her mesajı okuyoruz.",
        faq=[
            ("Brickhaven ücretsiz mi?",
             "İlk iki bina, Fırın ve Kırmızı Ahır ücretsiz. Tüm Kasaba tek seferlik bir satın almadır; diğer bütün binaları, Mimar Masası'nı ve Süsle'yi açar. Abonelik yok; ücretsiz binalarda bölüm aralarında kısa bir reklam çıkabilir, Tüm Kasaba bütün reklamları kaldırır."),
            ("İnternet gerekiyor mu?",
             "Hayır. Brickhaven tamamen internetsiz oynanır. Satın alma, iCloud eşitlemesi ve Game Center internet olduğunda onu kullanır."),
            ("Kasabam yeni telefonuma ya da iPad'ime geçer mi?",
             "Evet. Kayıtların kendi iCloud'unda tutulur; aynı Apple Hesabı ile girince seninle gelir."),
            ("Başka bir cihazda satın aldım, nasıl geri alırım?",
             "Satın alma ekranını aç ve Geri yükle'ye dokun. Satın almalar Aile Paylaşımı grubunla da paylaşılır."),
            ("Renk körleri için bir mod var mı?",
             "Evet: Ayarlar → Renk körü modu her tuğla rengine küçük bir simge basar; renkler yalnız renkle değil, şekille de ayrılır."),
        ],
        made="Bağımsız bir geliştirici tarafından özenle yapıldı.", footer_privacy="Gizlilik politikası",
    ),
}


GUIDES = {
    "en": ("Guides", [("A cozy offline building game", "/brickhaven/cozy-offline-building-game/"),
                      ("Beginner's guide: 8 tips", "/brickhaven/beginners-guide/"),
                      ("All 9 buildings", "/brickhaven/buildings/"),
                      ("Skill tree: what to unlock first", "/brickhaven/skill-tree/"),
                      ("Design your own house", "/brickhaven/design-your-own-house/"),
                      ("Best cozy building games for iPhone", "/brickhaven/best-cozy-building-games-iphone/"),
                      ("A brick-laying simulator for iPhone", "/brickhaven/brick-laying-simulator/"),
                      ("Brick by Brick on iPhone? Try this", "/brickhaven/brick-by-brick-alternative-iphone/"),
                      ("A Townscaper alternative with a story", "/brickhaven/townscaper-alternative/"),
                      ("Brickhaven FAQ", "/brickhaven/faq/"),
                      ("Games to play on a plane", "/brickhaven/games-to-play-on-a-plane/"),
                      ("A cozy winter game: snow season", "/brickhaven/cozy-winter-game/"),
                      ("Restoration games: rebuild a town", "/brickhaven/restoration-games-iphone/")]),
    "tr": ("Rehberler", [("İnternetsiz, rahatlatıcı bir inşa oyunu", "/brickhaven/tr/internetsiz-rahatlatici-insa-oyunu/"),
                         ("Başlangıç rehberi: 8 ipucu", "/brickhaven/tr/baslangic-rehberi/"),
                         ("9 bina ve sahipleri", "/brickhaven/tr/binalar/"),
                         ("Ustalık ağacı: önce hangi beceri?", "/brickhaven/tr/ustalik-agaci/"),
                         ("Ev tasarlama: kendi evini çiz", "/brickhaven/tr/ev-tasarlama-oyunu/"),
                         ("En iyi rahat inşa oyunları", "/brickhaven/tr/en-iyi-rahat-insa-oyunlari/"),
                         ("iPhone'da tuğla örme oyunu", "/brickhaven/tr/tugla-orme-oyunu/"),
                         ("Brick by Brick iPhone alternatifi", "/brickhaven/tr/brick-by-brick-iphone-alternatifi/"),
                         ("Townscaper alternatifi", "/brickhaven/tr/townscaper-alternatifi/"),
                         ("Brickhaven SSS", "/brickhaven/tr/sss/"),
                         ("Uçakta oynanacak oyunlar", "/brickhaven/tr/ucakta-oynanacak-oyunlar/"),
                         ("Rahat bir kış oyunu: kar mevsimi", "/brickhaven/tr/kis-oyunu/"),
                         ("Kasaba yenileme oyunu", "/brickhaven/tr/kasaba-yenileme-oyunu/")]),
}


def guides(t):
    h, links = GUIDES[t["lang"]]
    items = "".join(f'<a href="{href}">{html.escape(label)} →</a>' for label, href in links)
    return f'''  <section class="support">
    <h2>{html.escape(h)}</h2>
    <div class="guides-links">{items}</div>
  </section>'''


def store_button(t):
    if LIVE:
        return f'<a class="store" href="{html.escape(t["store"])}">{html.escape(t["cta"])}</a>'
    return f'<span class="store off">{html.escape(t["soon"])}</span>'


def page(t):
    i = t["img"]
    lang = t["lang"]
    mail = f'<a href="mailto:hyapps@outlook.com?subject=Brickhaven">hyapps@outlook.com</a>'
    cards = "".join(f'<figure><img src="{i}{lang}-{b}.jpg" alt="{html.escape(t["captions"][b])}" width="720" height="480" loading="lazy">'
                    f'<figcaption>{html.escape(t["captions"][b])}</figcaption></figure>' for b in BUILDINGS)
    feats = "".join(f'<div class="feat"><span class="em" aria-hidden="true">{e}</span><h3>{html.escape(h)}</h3><p>{html.escape(p)}</p></div>'
                    for e, h, p in t["features"])
    faq = "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in t["faq"])
    faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}, ensure_ascii=False)
    canonical = f"https://hyapps.app{t['path']}"
    app = {"@context": "https://schema.org", "@type": ["VideoGame", "MobileApplication"], "name": t["title"].split(" · ")[0],
           "alternateName": "Brickhaven", "description": t["desc"], "url": canonical, "inLanguage": lang,
           "operatingSystem": "iOS 18 or later", "applicationCategory": "GameApplication", "gamePlatform": ["iPhone", "iPad"],
           "genre": ["Simulation", "Casual", "Building"], "playMode": "SinglePlayer",
           "image": "https://hyapps.app/brickhaven/img/icon.png",
           "screenshot": [f"https://hyapps.app/brickhaven/img/{lang}-{b}.jpg" for b in BUILDINGS],
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
           "author": {"@type": "Organization", "name": "HY Apps", "url": "https://hyapps.app/"},
           "publisher": {"@type": "Organization", "name": "HY Apps", "url": "https://hyapps.app/"}}
    if LIVE:
        app["downloadUrl"] = app["installUrl"] = t["store"]
    app_ld = json.dumps(app, ensure_ascii=False)
    itunes = f'\n  <meta name="apple-itunes-app" content="app-id={APP_ID}">' if LIVE else ""
    en_on = ' class="on" aria-current="page"' if lang == "en" else ""
    tr_on = ' class="on" aria-current="page"' if lang == "tr" else ""
    en_href, tr_href = ("./", "tr/") if lang == "en" else ("../", "./")
    return f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{html.escape(t["title"])}</title>
  <meta name="description" content="{html.escape(meta_desc(t["desc"]))}">
  <meta name="theme-color" content="#2f9fa8">
  <link rel="canonical" href="{canonical}">
  <link rel="alternate" hreflang="en" href="https://hyapps.app/brickhaven/">
  <link rel="alternate" hreflang="tr" href="https://hyapps.app/brickhaven/tr/">
  <link rel="alternate" hreflang="x-default" href="https://hyapps.app/brickhaven/">{itunes}
  <meta property="og:type" content="website">
  <meta property="og:title" content="{html.escape(t["title"])}">
  <meta property="og:description" content="{html.escape(t["desc"])}">
  <meta property="og:image" content="https://hyapps.app/assets/og/brickhaven-{lang}.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:url" content="{canonical}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="/brickhaven/img/icon.png">
  <link rel="apple-touch-icon" href="/brickhaven/img/icon.png">
  <link rel="stylesheet" href="/brickhaven/brickhaven.css">
  <script type="application/ld+json">{app_ld}</script>
  <script type="application/ld+json">{faq_ld}</script>
  {ANALYTICS}
</head>
<body>
<header class="bar">
  <a class="brand" href="./"><img src="{i}icon.png" alt="" width="28" height="28">Brickhaven</a>
  <nav><a href="#town">{t["nav_town"]}</a><a href="#support">{t["nav_support"]}</a>
    <span class="lang"><a href="{en_href}" hreflang="en" lang="en"{en_on}>EN</a><a href="{tr_href}" hreflang="tr" lang="tr"{tr_on}>TR</a></span></nav>
</header>

<section class="hero">
  <img class="icon" src="{i}icon.png" alt="Brickhaven" width="112" height="112">
  <p class="eyebrow">{html.escape(t["eyebrow"])}</p>
  <h1>{t["h1"]}</h1>
  <p class="lead">{html.escape(t["lead"])}</p>
  {store_button(t)}
  <p class="note">{html.escape(t["note"])}</p>
  <img class="hero-shot" src="{i}{lang}-firin.jpg" alt="{html.escape(t["captions"]["firin"])}" width="720" height="480">
</section>

<main>
  <section class="features">{feats}</section>

  <section class="town" id="town">
    <p class="kicker">{html.escape(t["town_kicker"])}</p>
    <h2>{html.escape(t["town_h"])}</h2>
    <div class="cards">{cards}</div>
  </section>

  <section class="support" id="support">
    <h2>{html.escape(t["support_h"])}</h2>
    <p class="card">{t["contact"].format(mail=mail)}</p>
    {faq}
  </section>
{guides(t)}
</main>

<footer class="foot">
  <a href="/">HY Apps</a><a href="{t["privacy_href"]}">{t["footer_privacy"]}</a>
  <a href="{t["other_href"]}">{t["other_label"]}</a><a href="mailto:hyapps@outlook.com">hyapps@outlook.com</a>
  <p>{html.escape(t["made"])} © 2026 HY Apps</p>
</footer>
</body>
</html>
'''


PRIVACY = {
    "en": dict(
        h="Privacy Policy", date="Brickhaven: Cozy Brick Builder · Effective November 25, 2026",
        sections=[
            (None, "Brickhaven is a building game. It collects no personal data and does not track you across other apps or "
                   "websites. It sends anonymous play statistics and crash reports, and the free version shows short ads between "
                   "some sections and when you choose to watch one for extra magnet time."),
            ("No account", "You do not need an account to play. We do not ask for your name, e-mail address, contacts or location."),
            ("Stored on your device and in your iCloud", "Your saved towns, designs and settings are stored on your device. If "
             "iCloud is on, the game also keeps a copy of your saves in your own iCloud (iCloud key-value storage) so they "
             "reach your other devices. We cannot see or read this data; it is handled by Apple under "
             "<a href=\"https://www.apple.com/legal/privacy/\">Apple's privacy policy</a>. Deleting the app deletes the copy on the device."),
            ("Game Center", "Game Center is optional. If you are signed in, the game reports your achievements to Game Center, "
             "handled by Apple. You can manage what others see in the Settings app."),
            ("Photos", "When a building is finished you can share or save its film and photo. If you choose to save them, the "
             "game asks for permission to add them to your Photos. It never reads your photo library."),
            ("Purchases", "In-app purchases are made through the App Store. Payment is handled entirely by Apple; we never see "
             "your payment details or Apple Account."),
            ("Anonymous statistics and crash reports", "To learn which parts of the game are too hard or too long and to fix bugs, "
             "the App Store version sends anonymous events through Google Firebase Analytics and Firebase Crashlytics: for "
             "example which building or tutorial step was finished, how long it took, whether the purchase screen was opened and a purchase was made (without any payment details), "
             "and crash details with the device model and iOS version. They contain no name, e-mail address, location, "
             "advertising identifier or saved game, are not linked to your identity and are not used for ads or tracking. "
             "Google processes this data under the <a href=\"https://firebase.google.com/support/privacy\">Firebase privacy terms</a>. "
             "Apple may also send us anonymous crash reports if you share analytics with app developers in your device settings."),
            ("Ads", "In the free buildings of the free version (the Bakery and the Red Barn), a short ad can show between "
             "sections, now and then and never in the first minutes of play. Extra time with the Brick Magnet can also be earned "
             "by choosing to watch a short video ad. Ads are served by Google AdMob; players who bought Whole Town "
             "never see ads and the ad software is not started for them. When an ad is requested, Google receives information "
             "such as your device type, iOS version, IP address (used for an approximate location) and how you interact with "
             "the ad, in order to deliver the ad, measure it and prevent fraud. The game does not ask for permission to track "
             "you and does not use the advertising identifier (IDFA). In the EU, the UK and Switzerland the game asks for your "
             "consent through Google's consent form first, and you can change your choice later in Settings → Ad privacy. "
             "Google's practices are described at <a href=\"https://policies.google.com/technologies/partner-sites\">How Google "
             "uses information from sites or apps that use its services</a>."),
            ("This website", "hyapps.app uses Cloudflare Web Analytics, which counts visits without cookies and without "
             "identifying you."),
            ("Children", "Brickhaven is suitable for all ages. It collects no personal data from anyone, including children."),
            ("Changes and contact", "If this policy changes, the new version will be posted on this page with a new date. "
             "Questions: <a href=\"mailto:hyapps@outlook.com?subject=Brickhaven\">hyapps@outlook.com</a>."),
        ]),
    "tr": dict(
        h="Gizlilik Politikası", date="Brickhaven: Tuğla Yapı Ustası · Yürürlük: 25 Kasım 2026",
        sections=[
            (None, "Brickhaven bir inşa oyunudur. Kişisel veri toplamaz, seni başka uygulama ve sitelerde izlemez. Anonim "
                   "oyun istatistikleri ve çökme raporları gönderir; ücretsiz sürüm bazı bölümlerin arasında ve sen ek mıknatıs "
                   "süresi için izlemeyi seçtiğinde kısa reklamlar gösterir."),
            ("Hesap yok", "Oynamak için hesap gerekmez. Adını, e-posta adresini, kişilerini ya da konumunu istemeyiz."),
            ("Cihazında ve iCloud'unda saklananlar", "Kayıtlı kasabaların, tasarımların ve ayarların cihazında saklanır. iCloud "
             "açıksa oyun, diğer cihazlarına ulaşsın diye kayıtlarının bir kopyasını kendi iCloud'unda (iCloud anahtar-değer "
             "deposu) tutar. Bu verileri göremeyiz ve okuyamayız; Apple tarafından "
             "<a href=\"https://www.apple.com/tr/legal/privacy/\">Apple'ın gizlilik politikası</a> kapsamında işlenir. "
             "Uygulamayı silmek cihazdaki kopyayı siler."),
            ("Game Center", "Game Center isteğe bağlıdır. Giriş yaptıysan oyun başarımlarını Apple'ın işlettiği Game Center'a "
             "bildirir. Başkalarının ne göreceğini Ayarlar uygulamasından yönetebilirsin."),
            ("Fotoğraflar", "Bir bina bitince onun filmini ve fotoğrafını paylaşabilir ya da kaydedebilirsin. Kaydetmeyi "
             "seçersen oyun, Fotoğraflar'a ekleme izni ister. Fotoğraf arşivini hiçbir zaman okumaz."),
            ("Satın almalar", "Uygulama içi satın almalar App Store üzerinden yapılır. Ödemeyi tamamen Apple yürütür; ödeme "
             "bilgilerini ya da Apple Hesabını görmeyiz."),
            ("Anonim istatistikler ve çökme raporları", "Oyunun hangi kısmının fazla zor ya da uzun olduğunu anlamak ve hataları "
             "düzeltmek için App Store sürümü Google Firebase Analytics ve Firebase Crashlytics ile anonim olaylar gönderir: "
             "örneğin hangi binanın ya da eğitim adımının bittiği, ne kadar sürdüğü, satın alma ekranının açılıp açılmadığı ve satın alma yapılıp yapılmadığı (ödeme bilgisi olmadan); "
             "çökmelerde cihaz modeli ve iOS sürümüyle birlikte hata ayrıntıları. Bunlar ad, e-posta, konum, reklam kimliği "
             "ya da oyun kaydı içermez, kimliğine bağlanmaz, reklam ya da izleme için kullanılmaz. Google bu verileri "
             "<a href=\"https://firebase.google.com/support/privacy\">Firebase gizlilik koşulları</a> kapsamında işler. "
             "Cihaz ayarlarında uygulama geliştiricileriyle analiz paylaşmayı kabul ettiysen Apple da bize anonim çökme "
             "raporları gönderebilir."),
            ("Reklamlar", "Ücretsiz sürümün ücretsiz binalarında (Fırın ve Kırmızı Ahır) bölümlerin arasında ara sıra kısa bir "
             "reklam çıkabilir; oyunun ilk dakikalarında hiç çıkmaz. Tuğla Mıknatısı için ek süre de kısa bir video reklamı "
             "izlemeyi seçerek kazanılabilir. Reklamları Google AdMob sunar; Tüm Kasaba'yı satın "
             "alanlar hiç reklam görmez ve onlar için reklam yazılımı başlatılmaz. Reklam istendiğinde Google, reklamı göstermek, "
             "ölçmek ve sahtekârlığı önlemek için cihaz türü, iOS sürümü, IP adresi (yaklaşık konum için) ve reklamla nasıl "
             "etkileşime girdiğin gibi bilgileri alır. Oyun seni izlemek için izin istemez ve reklam kimliğini (IDFA) "
             "kullanmaz. AB, Birleşik Krallık ve İsviçre'de oyun önce Google'ın onay formuyla iznini ister; seçimini sonra "
             "Ayarlar → Reklam gizliliği'nden değiştirebilirsin. Google'ın uygulamaları: "
             "<a href=\"https://policies.google.com/technologies/partner-sites?hl=tr\">Google, hizmetlerini kullanan site veya "
             "uygulamalardaki bilgileri nasıl kullanır</a>."),
            ("Bu web sitesi", "hyapps.app, ziyaretleri çerezsiz ve seni tanımadan sayan Cloudflare Web Analytics kullanır."),
            ("Çocuklar", "Brickhaven her yaşa uygundur. Çocuklar dahil kimseden kişisel veri toplamaz."),
            ("Değişiklikler ve iletişim", "Bu politika değişirse yeni hâli yeni tarihle bu sayfada yayınlanır. Sorular için: "
             "<a href=\"mailto:hyapps@outlook.com?subject=Brickhaven\">hyapps@outlook.com</a>."),
        ]),
}


def privacy():
    body = []
    for lang in ("en", "tr"):
        p = PRIVACY[lang]
        anchor = ' id="tr"' if lang == "tr" else ""
        body.append(f'<section lang="{lang}"{anchor}><h1>{p["h"]}</h1><p class="muted">{html.escape(p["date"])}</p>')
        for h, text in p["sections"]:
            if h:
                body.append(f"<h2>{html.escape(h)}</h2>")
            body.append(f"<p>{text}</p>")
        body.append("</section>")
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Brickhaven Privacy Policy · Gizlilik Politikası</title>
  <meta name="description" content="Brickhaven privacy policy: no account, no tracking, no personal data; anonymous statistics, ads by Google AdMob in the free version only.">
  <link rel="canonical" href="https://hyapps.app/brickhaven/privacy.html">
  <link rel="icon" href="/brickhaven/img/icon.png">
  <link rel="stylesheet" href="/brickhaven/brickhaven.css">
  {ANALYTICS}
</head>
<body class="policy">
<main>
  <nav class="crumbs"><a href="/">HY Apps</a> · <a href="./">Brickhaven</a> · <a href="./#support">Support</a> · <a href="#tr">Türkçe</a></nav>
  {"".join(body)}
</main>
</body>
</html>
'''


def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(text)
    print("wrote", rel)


write("brickhaven/index.html", page(T["en"]))
write("brickhaven/tr/index.html", page(T["tr"]))
write("brickhaven/privacy.html", privacy())
