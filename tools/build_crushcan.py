#!/usr/bin/env python3
"""Crush Can: Junkyard King pages on hyapps.app: landing pages (EN + TR, also the App Store support page) + privacy policy.

Run: python3 -I tools/build_crushcan.py   (then build_press.py, build_guides.py and build_llms.py)
Until the app is on the App Store, LIVE is False: a "coming soon" badge instead of the store button, no Smart App Banner.
When Apple approves it: LIVE = True + LIVE_SINCE, rerun this and the others, update llms.txt and the studio home pages (remove "Coming soon/Yakında").
Pictures: simulator frames of the game without buttons (CanCrush, -bare YES -pose ...), 1200 px; img/hero.jpg is 1800 px.
No prices here. The privacy policy must match CanCrush/App/Services (Tally, Locker, Board, Till, Edition) and PrivacyInfo.xcprivacy.
"""
import html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANALYTICS = ("<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' "
             "data-cf-beacon='{\"token\": \"89e9ceae59114244a972f60af4a20851\"}'></script><!-- End Cloudflare Web Analytics -->")
NAME = "Crush Can"
MAIL = '<a href="mailto:hyapps@outlook.com?subject=Crush%20Can">hyapps@outlook.com</a>'
LIVE = False
LIVE_SINCE = ""
APP_ID = "6853351139"

PRIVACY = {
    "en": dict(h="Privacy Policy", date=f"{NAME} · Effective December 29, 2026", sections=[
        (None, "Crush Can is a first-person junkyard game for iPhone and iPad. It needs no account, shows no ads and does not track you. "
               "This page explains in plain words what the game stores, what leaves your device, and why."),
        ("No account", "You do not need an account to play. We never ask for your name, e-mail address, contacts or location."),
        ("Stored on your device", "Your yard, money, upgrades, time and settings are stored on your device. Deleting the app deletes them (see also iCloud below)."),
        ("iCloud", "Your save is also kept in your own iCloud account through Apple's iCloud key-value storage, so you can go on "
         "on another device. We cannot see them. You can turn this off for Crush Can in the iOS Settings app."),
        ("Game Center", "Game Center is optional. If you are signed in, the game sends the time of your fastest finished yard to "
         "Game Center, which Apple runs. Other players can see your Game Center nickname there. "
         "You can manage this in the iOS Settings app."),
        ("Anonymous usage statistics (Firebase)", "Copies installed from the App Store send anonymous events to Google Analytics for Firebase, "
         "for example an upgrade bought with game money, a cleared pile, a finished game or that the device gets hot. They carry a random "
         "app-instance identifier and basic device information (model, iOS version), and Google derives an approximate location such as "
         "your country or city from the IP address. We use them only to make the game better. They contain no name, e-mail or advertising "
         "identifier, are not linked to you and are not used for advertising. Google processes them under the "
         "<a href=\"https://firebase.google.com/support/privacy\">Firebase privacy terms</a>."),
        ("Crash reports (Firebase)", "If a copy installed from the App Store crashes, Firebase Crashlytics receives a report: where in the program "
         "it happened, the device model, the iOS version and a random installation identifier. We use it only to fix the fault."),
        ("Update check", "The game reads a small public file on hyapps.app to learn whether a newer version exists. It sends nothing about you or your "
         "game; as with any web request, the server sees your IP address."),
        ("No ads, no tracking", "The game contains no ads. It does not use the advertising identifier and does not follow you across other apps or websites."),
        ("Purchases", "Purchases are handled entirely by Apple through the App Store. We never see your payment details; the game only learns which of "
         "its own purchases are active. The steps of a purchase (which product, started, completed or cancelled) are also counted in the anonymous "
         "statistics above, without anything that identifies you."),
        ("This website", "hyapps.app uses Cloudflare Web Analytics, which counts visits without cookies and without identifying you."),
        ("Children", "The game has no chat and no way to share personal information with other players. Purchases follow Apple's Ask to Buy and "
         "Screen Time limits."),
        ("Your choices", "You can turn off iCloud and Game Center in the iOS Settings app, start over in the game, and delete the data on "
         "your device by deleting the app."),
        ("Changes and contact", "If a future version changes any of this, this page will say so, with a new date. Questions: " + MAIL + "."),
    ]),
    "tr": dict(h="Gizlilik Politikası", date=f"{NAME} · Yürürlük: 29 Aralık 2026", sections=[
        (None, "Crush Can, iPhone ve iPad için birinci şahıs bir çöplük oyunudur. Hesap gerektirmez, reklam göstermez ve seni izlemez. "
               "Bu sayfa oyunun neyi sakladığını, cihazından neyin çıktığını ve nedenini sade bir dille anlatır."),
        ("Hesap yok", "Oynamak için hesap gerekmez. Adını, e-posta adresini, kişilerini ya da konumunu hiçbir zaman istemeyiz."),
        ("Cihazında saklananlar", "Çöplüğün, paran, yükseltmelerin, süren ve ayarların cihazında saklanır. Uygulamayı silmek hepsini siler (aşağıdaki iCloud bölümüne de bak)."),
        ("iCloud", "Kaydın ayrıca Apple'ın iCloud anahtar-değer depolaması ile kendi iCloud hesabında tutulur; böylece başka bir "
         "cihazda devam edebilirsin. Bunları biz göremeyiz. iOS Ayarlar uygulamasında Crush Can için kapatabilirsin."),
        ("Game Center", "Game Center isteğe bağlıdır. Giriş yaptıysan oyun en hızlı bitirişinin süresini "
         "Apple'ın işlettiği Game Center'a gönderir. Diğer oyuncular orada Game Center takma adını görebilir. Bunu iOS Ayarlar "
         "uygulamasından yönetebilirsin."),
        ("Anonim kullanım istatistikleri (Firebase)", "App Store'dan kurulan kopyalar Google Analytics for Firebase'e anonim olaylar gönderir; örneğin "
         "oyun parasıyla alınan bir yükseltme, temizlenen bir yığın, biten bir oyun ya da cihazın ısınması. Bunlar rastgele bir uygulama örneği kimliği ve temel "
         "cihaz bilgisi (model, iOS sürümü) taşır; Google, IP adresinden ülke ya da şehir gibi yaklaşık bir konum çıkarır. Yalnız oyunu iyileştirmek "
         "için kullanırız. Ad, e-posta ya da reklam kimliği içermez, sana bağlanmaz, reklam için kullanılmaz. Google bunları "
         "<a href=\"https://firebase.google.com/support/privacy\">Firebase gizlilik koşulları</a> kapsamında işler."),
        ("Çökme raporları (Firebase)", "App Store'dan kurulan bir kopya çökerse Firebase Crashlytics bir rapor alır: çökmenin programın neresinde "
         "olduğu, cihaz modeli, iOS sürümü ve rastgele bir kurulum kimliği. Yalnız hatayı düzeltmek için kullanırız."),
        ("Güncelleme denetimi", "Oyun, yeni sürüm olup olmadığını öğrenmek için hyapps.app'teki küçük, herkese açık bir dosyayı okur. Seninle ya da "
         "oyununla ilgili bir şey göndermez; her web isteğinde olduğu gibi sunucu IP adresini görür."),
        ("Reklam yok, izleme yok", "Oyunda reklam yoktur. Reklam kimliğini kullanmaz ve seni başka uygulama ya da sitelerde takip etmez."),
        ("Satın almalar", "Satın almaları tamamen Apple, App Store üzerinden yürütür. Ödeme bilgilerini hiçbir zaman görmeyiz; oyun yalnız kendi "
         "ürünlerinden hangilerinin açık olduğunu öğrenir. Satın almanın adımları (hangi ürün, başladı, bitti ya da vazgeçildi), seni tanıtan hiçbir "
         "bilgi olmadan yukarıdaki anonim istatistiklerde de sayılır."),
        ("Bu web sitesi", "hyapps.app, ziyaretleri çerezsiz ve seni tanımadan sayan Cloudflare Web Analytics kullanır."),
        ("Çocuklar", "Oyunda sohbet ya da diğer oyuncularla kişisel bilgi paylaşma yolu yoktur. Satın almalar Apple'ın Satın Alma İzni ve Ekran "
         "Süresi sınırlarına tabidir."),
        ("Seçimlerin", "iCloud'u ve Game Center'ı iOS Ayarlar uygulamasından kapatabilir, oyunda baştan başlayabilir, cihazındaki verileri "
         "uygulamayı silerek silebilirsin."),
        ("Değişiklikler ve iletişim", "İleriki bir sürüm bunlardan birini değiştirirse bu sayfa bunu yeni tarihle yazar. Sorular için: " + MAIL + "."),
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
  <title>Crush Can Privacy Policy · Gizlilik Politikası</title>
  <meta name="description" content="Crush Can privacy policy: no account, no ads, no tracking; anonymous Firebase statistics and crash reports, iCloud save, optional Game Center.">
  <link rel="canonical" href="https://hyapps.app/crushcan/privacy.html">
  <link rel="icon" href="/crushcan/img/icon.png">
  <link rel="stylesheet" href="/crushcan/crushcan.css">
  {ANALYTICS}
</head>
<body class="policy">
<main>
  <nav class="crumbs"><a href="/">HY Apps</a> · <a href="./">Crush Can</a> · <a href="./#support">Support</a> · <a href="#tr">Türkçe</a></nav>
  {"".join(body)}
</main>
</body>
</html>
'''


T = {
    "en": dict(
        lang="en", path="/crushcan/", img="img/", other_href="tr/", other_label="Türkçe", privacy_href="privacy.html",
        store=f"https://apps.apple.com/app/apple-store/id{APP_ID}?pt=129592179&ct=web&mt=8",
        title="Crush Can: Junkyard King, a Can Crushing Game for iPhone and iPad",
        desc="A million cans lie in the junkyard. Stomp them flat, sell them, buy presses, belts and a furnace until the yard is empty. Offline, no ads, with a real ending.",
        eyebrow="A first-person junkyard game", h1="A million cans. <em>One boot.</em>",
        lead="It starts with your foot and a bucket. It ends with bucket conveyors, a furnace, a crane and trucks, and not a single can left in the yard.",
        soon="Coming soon to the App Store", cta="Download on the App Store", note="iPhone and iPad · landscape · plays offline",
        nav_features="Features", nav_support="Support",
        pic_alt="The junkyard with a mountain of coloured cans behind the open work floor", pic_cap="The first day in the yard",
        features=[
            ("🥾", "Crush by hand", "Stomp, swing a sledgehammer, pull the lever, press the pedal. Every tool feels different."),
            ("💵", "Sell what you flatten", "Carry the flat cans over and see what the load was worth."),
            ("🧰", "44 upgrades", "Boots, vacuum, presses, scales, baler and furnace, one after another."),
            ("🏗️", "Machines that work together", "Belts feed the press, the furnace casts ingots, a forklift loads the trucks."),
            ("⛰️", "Four piles, one counter", "The number at the top goes from 1,000,000 to zero. Then the yard is yours."),
            ("📴", "Offline, no ads", "No account and no subscription. Your save moves through your own iCloud."),
        ],
        gallery_h="Pictures from the game",
        gallery=[("pile", "A bucket and the first pile"), ("belts", "The first machines at work"), ("furnace", "The furnace and its ingots"), ("yard", "Later in the yard")],
        day_kicker="How it plays", day_h="From one boot to a whole factory.",
        steps=[("Collect", "Scoop cans off the pile."), ("Crush", "Flatten them with your best tool."), ("Sell", "Get paid for the load."), ("Upgrade", "Buy the next tool and go faster.")],
        support_h="Support",
        contact="A bug, an idea or a question? Write to us at {mail}. Please include your device model and iOS version. We read every message.",
        faq=[
            ("Where can I get it?", LIVE and "Crush Can is on the App Store for iPhone and iPad (iOS 18 or later)." or "It is not out yet. Crush Can is coming to the App Store for iPhone and iPad (iOS 18 or later)."),
            ("Does it have ads?", "No."),
            ("Is there a trial?", "Yes. The first pile and 15 tools can be played without a time limit. A one-time purchase opens the rest. There is no subscription."),
            ("What is in Deluxe?", "Everything in the full game plus a yard dog, a golden sledgehammer, a neon vacuum, flame boots and three crane colours. They are only for looks. If you already own the full game, you can upgrade."),
            ("How do I restore my purchase?", "Open Settings in the game, choose Full Game and restore, then Restore purchases."),
            ("Does it work offline?", "Yes. Only iCloud, Game Center and purchases need a connection."),
            ("How long is it?", "About three hours until the last can is gone."),
            ("Will my progress move to a new device?", "Yes, through your own iCloud, when you sign in with the same Apple Account."),
            ("How do I start over?", "Open Settings in the game and choose Start over."),
            ("Which languages does it speak?", "English and Turkish."),
            ("What data does it collect?", "Only anonymous usage statistics and crash reports; no account and no tracking. Everything is in the <a href=\"privacy.html\">privacy policy</a>."),
        ],
        made="Made with care by an independent developer.", footer_privacy="Privacy policy",
    ),
    "tr": dict(
        lang="tr", path="/crushcan/tr/", img="../img/", other_href="../", other_label="English", privacy_href="../privacy.html#tr",
        store=f"https://apps.apple.com/tr/app/apple-store/id{APP_ID}?pt=129592179&ct=web&mt=8",
        title="Crush Can: Junkyard King, iPhone ve iPad için Teneke Ezme Oyunu",
        desc="Çöplükte bir milyon teneke var. Ayağınla ez, sat; pres, bant ve ocak al, çöplüğü boşalt. İnternetsiz, reklamsız, sonu olan bir oyun.",
        eyebrow="Birinci şahıs çöplük oyunu", h1="Bir milyon teneke. <em>Tek bir bot.</em>",
        lead="Ayağın ve bir kovayla başlarsın. Kepçeli bantlar, eritme ocağı, vinç ve kamyonlarla bitirirsin; çöplükte tek teneke kalmaz.",
        soon="Yakında App Store'da", cta="App Store'dan indir", note="iPhone ve iPad · yatay · internetsiz oynanır",
        nav_features="Özellikler", nav_support="Destek",
        pic_alt="Açık çalışma alanının arkasında renkli tenekelerden bir dağ olan çöplük", pic_cap="Çöplükte ilk gün",
        features=[
            ("🥾", "Elinle ez", "Ayağınla bas, balyoz salla, kolu çek, pedala bas. Her aletin hissi başka."),
            ("💵", "Ezdiğini sat", "Ezilen tenekeleri taşı, yükünün kaç para ettiğini gör."),
            ("🧰", "44 yükseltme", "Bot, vakum, presler, kantar, balya makinesi ve ocak sırayla gelir."),
            ("🏗️", "Birlikte çalışan makineler", "Bantlar presi besler, ocak külçe döker, forklift kamyonları yükler."),
            ("⛰️", "Dört yığın, tek sayaç", "Yukarıdaki sayı 1.000.000'dan sıfıra iner. Sonra çöplük senin."),
            ("📴", "İnternetsiz, reklamsız", "Hesap ve abonelik yok. Kaydın kendi iCloud'unla taşınır."),
        ],
        gallery_h="Oyundan görüntüler",
        gallery=[("pile", "Bir kova ve ilk yığın"), ("belts", "İlk makineler iş başında"), ("furnace", "Eritme ocağı ve külçeler"), ("yard", "Çöplüğün ileriki hali")],
        day_kicker="Nasıl oynanır", day_h="Tek bottan koca bir tesise.",
        steps=[("Topla", "Yığından teneke al."), ("Ez", "En iyi aletinle dümdüz et."), ("Sat", "Yükünün parasını al."), ("Yükselt", "Sıradaki aleti al, hızlan.")],
        support_h="Destek",
        contact="Bir hata, bir fikir ya da bir soru mu var? {mail} adresine yaz. Lütfen cihaz modelini ve iOS sürümünü de ekle. Her mesajı okuyoruz.",
        faq=[
            ("Nereden indirilir?", LIVE and "Crush Can, iPhone ve iPad için App Store'da (iOS 18 ve sonrası)." or "Henüz çıkmadı. Crush Can yakında iPhone ve iPad için App Store'da olacak (iOS 18 ve sonrası)."),
            ("Reklam var mı?", "Hayır."),
            ("Deneme bölümü var mı?", "Evet. İlk yığın ve 15 alet süre sınırı olmadan oynanır. Tek seferlik bir satın alma kalanını açar. Abonelik yoktur."),
            ("Deluxe'te ne var?", "Tam oyundaki her şey, ayrıca çöplük köpeği, altın balyoz, neon vakum, alevli bot ve üç vinç rengi. Yalnız görünüm içindir. Tam oyunu aldıysan yükseltebilirsin."),
            ("Satın alımımı nasıl geri yüklerim?", "Oyunda Ayarlar'ı aç, Tam Oyun ve geri yükleme'yi, sonra Satın alımları geri yükle'yi seç."),
            ("İnternetsiz oynanır mı?", "Evet. Yalnız iCloud, Game Center ve satın almalar bağlantı ister."),
            ("Oyun ne kadar sürer?", "Son teneke gidene kadar yaklaşık üç saat."),
            ("İlerlemem yeni cihaza geçer mi?", "Evet, aynı Apple Hesabı ile giriş yapınca kendi iCloud'un üzerinden geçer."),
            ("Baştan nasıl başlarım?", "Oyunda Ayarlar'ı aç ve Baştan başla'yı seç."),
            ("Hangi dilleri destekliyor?", "Türkçe ve İngilizce."),
            ("Hangi verileri topluyor?", "Yalnız anonim kullanım istatistikleri ve çökme raporları; hesap ve izleme yok. Hepsi <a href=\"../privacy.html#tr\">gizlilik politikasında</a>."),
        ],
        made="Bağımsız bir geliştirici tarafından özenle yapıldı.", footer_privacy="Gizlilik politikası",
    ),
}


def store_button(t):
    if LIVE:
        return f'<a class="store" href="{html.escape(t["store"])}">{html.escape(t["cta"])}</a>'
    return f'<span class="store off">{html.escape(t["soon"])}</span>'


def meta_desc(s, n=160):
    return s if len(s) <= n else s[:n - 1].rsplit(" ", 1)[0].rstrip(".,;:") + "…"


def page(t):
    i, lang, e = t["img"], t["lang"], html.escape
    feats = "".join(f'<div class="feat"><span class="em" aria-hidden="true">{em}</span><h3>{e(h)}</h3><p>{e(p)}</p></div>'
                    for em, h, p in t["features"])
    steps = "".join(f"<div><b>{n}. {e(h)}</b><span>{e(d)}</span></div>" for n, (h, d) in enumerate(t["steps"], 1))
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{a}</p></details>" for q, a in t["faq"])
    shots = "".join(f'<figure><img src="{i}{n}.jpg" alt="{e(c)}" width="1200" height="552" loading="lazy"><figcaption>{e(c)}</figcaption></figure>' for n, c in t["gallery"])
    plain = lambda a: html.unescape(__import__("re").sub(r"<[^>]+>", "", a))
    canonical = f"https://hyapps.app{t['path']}"
    desc = meta_desc(t["desc"])
    app_ld = {
        "@context": "https://schema.org", "@type": ["VideoGame", "MobileApplication"], "name": NAME,
        "operatingSystem": "iOS 18 or later",
        "applicationCategory": "GameApplication", "applicationSubCategory": "Simulation", "genre": ["Simulation", "Casual"], "softwareVersion": "1.0", "contentRating": "4+",
        "screenshot": [f"https://hyapps.app/crushcan/img/{n}.jpg" for n, _ in t["gallery"]],
        "description": t["desc"], "url": canonical, "inLanguage": lang, "availableLanguage": ["en", "tr"],
        "image": "https://hyapps.app/crushcan/img/icon.png",
        "gamePlatform": ["iPhone", "iPad"], "playMode": "SinglePlayer", "numberOfPlayers": {"@type": "QuantitativeValue", "value": 1},
        "keywords": ("can crushing game, junkyard game, recycling game, incremental game, first-person, conveyor belts, offline game, no ads"
                     if lang == "en" else "teneke ezme oyunu, çöplük oyunu, geri dönüşüm oyunu, birinci şahıs, yürüyen bant, internetsiz oyun, reklamsız oyun"),
        "featureList": [f"{f[1]}: {f[2]}" for f in t["features"]],
        "author": {"@type": "Organization", "name": "HY Apps", "url": "https://hyapps.app/"},
        "publisher": {"@type": "Organization", "name": "HY Apps", "url": "https://hyapps.app/", "email": "hyapps@outlook.com"},
    }
    if LIVE:
        app_ld["installUrl"] = t["store"]
        app_ld["datePublished"] = LIVE_SINCE
        app_ld["softwareVersion"] = "1.0"
        app_ld["sameAs"] = [f"https://apps.apple.com/app/id{APP_ID}"]
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in t["faq"]]}
    itunes = f'\n  <meta name="apple-itunes-app" content="app-id={APP_ID}">' if LIVE else ""
    en_on = ' class="on" aria-current="page"' if lang == "en" else ""
    tr_on = ' class="on" aria-current="page"' if lang == "tr" else ""
    en_href, tr_href = ("./", "tr/") if lang == "en" else ("../", "./")
    return f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{e(t["title"])}</title>
  <meta name="description" content="{e(desc)}">
  <meta name="theme-color" content="#fbeeda">
  <link rel="canonical" href="{canonical}">
  <link rel="alternate" hreflang="en" href="https://hyapps.app/crushcan/">
  <link rel="alternate" hreflang="tr" href="https://hyapps.app/crushcan/tr/">
  <link rel="alternate" hreflang="x-default" href="https://hyapps.app/crushcan/">{itunes}
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="HY Apps">
  <meta property="og:title" content="{e(t["title"])}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:image" content="https://hyapps.app/assets/og/crushcan-{lang}.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:url" content="{canonical}">
  <meta property="og:locale" content="{"en_US" if lang == "en" else "tr_TR"}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="alternate" type="application/rss+xml" title="HY Apps" href="{"/tr/feed.xml" if lang == "tr" else "/feed.xml"}">
  <link rel="icon" href="/crushcan/img/icon.png">
  <link rel="apple-touch-icon" href="/crushcan/img/icon.png">
  <link rel="stylesheet" href="/crushcan/crushcan.css">
  <script type="application/ld+json">{json.dumps(app_ld, ensure_ascii=False)}</script>
  <script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
  {ANALYTICS}
</head>
<body>
<header class="bar">
  <a class="brand" href="./"><img src="{i}icon.png" alt="" width="28" height="28">Crush Can</a>
  <nav><a href="#features">{t["nav_features"]}</a><a href="#support">{t["nav_support"]}</a>
    <span class="lang"><a href="{en_href}" hreflang="en" lang="en"{en_on}>EN</a><a href="{tr_href}" hreflang="tr" lang="tr"{tr_on}>TR</a></span></nav>
</header>

<section class="hero">
  <img class="icon" src="{i}icon.png" alt="Crush Can app icon" width="112" height="112">
  <p class="eyebrow">{e(t["eyebrow"])}</p>
  <h1>{t["h1"]}</h1>
  <p class="lead">{e(t["lead"])}</p>
  {store_button(t)}
  <p class="note">{e(t["note"])}</p>
  <figure class="hero-pic"><img class="beach" src="{i}hero.jpg" alt="{e(t["pic_alt"])}" width="1800" height="828"><figcaption>{e(t["pic_cap"])}</figcaption></figure>
</section>

<main>
  <section class="features" id="features">{feats}</section>

  <section>
    <p class="kicker">{e(t["day_kicker"])}</p>
    <h2>{e(t["day_h"])}</h2>
    <div class="twists">{steps}</div>
  </section>

  <section class="shots-sec">
    <h2>{e(t["gallery_h"])}</h2>
    <div class="shots wide">{shots}</div>
  </section>

  <section class="support" id="support">
    <h2>{e(t["support_h"])}</h2>
    <p class="card">{t["contact"].format(mail=MAIL)}</p>
    {faq}
  </section>
</main>

<footer class="foot">
  <a href="{"/" if lang == "en" else "/tr/"}">HY Apps</a><a href="{t["privacy_href"]}">{t["footer_privacy"]}</a>
  <a href="{t["other_href"]}">{t["other_label"]}</a><a href="mailto:hyapps@outlook.com">hyapps@outlook.com</a>
  <p>{e(t["made"])} © 2026 HY Apps</p>
</footer>
</body>
</html>
'''


def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(text)
    print("wrote", rel)


write("crushcan/privacy.html", privacy())
write("crushcan/index.html", page(T["en"]))
write("crushcan/tr/index.html", page(T["tr"]))
