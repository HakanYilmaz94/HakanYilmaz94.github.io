#!/usr/bin/env python3
"""Antvale pages on hyapps.app: landing pages (EN + TR, also the App Store support page) + privacy policy.

Run: python3 -I tools/build_antvale.py   (then build_press.py, build_guides.py and build_llms.py)
Until the app is on the App Store, LIVE is False: a "coming soon" badge instead of the store button, no Smart App Banner.
When Apple approves it: LIVE = True, rerun this and the others, update llms.txt + the studio home pages (remove "Coming soon/Yakında").
Pictures: img/*.jpg are game scenes drawn by AntMill/Tools/Snap (home, siegefar, lion); icon.png is the app icon.
No prices here. The privacy policy must match App/Track.swift, App/Store.swift and App/PrivacyInfo.xcprivacy.
"""
import html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANALYTICS = ("<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' "
             "data-cf-beacon='{\"token\": \"89e9ceae59114244a972f60af4a20851\"}'></script><!-- End Cloudflare Web Analytics -->")
NAME = "Antvale: Ant Colony Wars"
SHORT = "Antvale"
MAIL = '<a href="mailto:hyapps@outlook.com?subject=Antvale">hyapps@outlook.com</a>'
LIVE = True
APP_ID = "6850902170"
LANGS = ["en", "tr", "de", "fr", "es", "it", "pt-BR", "nl", "sv", "da", "nb", "fi", "pl", "ru", "ja", "ko", "zh-Hans", "zh-Hant", "ar", "he", "id", "vi", "th"]

PRIVACY = {
    "en": dict(h="Privacy Policy", date=f"{NAME} · Effective December 23, 2026", sections=[
        (None, "Antvale is an ant colony game for iPhone and iPad. It needs no account, shows no ads and does not track you. This page explains "
               "in plain words what the game stores, what leaves your device, and why."),
        ("No account", "You do not need an account to play. We never ask for your name, e-mail address, contacts or location."),
        ("Stored on your device", "Your colony, progress and settings are stored on your device. We do not receive a copy. Deleting the app "
         "deletes them from the device."),
        ("iCloud", "If iCloud is on, a copy of your colony and its look is also kept in your own iCloud account, so that you can carry on "
         "with another iPhone or iPad. It is between you and Apple; we cannot see it. To keep the game out of iCloud, turn it off in the "
         "iCloud section of your device's Settings. If you back up your iPhone with iCloud or a computer, Apple's backup can include the game's save; "
         "we cannot see it."),
        ("Anonymous usage statistics (Google Analytics for Firebase)", "Copies installed from the App Store send anonymous events, for "
         "example a finished goal, an upgrade bought with food, the result of a boss fight, how long a session lasted, whether the "
         "purchase screen was opened, and how smoothly the game runs. They carry a random app-instance identifier and basic device "
         "information (model, iOS version, language), and Google derives an approximate location such as your country or city from the IP "
         "address. We use them only to make the game better. They contain no name, e-mail or advertising identifier, are not linked to "
         "you and are not used for advertising."),
        ("Crash reports (Firebase Crashlytics)", "If the game crashes, a copy installed from the App Store sends a report with the "
         "technical state of the game, the device model, the iOS version and a random installation identifier, so that we can fix the "
         "problem. Google processes the statistics and crash reports for us under the "
         "<a href=\"https://firebase.google.com/support/privacy\">Firebase privacy terms</a>."),
        ("Game Center", "If you are signed in to Game Center, the game sends your fastest victory, the food your colonies carried and your achievements to "
         "Apple's Game Center, where other players can see them next to your Game Center nickname. This is between you and Apple, under Apple's privacy "
         "policy; we do not store it. Without Game Center the game plays the same."),
        ("Reminders", "If you allow notifications, the game itself schedules a few reminders on your device, for example when the ants' shift is over. "
         "Nothing is sent over the internet for this. Turn them off in the game's settings or in the Settings app."),
        ("No ads, no tracking", "The game contains no advertising, does not use the advertising identifier and does not follow you "
         "across other apps or websites. We do not sell data."),
        ("Purchases", "Purchases are handled entirely by Apple through the App Store. We never see your payment details; the game "
         "only learns which of its purchases (The Whole Valley, Deluxe) are active. A completed purchase is also counted in the anonymous statistics above "
         "(which product, its price and currency), without anything that identifies you."),
        ("If you write to us", "When you send us an e-mail, we use your address and message only to answer you."),
        ("This website", "hyapps.app uses Cloudflare Web Analytics, which counts visits without cookies and without identifying you."),
        ("Children", "The game has no chat and no way to share personal information with other players. Purchases follow Apple's Ask "
         "to Buy and Screen Time limits."),
        ("Your choices", "You can start over from the game's settings, which also replaces the iCloud copy as you play on, and delete the data on your device by deleting the app."),
        ("Changes and contact", "If a future version changes any of this, this page will say so, with a new date. "
         "Questions: " + MAIL + "."),
    ]),
    "tr": dict(h="Gizlilik Politikası", date=f"{NAME} · Yürürlük: 23 Aralık 2026", sections=[
        (None, "Antvale, iPhone ve iPad için bir karınca kolonisi oyunudur. Hesap gerektirmez, reklam göstermez ve seni izlemez. Bu sayfa oyunun "
               "neyi sakladığını, cihazından neyin çıktığını ve nedenini sade bir dille anlatır."),
        ("Hesap yok", "Oynamak için hesap gerekmez. Adını, e-posta adresini, kişilerini ya da konumunu hiçbir zaman istemeyiz."),
        ("Cihazında saklananlar", "Kolonin, ilerlemen ve ayarların cihazında saklanır. Bize bir kopyası gelmez. Uygulamayı silmek onları "
         "cihazdan siler."),
        ("iCloud", "iCloud açıksa koloninin ve görünümünün bir kopyası kendi iCloud hesabında da durur; böylece başka bir iPhone ya da "
         "iPad'de kaldığın yerden sürdürürsün. Bu, Apple ile senin aranda; biz göremeyiz. İstemezsen cihazının Ayarlar'ındaki iCloud "
         "bölümünden oyunu kapatabilirsin. iPhone'unu iCloud ya da bilgisayarla yedekliyorsan Apple'ın yedeği oyunun kaydını içerebilir; onu biz göremeyiz."),
        ("Anonim kullanım istatistikleri (Google Analytics for Firebase)", "App Store'dan kurulan kopyalar anonim olaylar gönderir; örneğin "
         "tamamlanan bir hedef, yiyecekle alınan bir yükseltme, bir boss savaşının sonucu, oturumun ne kadar sürdüğü, satın alma ekranının "
         "açılıp açılmadığı ve oyunun ne kadar akıcı çalıştığı. Bunlar rastgele bir uygulama örneği kimliği ve temel cihaz bilgisi (model, iOS "
         "sürümü, dil) taşır; Google, IP adresinden ülke ya da şehir gibi yaklaşık bir konum çıkarır. Yalnız oyunu iyileştirmek için "
         "kullanırız. Ad, e-posta ya da reklam kimliği içermez, sana bağlanmaz, reklam için kullanılmaz."),
        ("Çökme raporları (Firebase Crashlytics)", "Oyun çökerse App Store'dan kurulan kopya; oyunun teknik durumunu, cihaz modelini, iOS "
         "sürümünü ve rastgele bir kurulum kimliğini içeren bir rapor gönderir; sorunu böyle düzeltebiliriz. Google, istatistikleri ve çökme "
         "raporlarını bizim adımıza <a href=\"https://firebase.google.com/support/privacy\">Firebase gizlilik koşulları</a> kapsamında işler."),
        ("Game Center", "Game Center'a giriş yaptıysan oyun en hızlı zaferini, kolonilerinin taşıdığı yiyeceği ve başarımlarını Apple'ın Game Center'ına "
         "gönderir; başka oyuncular bunları Game Center takma adının yanında görebilir. Bu, Apple'ın gizlilik politikası kapsamında Apple ile senin aranda; "
         "biz saklamayız. Oyun Game Center olmadan da aynıdır."),
        ("Hatırlatmalar", "Bildirimlere izin verirsen oyun, örneğin karıncaların mesaisi bitince, cihazında birkaç hatırlatma planlar. Bunun için "
         "internetten hiçbir şey gönderilmez. Oyunun ayarlarından ya da Ayarlar uygulamasından kapatabilirsin."),
        ("Reklam yok, izleme yok", "Oyunda reklam yoktur; oyun reklam kimliğini kullanmaz ve seni başka uygulama ya da sitelerde "
         "takip etmez. Veri satmayız."),
        ("Satın almalar", "Satın almaları tamamen Apple, App Store üzerinden yürütür. Ödeme bilgilerini hiçbir zaman görmeyiz; oyun yalnız "
         "hangi satın almaların (Tüm Vadi, Deluxe) açık olduğunu öğrenir. Tamamlanan bir satın alma, seni tanıtan hiçbir bilgi olmadan yukarıdaki anonim "
         "istatistiklerde de sayılır (hangi ürün, fiyatı ve para birimi)."),
        ("Bize yazarsan", "Bize e-posta gönderdiğinde adresini ve mesajını yalnız sana cevap vermek için kullanırız."),
        ("Bu web sitesi", "hyapps.app, ziyaretleri çerezsiz ve seni tanımadan sayan Cloudflare Web Analytics kullanır."),
        ("Çocuklar", "Oyunda sohbet ya da diğer oyuncularla kişisel bilgi paylaşma yolu yoktur. Satın almalar Apple'ın Satın Alma İzni "
         "ve Ekran Süresi sınırlarına tabidir."),
        ("Seçimlerin", "Oyunun ayarlarından baştan başlayabilir (oynadıkça iCloud'daki kopya da yenilenir), cihazındaki verileri uygulamayı silerek silebilirsin."),
        ("Değişiklikler ve iletişim", "İleriki bir sürüm bunlardan birini değiştirirse bu sayfa bunu yeni tarihle yazar. "
         "Sorular için: " + MAIL + "."),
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
  <title>Antvale Privacy Policy · Gizlilik Politikası</title>
  <meta name="description" content="Antvale privacy policy: no account, no ads, no tracking; anonymous usage statistics and crash reports (Firebase), save kept on the device.">
  <link rel="canonical" href="https://hyapps.app/antvale/privacy.html">
  <link rel="icon" href="/antvale/img/icon.png">
  <link rel="stylesheet" href="/antvale/antvale.css">
  {ANALYTICS}
</head>
<body class="policy">
<main>
  <nav class="crumbs"><a href="/">HY Apps</a> · <a href="./">Antvale</a> · <a href="./#support">Support</a> · <a href="#tr">Türkçe</a></nav>
  {"".join(body)}
</main>
</body>
</html>
'''


T = {
    "en": dict(
        lang="en", path="/antvale/", img="img/", other_href="tr/", other_label="Türkçe", privacy_href="privacy.html",
        store=f"https://apps.apple.com/app/apple-store/id{APP_ID}?pt=129592179&ct=web&mt=8",
        title="Antvale: Ant Colony Wars, an Ant Colony Game for iPhone and iPad",
        desc="Grow a handful of ants into a swarm of thousands, dig a kingdom under the grass and take the valley back from giants. Offline, no ads.",
        eyebrow="An ant colony game",
        h1="Tiny ants. <em>Big plans.</em>",
        lead="It starts with a handful of ants and a crumb. It ends with thousands of them marching on a monster.",
        soon="Coming soon to the App Store", cta="Download on the App Store",
        note="iPhone and iPad · plays offline",
        nav_features="Features", nav_support="Support",
        shots=[("nest", "An ant nest in a green meadow with trails of ants running to fields and food"),
               ("antlion", "The antlion, a giant with huge jaws, waiting in its sand pit"),
               ("swarm", "Thousands of ants flooding the valley around a stag beetle, with the antlion's desert behind")],
        features=[
            ("🐜", "A living swarm", "Every ant walks, carries, follows trails and bites on its own. More than 10,000 fit on the screen."),
            ("👆", "Draw the way", "Draw a scent line with your finger and the swarm follows it. Drop sugar where you want a crowd."),
            ("⛏️", "Dig deeper", "Six rooms under the grass, from the hatchery to the queen's chamber, each with its own upgrades."),
            ("🪲", "Giants in the way", "A stag beetle, a great toad, a centipede and a rival red nest. Their trophies open new lands."),
            ("🦂", "The antlion is hungry", "It demands tribute: food or ants. It pays in amber. One day you stop paying."),
            ("🌧️", "Rain, Fury, Rally", "Earn abilities and save them for the moment that counts."),
            ("🏁", "A real ending", "A finale in three stages, then free play for as long as you like."),
            ("📴", "Offline, no ads", "No account, no connection, no subscription."),
        ],
        day_kicker="How it plays", day_h="From a crumb to a kingdom.",
        steps=[("Gather", "Plant fields and let the trails do the work."),
               ("Dig", "Open rooms and buy upgrades with food."),
               ("Surround", "Send the swarm at whatever is too big for one ant."),
               ("Refuse", "When the colony is ready, stop paying the antlion.")],
        guides_h="Guides",
        guides=[("/antvale/faq/", "Antvale FAQ"), ("/antvale/beginners-guide/", "Beginner's guide: 11 tips"), ("/antvale/best-ant-colony-games-iphone/", "Best ant colony games: how to choose")],
        support_h="Support",
        contact="A bug, an idea or a question? Write to us at {mail}. Please include your device model and iOS version. We read every message.",
        faq=[
            ("Where can I get it?", "Antvale is on the App Store for iPhone and iPad (iOS 18 or later)."),
            ("Is it free?", "The first land is free to play, with no time limit. One purchase, The Whole Valley, opens the remaining "
             "three lands, the other bosses and the finale. Deluxe adds colors, hats and nests for the colony; they change only the look. You pay once and keep it. There is no subscription."),
            ("How do I restore my purchase?", "Open Settings in the game and choose Restore purchase. Use the same Apple Account you bought it with."),
            ("Does it have ads?", "No. The game has no ads."),
            ("Does it work offline?", "Yes. Only purchases, iCloud and Game Center need a connection."),
            ("Do my ants work while I am away?", "Yes, at a slower pace and for up to three hours at a time. The antlion waits politely."),
            ("I keep losing to a boss. What now?", "Only the first boss comes back weaker. From the second boss on the colony ends if the nest is torn down, so check the forecast first, "
             "grow the colony, sharpen the bites in the War Room and try again. Rally and Fury help most when saved for the fight."),
            ("Is there Game Center?", "Yes, if you want it: two leaderboards (fastest victory, food carried) and 14 achievements."),
            ("Will my progress move to a new iPhone?", "Yes, if iCloud is on for the game: the colony follows your Apple Account. If both devices have a colony, "
             "the game asks which one to keep."),
            ("My iPhone gets warm. What can I do?", "Turn off Smooth motion (60 fps) in the game's settings."),
            ("How do I start over?", "Open Settings and choose Start over. Your purchase stays."),
            ("Is there an iPad version?", "Yes. It plays in every direction and in a window."),
            ("Which languages does it speak?", "23 languages, including English, Turkish, German, French, Spanish, Japanese, Korean and Chinese."),
            ("What data does it collect?", "Only anonymous usage statistics and crash reports; no account and no tracking. Everything is in the "
             "<a href=\"privacy.html\">privacy policy</a>."),
        ],
        made="Made with care by an independent developer.", footer_privacy="Privacy policy",
    ),
    "tr": dict(
        lang="tr", path="/antvale/tr/", img="../img/", other_href="../", other_label="English", privacy_href="../privacy.html#tr",
        store=f"https://apps.apple.com/tr/app/apple-store/id{APP_ID}?pt=129592179&ct=web&mt=8",
        title="Antvale: Ant Colony Wars, iPhone ve iPad için Karınca Kolonisi Oyunu",
        desc="Bir avuç karıncadan binlerce kişilik bir sürü kur, çimlerin altına bir krallık kaz, vadiyi devlerden geri al. İnternetsiz, reklamsız.",
        eyebrow="Bir karınca kolonisi oyunu",
        h1="Minik karıncalar. <em>Büyük planlar.</em>",
        lead="Bir avuç karınca ve bir kırıntıyla başlıyor. Binlercesinin bir canavarın üstüne yürümesiyle bitiyor.",
        soon="Yakında App Store'da", cta="App Store'dan indir",
        note="iPhone ve iPad · internetsiz oynanır",
        nav_features="Özellikler", nav_support="Destek",
        shots=[("nest", "Yeşil bir çayırda karınca yuvası; tarlalara ve yiyeceklere uzanan karınca yolları"),
               ("antlion", "Kum çukurunda bekleyen, koca çeneli dev karınca aslanı"),
               ("swarm", "Bir geyik böceğinin çevresinde vadiyi dolduran binlerce karınca, arkada karınca aslanının çölü")],
        features=[
            ("🐜", "Yaşayan bir sürü", "Her karınca kendi başına yürür, taşır, iz sürer ve ısırır. Ekrana 10.000'den fazlası sığar."),
            ("👆", "Yolu sen çiz", "Parmağınla bir koku çizgisi çiz, sürü peşinden gelsin. Kalabalık istediğin yere şeker bırak."),
            ("⛏️", "Derine kaz", "Çimlerin altında altı oda: kuluçka odasından kraliçe odasına, her birinin kendi yükseltmeleri var."),
            ("🪲", "Yolda devler var", "Geyik böceği, koca kurbağa, kırkayak ve rakip kızıl yuva. Ganimetleri yeni bölgeler açar."),
            ("🦂", "Karınca aslanı acıktı", "Haraç istiyor: yiyecek ya da karınca. Kehribarla öder. Bir gün ödemeyi kesersin."),
            ("🌧️", "Yağmur, Öfke, Toplan", "Yetenekler kazan, onları en gerekli ana sakla."),
            ("🏁", "Gerçek bir son", "Üç aşamalı bir final, sonra dilediğin kadar serbest oyun."),
            ("📴", "İnternetsiz, reklamsız", "Hesap yok, bağlantı yok, abonelik yok."),
        ],
        day_kicker="Nasıl oynanır", day_h="Bir kırıntıdan bir krallığa.",
        steps=[("Topla", "Tarla ek, gerisini koku izleri halletsin."),
               ("Kaz", "Oda aç, yiyecekle yükseltme al."),
               ("Kuşat", "Tek karıncaya büyük gelen her şeyin üstüne sürüyü gönder."),
               ("Reddet", "Koloni hazır olunca karınca aslanına ödemeyi kes.")],
        guides_h="Rehberler",
        guides=[("/antvale/tr/sss/", "Antvale SSS"), ("/antvale/tr/baslangic-rehberi/", "Başlangıç rehberi: 11 ipucu"), ("/antvale/tr/en-iyi-karinca-oyunlari/", "En iyi karınca oyunları: nasıl seçilir")],
        support_h="Destek",
        contact="Bir hata, bir fikir ya da bir soru mu var? {mail} adresine yaz. Lütfen cihaz modelini ve iOS sürümünü de ekle. Her mesajı okuyoruz.",
        faq=[
            ("Nereden indirilir?", "Antvale, iPhone ve iPad için App Store'da (iOS 18 ve sonrası)."),
            ("Ücretsiz mi?", "İlk bölge ücretsiz oynanır ve süre sınırı yoktur. Bir satın alma, Tüm Vadi, kalan üç bölgeyi, öteki boss'ları ve "
             "finali açar. Deluxe koloniye renkler, şapkalar ve yuvalar ekler; yalnız görünüşü değiştirir. Bir kez ödersin, hep senin olur. Abonelik yoktur."),
            ("Satın alımımı nasıl geri yüklerim?", "Oyunda Ayarlar'ı aç ve Satın alımı geri yükle'yi seç. Satın aldığın Apple Hesabı ile giriş yapmış olmalısın."),
            ("Reklam var mı?", "Hayır. Oyunda reklam yok."),
            ("İnternetsiz oynanır mı?", "Evet. Yalnız satın alma, iCloud ve Game Center bağlantı ister."),
            ("Ben yokken karıncalar çalışır mı?", "Evet, daha yavaş ve bir seferde en çok üç saat. Karınca aslanı kibarca bekler."),
            ("Bir boss'a hep yeniliyorum, ne yapmalıyım?", "Yalnız ilk boss zayıflayıp geri gelir. İkinci boss'tan başlayarak yuva yıkılırsa koloni biter; önce tahmine bak, "
             "koloniyi büyüt, Savaş Odası'nda ısırıkları keskinleştir ve yeniden dene. Toplan ve Öfke en çok savaşa saklandığında işe yarar."),
            ("Game Center var mı?", "Evet, istersen: iki sıralama (en hızlı zafer, taşınan yiyecek) ve 14 başarım."),
            ("İlerlemem yeni iPhone'a geçer mi?", "Evet, oyun için iCloud açıksa: koloni Apple Hesabı'nla gelir. İki cihazda da koloni varsa oyun "
             "hangisinin kalacağını sorar."),
            ("iPhone'um ısınıyor, ne yapabilirim?", "Oyunun ayarlarından Akıcı görüntü (60 kare) seçeneğini kapat."),
            ("Baştan nasıl başlarım?", "Ayarlar'ı aç ve Baştan başla'yı seç. Satın alımın durur."),
            ("iPad sürümü var mı?", "Evet. Her yönde ve pencerede oynanır."),
            ("Hangi dilleri destekliyor?", "Türkçe, İngilizce, Almanca, Fransızca, İspanyolca, Japonca, Korece ve Çince dahil 23 dil."),
            ("Hangi verileri topluyor?", "Yalnız anonim kullanım istatistikleri ve çökme raporları; hesap ve izleme yok. Hepsi "
             "<a href=\"../privacy.html#tr\">gizlilik politikasında</a>."),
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
    shots = "".join(f'<img src="{i}{n}.jpg" alt="{e(a)}" width="603" height="1311">' for n, a in t["shots"])
    feats = "".join(f'<div class="feat"><span class="em" aria-hidden="true">{em}</span><h3>{e(h)}</h3><p>{e(p)}</p></div>'
                    for em, h, p in t["features"])
    steps = "".join(f"<div><b>{n}. {e(h)}</b><span>{e(d)}</span></div>" for n, (h, d) in enumerate(t["steps"], 1))
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{a}</p></details>" for q, a in t["faq"])
    guides = "".join(f'<a href="{h}">{e(n)} →</a>' for h, n in t["guides"])
    plain = lambda a: html.unescape(__import__("re").sub(r"<[^>]+>", "", a))
    canonical = f"https://hyapps.app{t['path']}"
    desc = meta_desc(t["desc"])
    app_ld = {
        "@context": "https://schema.org", "@type": ["VideoGame", "MobileApplication"], "name": NAME,
        "alternateName": [SHORT], "operatingSystem": "iOS 18 or later",
        "applicationCategory": "GameApplication", "applicationSubCategory": "Strategy", "genre": ["Strategy", "Simulation"],
        "description": t["desc"], "url": canonical, "inLanguage": lang, "availableLanguage": LANGS,
        "image": "https://hyapps.app/antvale/img/icon.png",
        "gamePlatform": ["iPhone", "iPad"], "playMode": "SinglePlayer", "numberOfPlayers": {"@type": "QuantitativeValue", "value": 1},
        "keywords": ("ant colony game, ant game, colony simulator, incremental strategy, offline game"
                     if lang == "en" else "karınca oyunu, karınca kolonisi oyunu, koloni simülasyonu, strateji, internetsiz oyun"),
        "featureList": [f"{f[1]}: {f[2]}" for f in t["features"]],
        "author": {"@type": "Organization", "name": "HY Apps", "url": "https://hyapps.app/"},
        "publisher": {"@type": "Organization", "name": "HY Apps", "url": "https://hyapps.app/", "email": "hyapps@outlook.com"},
    }
    if LIVE:
        app_ld["installUrl"] = t["store"]
        app_ld["datePublished"] = "2026-12-24"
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
  <meta name="theme-color" content="#f6f4e4">
  <link rel="canonical" href="{canonical}">
  <link rel="alternate" hreflang="en" href="https://hyapps.app/antvale/">
  <link rel="alternate" hreflang="tr" href="https://hyapps.app/antvale/tr/">
  <link rel="alternate" hreflang="x-default" href="https://hyapps.app/antvale/">{itunes}
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="HY Apps">
  <meta property="og:title" content="{e(t["title"])}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:image" content="https://hyapps.app/assets/og/antvale-{lang}.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:url" content="{canonical}">
  <meta property="og:locale" content="{"en_US" if lang == "en" else "tr_TR"}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="alternate" type="application/rss+xml" title="HY Apps" href="{"/tr/feed.xml" if lang == "tr" else "/feed.xml"}">
  <link rel="icon" href="/antvale/img/icon.png">
  <link rel="apple-touch-icon" href="/antvale/img/icon.png">
  <link rel="stylesheet" href="/antvale/antvale.css">
  <script type="application/ld+json">{json.dumps(app_ld, ensure_ascii=False)}</script>
  <script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
  {ANALYTICS}
</head>
<body>
<header class="bar">
  <a class="brand" href="./"><img src="{i}icon.png" alt="" width="28" height="28">Antvale</a>
  <nav><a href="#features">{t["nav_features"]}</a><a href="#support">{t["nav_support"]}</a>
    <span class="lang"><a href="{en_href}" hreflang="en" lang="en"{en_on}>EN</a><a href="{tr_href}" hreflang="tr" lang="tr"{tr_on}>TR</a></span></nav>
</header>

<section class="hero">
  <img class="icon" src="{i}icon.png" alt="Antvale app icon" width="112" height="112">
  <p class="eyebrow">{e(t["eyebrow"])}</p>
  <h1>{t["h1"]}</h1>
  <p class="lead">{e(t["lead"])}</p>
  {store_button(t)}
  <p class="note">{e(t["note"])}</p>
  <div class="hero-shots">{shots}</div>
</section>

<main>
  <section class="features" id="features">{feats}</section>

  <section>
    <p class="kicker">{e(t["day_kicker"])}</p>
    <h2>{e(t["day_h"])}</h2>
    <div class="twists">{steps}</div>
  </section>

  <section class="guides-sec">
    <h2>{e(t["guides_h"])}</h2>
    <div class="guides-links">{guides}</div>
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


write("antvale/privacy.html", privacy())
write("antvale/index.html", page(T["en"]))
write("antvale/tr/index.html", page(T["tr"]))
