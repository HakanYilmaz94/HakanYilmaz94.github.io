#!/usr/bin/env python3
"""Untangle the Cables pages on hyapps.app: landing pages (EN + TR, also the App Store support page) + privacy policy.

Run: python3 -I tools/build_untanglethecables.py   (then build_guides.py for the sitemap and build_llms.py)
Until the app is on the App Store, LIVE is False: a "coming soon" badge instead of the store button, no Smart App Banner.
When Apple approves it: LIVE = True, set LIVE_SINCE, rerun, update llms.txt, build_press.py and the studio home pages (remove "Coming soon/Yakında").
Pictures: simulator frames of the game (-picture YES -at x,z,yaw,pitch), scaled to 1200 px; img/hero.jpg is 1800 px.
This page is the App Store support page: do not name or link the "games like ..." guide here (it is linked from the other guides and llms.txt).
No prices here. The privacy policy must match App/Services/Report.swift, Cloud.swift, GameCenter.swift and Updates.swift.
"""
import html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANALYTICS = ("<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' "
             "data-cf-beacon='{\"token\": \"89e9ceae59114244a972f60af4a20851\"}'></script><!-- End Cloudflare Web Analytics -->")
NAME = "Untangle the Cables"
MAIL = '<a href="mailto:hyapps@outlook.com?subject=Untangle%20the%20Cables">hyapps@outlook.com</a>'
LIVE = False
LIVE_SINCE = ""
APP_ID = "6852549989"

PRIVACY = {
    "en": dict(h="Privacy Policy", date=f"{NAME} · Effective December 28, 2026", sections=[
        (None, "Untangle the Cables is a first-person cable game for iPhone and iPad. It needs no account, shows no ads and does not track you. "
               "This page explains in plain words what the game stores, what leaves your device, and why."),
        ("No account", "You do not need an account to play. We never ask for your name, e-mail address, contacts or location."),
        ("Stored on your device", "Your night, money, upgrades, best time, settings and extras (also the name you may write on the brass plate) are stored on "
         "your device. We never receive that name. Deleting the app deletes them (see also iCloud below)."),
        ("iCloud", "Your save and best time are also kept in your own iCloud account through Apple's iCloud key-value storage, so you can go on "
         "on another device. We cannot see them. You can turn this off for Untangle the Cables in the iOS Settings app."),
        ("Game Center", "Game Center is optional. If you are signed in, the game sends your fastest finished night, the number of cables you have "
         "connected and your achievements to Game Center, which Apple runs. Other players can see your Game Center nickname there. "
         "You can manage this in the iOS Settings app."),
        ("Anonymous usage statistics (Firebase)", "Copies installed from the App Store send anonymous events to Google Analytics for Firebase, "
         "for example how many cables are connected, an upgrade bought with game money, a finished repair, a changed setting, or how smoothly the game runs (frames per second) and whether the device gets warm. They carry a random "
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
    "tr": dict(h="Gizlilik Politikası", date=f"{NAME} · Yürürlük: 28 Aralık 2026", sections=[
        (None, "Untangle the Cables, iPhone ve iPad için birinci şahıs bir kablo oyunudur. Hesap gerektirmez, reklam göstermez ve seni izlemez. "
               "Bu sayfa oyunun neyi sakladığını, cihazından neyin çıktığını ve nedenini sade bir dille anlatır."),
        ("Hesap yok", "Oynamak için hesap gerekmez. Adını, e-posta adresini, kişilerini ya da konumunu hiçbir zaman istemeyiz."),
        ("Cihazında saklananlar", "Gecen, paran, yükseltmelerin, en iyi süren, ayarların ve ekstraların (pirinç levhaya yazabileceğin ad dahil) cihazında "
         "saklanır. Bu ad bize hiç gelmez. Uygulamayı silmek hepsini siler (aşağıdaki iCloud bölümüne de bak)."),
        ("iCloud", "Kaydın ve en iyi süren ayrıca Apple'ın iCloud anahtar-değer depolaması ile kendi iCloud hesabında tutulur; böylece başka bir "
         "cihazda devam edebilirsin. Bunları biz göremeyiz. iOS Ayarlar uygulamasında Untangle the Cables için kapatabilirsin."),
        ("Game Center", "Game Center isteğe bağlıdır. Giriş yaptıysan oyun en hızlı bitirdiğin geceyi, bağladığın kablo sayısını ve başarımlarını "
         "Apple'ın işlettiği Game Center'a gönderir. Diğer oyuncular orada Game Center takma adını görebilir. Bunu iOS Ayarlar "
         "uygulamasından yönetebilirsin."),
        ("Anonim kullanım istatistikleri (Firebase)", "App Store'dan kurulan kopyalar Google Analytics for Firebase'e anonim olaylar gönderir; örneğin "
         "kaç kablonun bağlandığı, oyun parasıyla alınan bir yükseltme ya da biten bir onarım, değişen bir ayar ya da oyunun ne kadar akıcı çalıştığı (saniyedeki kare sayısı) ve cihazın ısınıp ısınmadığı. Bunlar rastgele bir uygulama örneği kimliği ve temel "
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
  <title>Untangle the Cables Privacy Policy · Gizlilik Politikası</title>
  <meta name="description" content="Untangle the Cables privacy policy: no account, no ads, no tracking; anonymous Firebase statistics and crash reports, iCloud save, optional Game Center.">
  <link rel="canonical" href="https://hyapps.app/untanglethecables/privacy.html">
  <link rel="icon" href="/untanglethecables/img/icon.png">
  <link rel="stylesheet" href="/untanglethecables/untanglethecables.css">
  {ANALYTICS}
</head>
<body class="policy">
<main>
  <nav class="crumbs"><a href="/">HY Apps</a> · <a href="./">Untangle the Cables</a> · <a href="./#support">Support</a> · <a href="#tr">Türkçe</a></nav>
  {"".join(body)}
</main>
</body>
</html>
'''


T = {
    "en": dict(
        lang="en", path="/untanglethecables/", img="img/", other_href="tr/", other_label="Türkçe", privacy_href="privacy.html",
        store=f"https://apps.apple.com/app/apple-store/id{APP_ID}?pt=129592179&ct=web&mt=8",
        title="Untangle the Cables: a First-Person Cable Game for iPhone and iPad",
        desc="A storm left 1,500 telephone cables in a heap. Pull them out, read the tags, plug them in and light up the city again. Offline, no ads, with a real ending.",
        eyebrow="A first-person cable game",
        h1="1,500 cables. <em>One long night.</em>",
        lead="The storm tore down every telephone line in the city, and all of them landed on the floor of the old exchange. Pull one out, read its "
             "tag, find the socket, then go back for the other end.",
        soon="Coming soon to the App Store", cta="Download on the App Store",
        note="iPhone and iPad · landscape · plays offline",
        nav_features="Features", nav_support="Support",
        pic_alt="The hall of a 1950s telephone exchange at night with heaps of coloured cables on the wooden floor",
        pic_cap="The exchange at the start of the night",
        features=[
            ("🔌", "Real heaps of cable", "Every cable lies in a pile and comes out metre by metre as you walk away with it."),
            ("🏷️", "Find the socket yourself", "The tag names a board and a number. The way there is up to you: 100 boards in 5 wings, all open from the start."),
            ("🌃", "The city wakes up", "Each finished line lights a few more windows behind the glass."),
            ("🪢", "Knots, repairs and fuses", "Work a knot loose, join the loose wires of a faulty board and change a blown fuse."),
            ("🧰", "32 upgrades", "Better shoes, a cart you push and load, an apprentice who hangs cables on hooks, and a ceiling carriage that lays them for you."),
            ("🌅", "A real ending, then a new night", "When all 1,500 cables are in, the city says good morning. The next night has new wiring and your time to beat."),
            ("🏆", "Game Center", "Two leaderboards and ten achievements."),
            ("☁️", "Go on anywhere", "The save moves between your iPhone and iPad through your own iCloud."),
            ("📴", "Offline, no ads", "No account, no connection and no ads."),
        ],
        gallery_h="Pictures from the game", guides_h="Guides",
        guides=[("/untanglethecables/faq/", "Untangle the Cables FAQ"), ("/untanglethecables/beginners-guide/", "Beginner's guide: 10 tips"),
                ("/untanglethecables/best-cable-and-tidying-games-iphone/", "Cable and tidying games: how to choose")],
        gallery=[("pile", "One of fifteen heaps"), ("wing", "A wing with twenty boards"), ("coil", "Cables coiled up with the rake"), ("lit", "Hundreds of lines connected"),
                 ("en-repair", "Repairing a faulty board"), ("en-shop", "The mail order catalogue"), ("snow", "The snowy night hall from Deluxe")],
        day_kicker="How it plays", day_h="From one plug to a whole city.",
        steps=[("Pull", "Take a plug and walk; the cable follows you out of the heap."),
               ("Read", "The tag in your hand says where it belongs."),
               ("Plug", "Find the board and the number and push it in."),
               ("Go back", "Fetch the other end, get paid, buy better tools.")],
        support_h="Support",
        contact="A bug, an idea or a question? Write to us at {mail}. Please include your device model and iOS version. We read every message.",
        faq=[
            ("Where can I get it?", LIVE and "Untangle the Cables is on the App Store for iPhone and iPad (iOS 18 or later)." or "It is not out yet. Untangle the Cables is coming to the App Store for iPhone and iPad (iOS 18 or later)."),
            ("Does it have ads?", "No."),
            ("Is there a trial?", "Yes. The first 60 cables are the trial and have no time limit. A one-time purchase opens the whole city. There is no subscription."),
            ("What is in Deluxe?", "The whole city plus extras: a cat or a dog that comes along, three more halls, cable cloths and plugs, more music on the radio and a brass "
             "plate with your name. They are only for looks and sound and give no advantage. If you already own the full game, you can upgrade."),
            ("How do I restore my purchase?", "Open the pause screen and choose Restore purchase."),
            ("Does it work offline?", "Yes. Only iCloud, Game Center and purchases need a connection."),
            ("Does the game have an end?", "Yes. It ends when all 1,500 cables are connected. After that you can stroll through the bright hall or begin a new night with other cables."),
            ("Will my progress move to a new device?", "Yes, through your own iCloud, when you sign in with the same Apple Account. If both devices have a night of their own, "
             "the game asks which one to keep."),
            ("I cannot find the other end of a cable.", "It stays where it lay in the heap until the cable is finished. The tag shows the number of the socket for the end in your hand."),
            ("The game moves too much for me.", "Turn on Reduce Motion in the iOS Settings app under Accessibility; the view then stays still while walking. "
             "The look speed can be changed on the pause screen."),
            ("How do I start over?", "Open the pause screen and choose Start over. Your best time is kept."),
            ("Which languages does it speak?", "25, among them English, Turkish, German, French, Spanish, Italian, Portuguese, Japanese, Korean and Chinese."),
            ("What data does it collect?", "Only anonymous usage statistics and crash reports; no account and no tracking. Everything is in the "
             "<a href=\"privacy.html\">privacy policy</a>."),
        ],
        made="Made with care by an independent developer.", footer_privacy="Privacy policy",
    ),
    "tr": dict(
        lang="tr", path="/untanglethecables/tr/", img="../img/", other_href="../", other_label="English", privacy_href="../privacy.html#tr",
        store=f"https://apps.apple.com/tr/app/apple-store/id{APP_ID}?pt=129592179&ct=web&mt=8",
        title="Untangle the Cables: iPhone ve iPad için Birinci Şahıs Kablo Oyunu",
        desc="Fırtına 1500 telefon kablosunu yere yığdı. Yığından çek, etiketini oku, yuvasına tak ve şehrin ışıklarını yeniden yak. İnternetsiz, reklamsız, sonu olan bir oyun.",
        eyebrow="Birinci şahıs kablo oyunu",
        h1="1500 kablo. <em>Uzun bir gece.</em>",
        lead="Fırtına şehrin bütün telefon hatlarını kopardı, hepsi eski santralin zeminine yığıldı. Bir tanesini çek, etiketini oku, yuvasını bul, "
             "sonra öbür ucu için geri dön.",
        soon="Yakında App Store'da", cta="App Store'dan indir",
        note="iPhone ve iPad · yatay · internetsiz oynanır",
        nav_features="Özellikler", nav_support="Destek",
        pic_alt="Gece vakti 1950'lerden bir telefon santrali salonu, ahşap zeminde renkli kablo yığınları",
        pic_cap="Gecenin başında santral",
        features=[
            ("🔌", "Gerçek kablo yığınları", "Her kablo yığının içinde durur; sen yürüdükçe metre metre dışarı çıkar."),
            ("🏷️", "Yuvayı sen bul", "Etikette panonun adı ve bir numara yazar. Yolu sen bulursun: 5 kanatta 100 pano, hepsi baştan açık."),
            ("🌃", "Şehir uyanıyor", "Biten her hat, camın arkasında birkaç pencere daha yakar."),
            ("🪢", "Düğüm, onarım, sigorta", "Düğümleri çöz, arızalı panonun kopuk tellerini birleştir, atan sigortayı değiştir."),
            ("🧰", "32 yükseltme", "Daha iyi ayakkabılar, itip doldurduğun kablo arabası, kabloları askıya asan çırak ve senin yerine kablo döşeyen tavan arabası."),
            ("🌅", "Gerçek bir son, sonra yeni gece", "1500 kablonun hepsi takılınca şehir günaydın der. Sonraki gecede başka kablolar ve geçmen gereken süren var."),
            ("🏆", "Game Center", "İki sıralama ve on başarım."),
            ("☁️", "Her cihazda devam et", "Kaydın kendi iCloud'un üzerinden iPhone ve iPad arasında geçer."),
            ("📴", "İnternetsiz, reklamsız", "Hesap, bağlantı ve reklam yok."),
        ],
        gallery_h="Oyundan görüntüler", guides_h="Rehberler",
        guides=[("/untanglethecables/tr/sss/", "Untangle the Cables SSS"), ("/untanglethecables/tr/baslangic-rehberi/", "Başlangıç rehberi: 10 ipucu"),
                ("/untanglethecables/tr/kablo-ve-duzenleme-oyunlari/", "Kablo ve düzenleme oyunları: nasıl seçilir")],
        gallery=[("pile", "On beş yığından biri"), ("wing", "Yirmi panolu bir kanat"), ("coil", "Tırmıkla sarmal yapılmış kablolar"), ("lit", "Bağlanmış yüzlerce hat"),
                 ("tr-repair", "Arızalı pano onarımı"), ("tr-shop", "Sipariş kataloğu"), ("snow", "Deluxe'ten karlı gece salonu")],
        day_kicker="Nasıl oynanır", day_h="Bir fişten koca bir şehre.",
        steps=[("Çek", "Bir fiş al ve yürü; kablo yığından arkandan gelir."),
               ("Oku", "Elindeki etiket nereye ait olduğunu söyler."),
               ("Tak", "Panoyu ve numarayı bul, fişi tak."),
               ("Geri dön", "Öbür ucu getir, paranı al, daha iyi alet satın al.")],
        support_h="Destek",
        contact="Bir hata, bir fikir ya da bir soru mu var? {mail} adresine yaz. Lütfen cihaz modelini ve iOS sürümünü de ekle. Her mesajı okuyoruz.",
        faq=[
            ("Nereden indirilir?", LIVE and "Untangle the Cables, iPhone ve iPad için App Store'da (iOS 18 ve sonrası)." or "Henüz çıkmadı. Untangle the Cables yakında iPhone ve iPad için App Store'da olacak (iOS 18 ve sonrası)."),
            ("Reklam var mı?", "Hayır."),
            ("Deneme sürümü var mı?", "Evet. İlk 60 kablo denemedir ve süre sınırı yoktur. Tek seferlik bir satın alma bütün şehri açar. Abonelik yoktur."),
            ("Deluxe'te ne var?", "Bütün şehir ve ekstralar: seninle gelen bir kedi ya da köpek, üç salon daha, kablo kumaşları ve fişler, radyoda daha çok müzik ve adını "
             "taşıyan pirinç bir levha. Yalnız görünüm ve ses içindir, avantaj sağlamaz. Tam oyunu aldıysan yükseltebilirsin."),
            ("Satın alımımı nasıl geri yüklerim?", "Duraklatma ekranını aç ve Satın alımı geri yükle'yi seç."),
            ("İnternetsiz oynanır mı?", "Evet. Yalnız iCloud, Game Center ve satın almalar bağlantı ister."),
            ("Oyunun sonu var mı?", "Evet. 1500 kablonun hepsi bağlanınca biter. Sonra aydınlık salonda dolaşabilir ya da başka kablolarla yeni bir geceye başlayabilirsin."),
            ("İlerlemem yeni cihaza geçer mi?", "Evet, aynı Apple Hesabı ile giriş yapınca kendi iCloud'un üzerinden geçer. İki cihazda ayrı geceler varsa oyun "
             "hangisinin kalacağını sorar."),
            ("Kablonun öbür ucunu bulamıyorum.", "Kablo bitene kadar yığında ilk durduğu yerde kalır. Etiket, elindeki ucun yuva numarasını gösterir."),
            ("Oyundaki hareket beni rahatsız ediyor.", "iOS Ayarlar uygulamasında Erişilebilirlik altından Hareketi Azalt'ı aç; yürürken görüntü sallanmaz. "
             "Bakış hızını duraklatma ekranından değiştirebilirsin."),
            ("Baştan nasıl başlarım?", "Duraklatma ekranını aç ve Baştan başla'yı seç. En iyi süren saklanır."),
            ("Hangi dilleri destekliyor?", "Türkçe ve İngilizce dahil 25 dil."),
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
    feats = "".join(f'<div class="feat"><span class="em" aria-hidden="true">{em}</span><h3>{e(h)}</h3><p>{e(p)}</p></div>'
                    for em, h, p in t["features"])
    steps = "".join(f"<div><b>{n}. {e(h)}</b><span>{e(d)}</span></div>" for n, (h, d) in enumerate(t["steps"], 1))
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{a}</p></details>" for q, a in t["faq"])
    shots = "".join(f'<figure><img src="{i}{n}.jpg" alt="{e(c)}" width="1200" height="552" loading="lazy"><figcaption>{e(c)}</figcaption></figure>' for n, c in t["gallery"])
    guides = "".join(f'<a href="{h}">{e(n)} →</a>' for h, n in t["guides"])
    plain = lambda a: html.unescape(__import__("re").sub(r"<[^>]+>", "", a))
    canonical = f"https://hyapps.app{t['path']}"
    desc = meta_desc(t["desc"])
    app_ld = {
        "@context": "https://schema.org", "@type": ["VideoGame", "MobileApplication"], "name": NAME,
        "operatingSystem": "iOS 18 or later",
        "applicationCategory": "GameApplication", "applicationSubCategory": "Simulation", "genre": ["Simulation", "Puzzle", "Casual"], "softwareVersion": "1.0", "contentRating": "4+",
        "screenshot": [f"https://hyapps.app/untanglethecables/img/{n}.jpg" for n, _ in t["gallery"]],
        "description": t["desc"], "url": canonical, "inLanguage": lang, "availableLanguage": ["en", "tr", "ar", "da", "de", "es", "fi", "fr", "he", "hi", "id", "it", "ja", "ko", "nb", "nl", "pl", "pt-BR", "ru", "sv", "th", "uk", "vi", "zh-Hans", "zh-Hant"],
        "image": "https://hyapps.app/untanglethecables/img/icon.png",
        "gamePlatform": ["iPhone", "iPad"], "playMode": "SinglePlayer", "numberOfPlayers": {"@type": "QuantitativeValue", "value": 1},
        "keywords": ("cable game, untangle cables, telephone exchange, switchboard, first-person puzzle, organizing game, relaxing game, offline game, no ads"
                     if lang == "en" else "kablo oyunu, kablo çözme, telefon santrali, birinci şahıs bulmaca, düzenleme oyunu, rahatlatıcı oyun, internetsiz oyun, reklamsız oyun"),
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
  <meta name="theme-color" content="#f6efdc">
  <link rel="canonical" href="{canonical}">
  <link rel="alternate" hreflang="en" href="https://hyapps.app/untanglethecables/">
  <link rel="alternate" hreflang="tr" href="https://hyapps.app/untanglethecables/tr/">
  <link rel="alternate" hreflang="x-default" href="https://hyapps.app/untanglethecables/">{itunes}
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="HY Apps">
  <meta property="og:title" content="{e(t["title"])}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:image" content="https://hyapps.app/assets/og/untanglethecables-{lang}.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:url" content="{canonical}">
  <meta property="og:locale" content="{"en_US" if lang == "en" else "tr_TR"}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="alternate" type="application/rss+xml" title="HY Apps" href="{"/tr/feed.xml" if lang == "tr" else "/feed.xml"}">
  <link rel="icon" href="/untanglethecables/img/icon.png">
  <link rel="apple-touch-icon" href="/untanglethecables/img/icon.png">
  <link rel="stylesheet" href="/untanglethecables/untanglethecables.css">
  <script type="application/ld+json">{json.dumps(app_ld, ensure_ascii=False)}</script>
  <script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
  {ANALYTICS}
</head>
<body>
<header class="bar">
  <a class="brand" href="./"><img src="{i}icon.png" alt="" width="28" height="28">Untangle the Cables</a>
  <nav><a href="#features">{t["nav_features"]}</a><a href="#support">{t["nav_support"]}</a>
    <span class="lang"><a href="{en_href}" hreflang="en" lang="en"{en_on}>EN</a><a href="{tr_href}" hreflang="tr" lang="tr"{tr_on}>TR</a></span></nav>
</header>

<section class="hero">
  <img class="icon" src="{i}icon.png" alt="Untangle the Cables app icon" width="112" height="112">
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


write("untanglethecables/privacy.html", privacy())
write("untanglethecables/index.html", page(T["en"]))
write("untanglethecables/tr/index.html", page(T["tr"]))
