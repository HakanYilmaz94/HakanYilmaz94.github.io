#!/usr/bin/env python3
"""Pet Shop Boss: Store Tycoon pages on hyapps.app: landing pages (EN + TR, also the App Store support page) + privacy policy.

Run: python3 -I tools/build_petshopboss.py   (then build_press.py, build_guides.py and build_llms.py)
Until the app is on the App Store, LIVE is False: a "coming soon" badge instead of the store button, no Smart App Banner.
When Apple approves it: LIVE = True, rerun this, build_press.py, build_guides.py, build_llms.py, update llms.txt + the studio home pages
(remove "Coming soon/Yakında").
Pictures: petshopboss/img/icon.png and shot1.jpg (a gameplay frame; replace with App Store screenshots when they exist).
Do not state ad frequency or prices here (they change); the privacy policy describes the ads.
"""
import html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANALYTICS = ("<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' "
             "data-cf-beacon='{\"token\": \"89e9ceae59114244a972f60af4a20851\"}'></script><!-- End Cloudflare Web Analytics -->")
NAME = "Pet Shop Boss: Store Tycoon"
SHORT = "Pet Shop Boss"
MAIL = '<a href="mailto:hyapps@outlook.com?subject=Pet%20Shop%20Boss">hyapps@outlook.com</a>'
LIVE = True
APP_ID = "6846612245"
VERSION = "1.0.1"
# The iPad version (1.1) is not out yet. When it is on the App Store: IPAD = True, VERSION, then rerun this and
# build_guides.py, build_press.py, build_llms.py, and update llms.txt by hand.
IPAD = False
DEVICES = {"en": "iPhone and iPad" if IPAD else "iPhone", "tr": "iPhone ve iPad" if IPAD else "iPhone"}
IPAD_FAQ = {
    "en": "Yes. On iPad it runs full screen in portrait and landscape and in resizable windows." if IPAD else
          "It is built for iPhone. You can install the iPhone version on an iPad, where it runs at iPhone size; a version "
          "made for iPad is in the works.",
    "tr": "Evet. iPad'de dikey ve yatay tam ekran ya da boyutu değişen pencerede oynanır." if IPAD else
          "iPhone için yapıldı. iPhone sürümünü iPad'e kurabilirsin, iPhone boyutunda çalışır; iPad'e özel sürüm hazırlanıyor.",
}

SHOTS = {
    "en": [("dukkan", "Run your shop"), ("kasa", "Serve happy customers: scan, take payment, give change"), ("depo", "Build a warehouse"),
           ("personel", "Hire staff"), ("boya", "Decorate and paint"), ("seviye", "Level up and unlock licences")],
    "tr": [("dukkan", "Dükkânını yönet"), ("kasa", "Mutlu müşteriler: tara, ödemeyi al, para üstü ver"), ("depo", "Depo kur"),
           ("personel", "Eleman tut"), ("boya", "Dekore et ve boya"), ("seviye", "Seviye atla, ruhsat aç")],
}
SHOTS_H = {"en": "Screenshots", "tr": "Ekran görüntüleri"}

PRIVACY = {
    "en": dict(h="Privacy Policy", date=f"{NAME} · Effective December 14, 2026", sections=[
        (None, "Pet Shop Boss is a 3D pet-shop store game for iPhone. It needs no account. It shows optional rewarded ads and "
               "a few ads at quiet moments, offers optional in-app purchases, sends anonymous usage statistics and crash "
               "reports, and asks your permission before ads may track you. This page explains in plain words what the game "
               "stores, what is shared with whom, and why."),
        ("No account", "You do not need an account to play. We never ask for your name, e-mail address, contacts or precise "
         "location. Nothing we collect is linked to your name or Apple Account."),
        ("Stored on your device", "Your shop, progress, money, gems, cosmetics and settings are stored on your device. We "
         "cannot see them. Deleting the app deletes them (see also iCloud backup below)."),
        ("Tracking permission (App Tracking Transparency)", "When the game starts, after the consent form where it applies "
         "(see Ads), it shows Apple's \"Allow to track\" prompt once. If you allow it, Google AdMob may use your device's "
         "advertising identifier (IDFA) to show ads that are more relevant to you and to measure them. If you ask the app not "
         "to track, the IDFA is not shared and you may still see ads, just less personalized ones. The game works the same "
         "either way. You can change your answer at any time in iOS Settings → Privacy & Security → Tracking. We never use "
         "the IDFA ourselves."),
        ("Ads (Google AdMob)", "The game shows two kinds of ads: optional video ads that you choose to watch for a reward "
         "(for example double income, a doubled day or daily gems), and occasional full-screen ads at quiet moments, never in "
         "the first minutes of a session. Ads are served by Google AdMob. To show and measure ads, prevent fraud and comply "
         "with the law, Google receives technical data from your device: device and app information, an app-specific device "
         "identifier, your IP address (from which a coarse location such as your country is derived), ad interactions and "
         "diagnostic data, and the advertising identifier only if you allow tracking. In the European Economic Area and the "
         "UK the game first asks for your consent through Google's consent form, and ads load only if consent allows. See "
         "<a href=\"https://policies.google.com/technologies/partner-sites\">how Google uses information from apps that use "
         "its services</a> and <a href=\"https://policies.google.com/privacy\">Google's privacy policy</a>. Buying \"No "
         "Ads\" (or the Starter Pack, which includes it) stops the full-screen ads; the optional rewarded ads stay available "
         "for those who want the extra reward."),
        ("iCloud backup", "Your shop save is also kept in your own iCloud account through Apple's iCloud key-value storage, so "
         "it can come back on a new device and the more advanced copy is kept. We cannot see this data; you can remove it by "
         "turning off iCloud for Pet Shop Boss in iOS Settings."),
        ("In-app purchases", "Purchases (No Ads, Starter Pack, gem packs and cash packs) are handled entirely by Apple through "
         "the App Store. We never see your payment details; the game only learns which item was bought so it can deliver it. "
         "\"Restore purchases\" brings back permanent items such as No Ads."),
        ("Anonymous usage statistics and crash reports (Firebase)", "Copies installed from the App Store send anonymous events "
         "to Google Analytics for Firebase, for example a level reached, a day finished, a building bought, a setting changed "
         "or a screen opened, and crash reports to Firebase Crashlytics. They carry a random app-instance identifier and basic "
         "device information (model, iOS version, country). We use them only to make the game better and more stable. They "
         "contain no name, e-mail, precise location or advertising identifier, are not linked to you and are not used for "
         "advertising. Google processes them under the <a href=\"https://firebase.google.com/support/privacy\">Firebase privacy "
         "terms</a>. Builds that did not come from the App Store send nothing."),
        ("Game Center", "Game Center is optional. If you are signed in, the game sends your highest level, the number of days "
         "you have run your shop and the money you have earned to Game Center leaderboards, which Apple runs, and shows your "
         "place among all players. Your Game Center nickname is shown to other players there. You can manage this in the "
         "Settings app."),
        ("Ratings", "Now and then the game may ask whether you would like to rate it, using Apple's own rating prompt. Apple "
         "decides whether it appears and handles your answer; we receive nothing."),
        ("Notifications", "If you allow notifications, the game schedules a local reminder in the evening for the next few "
         "days on your device (for example that the shelves need restocking). It is created on your phone; no server and no "
         "push service is involved. You can turn it off in the game's Settings or in iOS Settings."),
        ("This website", "hyapps.app uses Cloudflare Web Analytics, which counts visits without cookies and without identifying you."),
        ("Children", "Pet Shop Boss is not directed at children under 13. It has no chat and no way to share personal "
         "information with other players. Purchases follow Apple's Ask to Buy and Screen Time limits."),
        ("Your choices", "Change your ad consent where the consent form offers it, the tracking permission in iOS Settings → "
         "Privacy & Security → Tracking, turn off reminders, iCloud and Game Center in iOS Settings, and delete the game data "
         "by deleting the app."),
        ("Changes and contact", "If a future version changes any of this, this page will say so first, with a new date. "
         "Questions: " + MAIL + "."),
    ]),
    "tr": dict(h="Gizlilik Politikası", date=f"{NAME} · Yürürlük: 14 Aralık 2026", sections=[
        (None, "Pet Shop Boss, iPhone için 3D bir evcil hayvan dükkânı oyunudur. Hesap gerektirmez. İsteğe bağlı ödüllü "
               "reklamlar ve sakin anlarda birkaç reklam gösterir, isteğe bağlı uygulama içi satın alma sunar, anonim kullanım "
               "istatistikleri ve çökme raporları gönderir ve reklamların seni izleyebilmesi için önce iznini ister. Bu sayfa "
               "oyunun neyi sakladığını, neyin kiminle ve neden paylaşıldığını sade bir dille anlatır."),
        ("Hesap yok", "Oynamak için hesap gerekmez. Adını, e-posta adresini, kişilerini ya da kesin konumunu hiçbir zaman "
         "istemeyiz. Topladığımız hiçbir şey adına ya da Apple Hesabına bağlanmaz."),
        ("Cihazında saklananlar", "Dükkânın, ilerlemen, paran, elmasların, kozmetik eşyaların ve ayarların cihazında saklanır. "
         "Bunları göremeyiz. Uygulamayı silmek onları siler (aşağıdaki iCloud yedeğine de bak)."),
        ("İzleme izni (App Tracking Transparency)", "Oyun açılırken, geçerli olduğu yerlerde onay formundan sonra (bkz. "
         "Reklamlar), Apple'ın \"İzlemeye izin ver\" penceresini bir kez gösterir. İzin verirsen Google AdMob, sana daha ilgili "
         "reklamlar göstermek ve onları ölçmek için cihazının reklam kimliğini (IDFA) kullanabilir. Uygulamadan izlememesini "
         "istersen IDFA paylaşılmaz; yine reklam görebilirsin, yalnız daha az kişiselleştirilmiş olur. Oyun iki durumda da aynı "
         "çalışır. Cevabını istediğin zaman iOS Ayarlar → Gizlilik ve Güvenlik → İzleme'den değiştirebilirsin. IDFA'yı "
         "kendimiz hiç kullanmayız."),
        ("Reklamlar (Google AdMob)", "Oyun iki tür reklam gösterir: bir ödül için izlemeyi kendin seçtiğin isteğe bağlı video "
         "reklamlar (örneğin iki kat kazanç, ikiye katlanan gün ya da günlük elmaslar) ve sakin anlarda ara sıra tam ekran "
         "reklamlar; oturumun ilk dakikalarında asla. Reklamları Google AdMob sunar. Reklamı göstermek, ölçmek, sahtekârlığı "
         "önlemek ve yasalara uymak için Google cihazından teknik veriler alır: cihaz ve uygulama bilgileri, uygulamaya özel "
         "bir cihaz kimliği, IP adresin (buradan ülke gibi kaba bir konum çıkarılır), reklam etkileşimleri ve tanılama "
         "verileri; reklam kimliğini yalnız izlemeye izin verirsen. Avrupa Ekonomik Alanı ve Birleşik Krallık'ta oyun önce "
         "Google'ın onay formuyla iznini ister; izin vermezsen reklam yüklenmez. Ayrıntı: "
         "<a href=\"https://policies.google.com/technologies/partner-sites?hl=tr\">Google, hizmetlerini kullanan "
         "uygulamalardaki bilgileri nasıl kullanır</a> ve <a href=\"https://policies.google.com/privacy?hl=tr\">Google gizlilik "
         "politikası</a>. \"Reklamsız\" (ya da onu içeren Başlangıç Paketi) alınınca tam ekran reklamlar durur; ek ödül "
         "isteyenler için isteğe bağlı ödüllü reklamlar açık kalır."),
        ("iCloud yedeği", "Dükkân kaydın ayrıca Apple'ın iCloud anahtar-değer depolaması ile kendi iCloud hesabında tutulur; "
         "böylece yeni cihazda geri gelebilir ve daha ileri oynanmış kopya korunur. Bu veriyi biz göremeyiz; iOS Ayarlar'da "
         "Pet Shop Boss için iCloud'u kapatarak kaldırabilirsin."),
        ("Uygulama içi satın almalar", "Satın almaları (Reklamsız, Başlangıç Paketi, elmas ve para paketleri) tamamen Apple, App "
         "Store üzerinden yürütür. Ödeme bilgilerini hiçbir zaman görmeyiz; oyun yalnız hangi ürünün alındığını öğrenir ve onu "
         "verir. \"Satın alımları geri yükle\" Reklamsız gibi kalıcı ürünleri geri getirir."),
        ("Anonim kullanım istatistikleri ve çökme raporları (Firebase)", "App Store'dan kurulan kopyalar Google Analytics for "
         "Firebase'e anonim olaylar gönderir; örneğin ulaşılan seviye, biten gün, alınan bina, değişen ayar ya da açılan ekran; "
         "ayrıca Firebase Crashlytics'e çökme raporları. Bunlar rastgele bir uygulama örneği kimliği ve temel cihaz bilgisi "
         "(model, iOS sürümü, ülke) taşır. Yalnız oyunu iyileştirmek ve daha kararlı yapmak için kullanırız. Ad, e-posta, kesin "
         "konum ya da reklam kimliği içermez, sana bağlanmaz, reklam için kullanılmaz. Google bunları <a "
         "href=\"https://firebase.google.com/support/privacy\">Firebase gizlilik koşulları</a> kapsamında işler. App Store "
         "dışı derlemeler hiçbir şey göndermez."),
        ("Game Center", "Game Center isteğe bağlıdır. Giriş yaptıysan oyun en yüksek seviyeni, dükkânı kaç gündür "
         "çalıştırdığını ve kazandığın parayı Apple'ın işlettiği Game Center sıralamalarına gönderir ve tüm oyuncular arasındaki "
         "yerini gösterir. Orada Game Center takma adın diğer oyunculara görünür. Bunu Ayarlar uygulamasından yönetebilirsin."),
        ("Puanlama", "Oyun ara sıra Apple'ın kendi puanlama penceresiyle oyunu puanlamak isteyip istemediğini sorabilir. Pencerenin "
         "görünüp görünmeyeceğine ve cevabına Apple karar verir; bize hiçbir şey ulaşmaz."),
        ("Bildirimler", "Bildirime izin verirsen oyun cihazında önümüzdeki birkaç gün için akşam bir yerel hatırlatma kurar "
         "(örneğin rafların doldurulması gerektiği). Telefonunda oluşturulur; sunucu ya da push servisi kullanılmaz. Oyunun "
         "Ayarlar'ından ya da iOS Ayarlar'dan kapatabilirsin."),
        ("Bu web sitesi", "hyapps.app, ziyaretleri çerezsiz ve seni tanımadan sayan Cloudflare Web Analytics kullanır."),
        ("Çocuklar", "Pet Shop Boss 13 yaş altı çocuklara yönelik değildir. Sohbet ya da diğer oyuncularla kişisel bilgi "
         "paylaşma yolu yoktur. Satın almalar Apple'ın Satın Alma İzni ve Ekran Süresi sınırlarına tabidir."),
        ("Seçimlerin", "Reklam iznini onay formunun sunduğu yerlerde, izleme iznini iOS Ayarlar → Gizlilik ve Güvenlik → "
         "İzleme'den değiştirebilir, hatırlatmaları, iCloud'u ve Game Center'ı iOS Ayarlar'dan kapatabilir, oyun verilerini "
         "uygulamayı silerek silebilirsin."),
        ("Değişiklikler ve iletişim", "İleriki bir sürüm bunlardan birini değiştirirse bu sayfa önce bunu yeni tarihle yazar. "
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
  <title>Pet Shop Boss Privacy Policy · Gizlilik Politikası</title>
  <meta name="description" content="Pet Shop Boss privacy policy: no account; Google AdMob ads with consent and Apple's tracking prompt, anonymous Firebase statistics, iCloud save, Game Center.">
  <link rel="canonical" href="https://hyapps.app/petshopboss/privacy.html">
  <link rel="icon" href="/petshopboss/img/icon.png">
  <link rel="stylesheet" href="/petshopboss/petshopboss.css">
  {ANALYTICS}
</head>
<body class="policy">
<main>
  <nav class="crumbs"><a href="/">HY Apps</a> · <a href="./">Pet Shop Boss</a> · <a href="./#support">Support</a> · <a href="#tr">Türkçe</a></nav>
  {"".join(body)}
</main>
</body>
</html>
'''


T = {
    "en": dict(
        lang="en", path="/petshopboss/", img="img/", other_href="tr/", other_label="Türkçe", privacy_href="privacy.html",
        store=f"https://apps.apple.com/app/apple-store/id{APP_ID}?pt=129592179&ct=web&mt=8",
        title="Pet Shop Boss: Store Tycoon, a 3D Pet Shop Game for iPhone",
        desc="Pet Shop Boss: run your own pet shop in 3D. Carry boxes, stock shelves, set prices, work the checkout, hire staff and expand.",
        eyebrow="A pet shop store tycoon for iPhone",
        h1="Run the shop. <em>Be the boss.</em>",
        lead="Carry the delivery boxes, stock the shelves, set your prices and ring up every customer. Then hire a team, "
             "build a warehouse and an upper floor, and make the shop yours.",
        soon="Coming soon to the App Store", cta="Download on the App Store",
        note="iPhone and iPad · plays offline" if IPAD else "iPhone · portrait · plays offline",
        nav_features="Features", nav_support="Support",
        pic_alt="A pet shop floor with a shelf bay to unlock, a cat and the owner carrying a delivery box", pic_cap="From the game",
        features=[
            ("📦", "Hands-on shop work", "Order stock, carry the boxes from the delivery area, shelve the items one by one and "
             "keep the shelves full."),
            ("🏷️", "Set your own prices", "Charge more and customers may walk away; charge less and you sell faster. Find the "
             "price that works against the market."),
            ("🧾", "A real checkout", "Scan the items, take card or cash and give the right change. Quick service keeps the "
             "queue moving."),
            ("🧑‍🤝‍🧑", "Hire and expand", "Hire cashiers, shelf stockers and porters. Add a warehouse, a car park, an escalator "
             "and an upper floor."),
            ("🎨", "Decorate and paint", "Place furniture, posters and planters, and paint the shop in your own colours."),
            ("💎", "Gems and cosmetics", "Spend gems on outfits, pets and neon signs for your shop. Optional purchases never "
             "block the way."),
            ("🏆", "Leaderboards and iCloud", "Compare your level, days run and money earned on Game Center, and keep your "
             "shop safe in iCloud."),
            ("📴", "Plays offline", "No account and no connection needed to run the shop. Progress happens while you play."),
        ],
        day_kicker="A day in the shop", day_h="From a tiny stand to a busy store.",
        steps=[("Stock", "Order boxes, carry them in and fill the shelves."),
               ("Price", "Pick a price for each product; customers decide if it is fair."),
               ("Serve", "Customers queue at the checkout: scan, take payment, give change."),
               ("Grow", "Level up, unlock licences, hire staff and expand the building.")],
        guides_h="Guides", guides=[("Pet Shop Boss FAQ", "/petshopboss/faq/"), ("Beginner's guide: 10 tips", "/petshopboss/beginners-guide/"), ("All 70 products and their levels", "/petshopboss/products-and-unlock-levels/"), ("Prices, staff and what unlocks when", "/petshopboss/prices-staff-and-unlocks/"),
                                   ("Shop simulator games: how to choose", "/petshopboss/best-shop-simulator-games-iphone/"),
                                   ("A cashier game for iPhone", "/petshopboss/cashier-game-iphone/"), ("Pet shop games for iPhone", "/petshopboss/pet-shop-games-iphone/"),
                                   ("A supermarket simulator alternative", "/petshopboss/supermarket-simulator-alternative-iphone/"),
                                   ("Offline tycoon games", "/petshopboss/offline-tycoon-games-iphone/")],
        support_h="Support",
        contact="A bug, an idea or a question? Write to us at {mail}. Please include your device model and iOS version. We read every message.",
        faq=[
            ("Where can I get it?", "Pet Shop Boss: Store Tycoon is on the App Store for iPhone (iOS 18 or later)."),
            ("Is it free?", "It is free to play. Optional rewarded video ads give bonuses, and a few full-screen ads "
             "appear at quiet moments. Optional purchases (No Ads, a Starter Pack, gems and cash packs) remove ads or speed "
             "things up; you never have to pay to play."),
            ("Does it work offline?", "Yes. You do not need an account or a connection to run your shop. Ads, Game Center and "
             "iCloud need a connection."),
            ("Does the shop earn while the app is closed?", "No. Your shop runs while you play it; nothing is lost or earned "
             "while the app is closed."),
            ("Will my shop move to a new device?", "Yes. The save is also kept in your own iCloud and comes back when you sign "
             "in with the same Apple Account."),
            ("Does it work on iPad?", IPAD_FAQ["en"]),
            ("What data does it collect?", "No account and no personal details. Optional ads can use Apple's tracking "
             "permission, and anonymous statistics and crash reports help us fix problems. Everything is in the "
             "<a href=\"privacy.html\">privacy policy</a>."),
            ("Is it suitable for children?", "It has no chat and no violence. It is not directed at children under 13, and "
             "purchases follow Apple's Ask to Buy and Screen Time limits."),
        ],
        made="Made with care by an independent developer.", footer_privacy="Privacy policy",
    ),
    "tr": dict(
        lang="tr", path="/petshopboss/tr/", img="../img/", other_href="../", other_label="English", privacy_href="../privacy.html#tr",
        store=f"https://apps.apple.com/tr/app/apple-store/id{APP_ID}?pt=129592179&ct=web&mt=8",
        title="Pet Shop Boss: Store Tycoon, iPhone için 3D Evcil Hayvan Dükkânı Oyunu",
        desc="Pet Shop Boss: kendi evcil hayvan dükkânını 3D olarak yönet. Koli taşı, raf diz, fiyat belirle, kasada çalış, eleman al ve büyüt.",
        eyebrow="iPhone için evcil hayvan dükkânı oyunu",
        h1="Dükkânı yönet. <em>Patron sen ol.</em>",
        lead="Teslimat kolilerini taşı, rafları diz, fiyatları belirle ve her müşteriyi kasada karşıla. Sonra ekip kur, "
             "depo ve üst kat yap, dükkânı kendine göre şekillendir.",
        soon="Yakında App Store'da", cta="App Store'dan indir",
        note="iPhone ve iPad · internetsiz oynanır" if IPAD else "iPhone · dikey · internetsiz oynanır",
        nav_features="Özellikler", nav_support="Destek",
        pic_alt="Açılmayı bekleyen bir raf bölmesi, bir kedi ve koli taşıyan dükkân sahibi olan evcil hayvan dükkânı zemini", pic_cap="Oyundan",
        features=[
            ("📦", "Elle yapılan dükkân işi", "Stok sipariş et, kolileri teslimat alanından taşı, ürünleri tek tek diz ve rafları dolu tut."),
            ("🏷️", "Kendi fiyatını belirle", "Pahalıya satarsan müşteri vazgeçebilir, ucuza satarsan daha hızlı satarsın. "
             "Piyasaya göre işleyen fiyatı bul."),
            ("🧾", "Gerçek bir kasa", "Ürünleri tara, kart ya da nakit al, para üstünü doğru ver. Hızlı hizmet kuyruğu akıtır."),
            ("🧑‍🤝‍🧑", "Eleman al, büyüt", "Kasiyer, raf görevlisi ve taşıyıcı işe al. Depo, otopark, yürüyen merdiven ve üst kat ekle."),
            ("🎨", "Dekore et ve boya", "Mobilya, poster ve çiçeklik yerleştir, dükkânı kendi renklerine boya."),
            ("💎", "Elmas ve kozmetik", "Elmasları kıyafet, evcil hayvan ve neon tabela için harca. İsteğe bağlı satın almalar "
             "yolu hiç kapatmaz."),
            ("🏆", "Sıralamalar ve iCloud", "Seviyeni, çalıştırdığın günleri ve kazandığın parayı Game Center'da karşılaştır; dükkânını iCloud'da güvende tut."),
            ("📴", "İnternetsiz oynanır", "Dükkânı yönetmek için hesap ya da bağlantı gerekmez. İlerleme oynarken olur."),
        ],
        day_kicker="Dükkânda bir gün", day_h="Küçük bir tezgâhtan işlek bir mağazaya.",
        steps=[("Stokla", "Koli sipariş et, içeri taşı, rafları doldur."),
               ("Fiyatla", "Her ürüne bir fiyat seç; adil olup olmadığına müşteri karar verir."),
               ("Karşıla", "Müşteriler kasada sıraya girer: tara, ödemeyi al, para üstü ver."),
               ("Büyü", "Seviye atla, ruhsat aç, eleman al, binayı genişlet.")],
        guides_h="Rehberler", guides=[("Pet Shop Boss SSS", "/petshopboss/tr/sss/"), ("Başlangıç rehberi: 10 ipucu", "/petshopboss/tr/baslangic-rehberi/"), ("70 ürünün listesi ve seviyeleri", "/petshopboss/tr/urunler-ve-seviyeler/"), ("Fiyat, eleman ve seviye rehberi", "/petshopboss/tr/fiyat-eleman-ve-seviye-rehberi/"),
                                      ("Dükkân simülasyonu oyunları: nasıl seçilir", "/petshopboss/tr/en-iyi-market-simulasyonu-oyunlari/"),
                                      ("iPhone kasiyer oyunu", "/petshopboss/tr/kasiyer-oyunu-iphone/"), ("Evcil hayvan dükkânı oyunları", "/petshopboss/tr/evcil-hayvan-dukkani-oyunlari/"),
                                      ("Market simülatörü alternatifi", "/petshopboss/tr/market-simulatoru-alternatifi-iphone/"),
                                      ("İnternetsiz tycoon oyunları", "/petshopboss/tr/internetsiz-tycoon-oyunlari-iphone/")],
        support_h="Destek",
        contact="Bir hata, bir fikir ya da bir soru mu var? {mail} adresine yaz. Lütfen cihaz modelini ve iOS sürümünü de ekle. Her mesajı okuyoruz.",
        faq=[
            ("Nereden indiririm?", "Pet Shop Boss: Store Tycoon iPhone için App Store'da (iOS 18 ve sonrası)."),
            ("Ücretsiz mi?", "Ücretsiz oynanır. İsteğe bağlı ödüllü video reklamlar bonus verir, sakin anlarda birkaç tam ekran "
             "reklam görünür. İsteğe bağlı satın almalar (Reklamsız, Başlangıç Paketi, elmas ve para paketleri) reklamları "
             "kaldırır ya da işleri hızlandırır; oynamak için hiçbir zaman ödeme yapman gerekmez."),
            ("İnternetsiz oynanır mı?", "Evet. Dükkânı yönetmek için hesap ya da bağlantı gerekmez. Reklamlar, Game Center ve "
             "iCloud bağlantı ister."),
            ("Uygulama kapalıyken dükkân kazanır mı?", "Hayır. Dükkân sen oynarken işler; uygulama kapalıyken ne kaybedersin "
             "ne kazanırsın."),
            ("Dükkânım yeni cihaza geçer mi?", "Evet. Kayıt ayrıca kendi iCloud'unda tutulur; aynı Apple Hesabı ile giriş "
             "yapınca geri gelir."),
            ("iPad'de çalışır mı?", IPAD_FAQ["tr"]),
            ("Hangi verileri topluyor?", "Hesap ve kişisel bilgi yok. İsteğe bağlı reklamlar Apple'ın izleme iznini "
             "kullanabilir; anonim istatistikler ve çökme raporları sorunları düzeltmemize yardım eder. Hepsi "
             "<a href=\"../privacy.html#tr\">gizlilik politikasında</a>."),
            ("Çocuklar için uygun mu?", "Sohbet ve şiddet yok. 13 yaş altı çocuklara yönelik değildir; satın almalar Apple'ın "
             "Satın Alma İzni ve Ekran Süresi sınırlarına tabidir."),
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
    plain = lambda a: html.unescape(__import__("re").sub(r"<[^>]+>", "", a))
    canonical = f"https://hyapps.app{t['path']}"
    desc = meta_desc(t["desc"])
    app_ld = {
        "@context": "https://schema.org", "@type": ["VideoGame", "MobileApplication"], "name": NAME,
        "alternateName": [SHORT], "operatingSystem": "iOS 18 or later",
        "applicationCategory": "GameApplication", "applicationSubCategory": "Simulation", "genre": ["Simulation", "Casual", "Arcade"],
        "description": t["desc"], "url": canonical, "inLanguage": lang, "availableLanguage": ["en", "tr", "de", "fr", "es", "it", "pt-BR", "ru", "ja", "ko", "zh-Hans", "zh-Hant", "nl", "sv", "da", "nb", "fi", "pl", "id", "th", "vi", "ar", "he"], "softwareVersion": VERSION,
        "image": "https://hyapps.app/petshopboss/img/icon.png",
        "screenshot": [f"https://hyapps.app/petshopboss/img/{lang}-shot-{n}.jpg" for n, _ in SHOTS[lang]],
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "gamePlatform": ["iPhone", "iPad"] if IPAD else ["iPhone"], "playMode": "SinglePlayer", "numberOfPlayers": {"@type": "QuantitativeValue", "value": 1},
        "keywords": ("pet shop game, store tycoon, shop simulator, cashier game, arcade tycoon, offline game"
                     if lang == "en" else "evcil hayvan dükkânı oyunu, mağaza yönetim oyunu, kasiyer oyunu, simülasyon, internetsiz oyun"),
        "featureList": [f"{f[1]}: {f[2]}" for f in t["features"]],
        "author": {"@type": "Organization", "name": "HY Apps", "url": "https://hyapps.app/"},
        "publisher": {"@type": "Organization", "name": "HY Apps", "url": "https://hyapps.app/", "email": "hyapps@outlook.com"},
    }
    if LIVE:
        app_ld["installUrl"] = t["store"]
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
  <meta name="theme-color" content="#fff3df">
  <link rel="canonical" href="{canonical}">
  <link rel="alternate" hreflang="en" href="https://hyapps.app/petshopboss/">
  <link rel="alternate" hreflang="tr" href="https://hyapps.app/petshopboss/tr/">
  <link rel="alternate" hreflang="x-default" href="https://hyapps.app/petshopboss/">{itunes}
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="HY Apps">
  <meta property="og:title" content="{e(t["title"])}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:image" content="https://hyapps.app/assets/og/petshopboss-{lang}.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:url" content="{canonical}">
  <meta property="og:locale" content="{"en_US" if lang == "en" else "tr_TR"}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="alternate" type="application/rss+xml" title="HY Apps" href="{"/tr/feed.xml" if lang == "tr" else "/feed.xml"}">
  <link rel="icon" href="/petshopboss/img/icon.png">
  <link rel="apple-touch-icon" href="/petshopboss/img/icon.png">
  <link rel="stylesheet" href="/petshopboss/petshopboss.css">
  <script type="application/ld+json">{json.dumps(app_ld, ensure_ascii=False)}</script>
  <script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
  {ANALYTICS}
</head>
<body>
<header class="bar">
  <a class="brand" href="./"><img src="{i}icon.png" alt="" width="28" height="28">Pet Shop Boss</a>
  <nav><a href="#features">{t["nav_features"]}</a><a href="#support">{t["nav_support"]}</a>
    <span class="lang"><a href="{en_href}" hreflang="en" lang="en"{en_on}>EN</a><a href="{tr_href}" hreflang="tr" lang="tr"{tr_on}>TR</a></span></nav>
</header>

<section class="hero">
  <img class="icon" src="{i}icon.png" alt="Pet Shop Boss app icon" width="112" height="112">
  <p class="eyebrow">{e(t["eyebrow"])}</p>
  <h1>{t["h1"]}</h1>
  <p class="lead">{e(t["lead"])}</p>
  {store_button(t)}
  <p class="note">{e(t["note"])}</p>
  <figure class="hero-pic"><img class="shop-shot" src="{i}shot1.jpg" alt="{e(t["pic_alt"])}" width="368" height="800"><figcaption>{e(t["pic_cap"])}</figcaption></figure>
</section>

<main>
  <section class="features" id="features">{feats}</section>

  <section>
    <p class="kicker">{e(t["day_kicker"])}</p>
    <h2>{e(t["day_h"])}</h2>
    <div class="twists">{steps}</div>
  </section>

  <section class="shots" id="shots">
    <h2>{e(SHOTS_H[lang])}</h2>
    <div class="cards shots-grid">{"".join(f'<figure><img src="{i}{lang}-shot-{n}.jpg" alt="Pet Shop Boss: {e(c)}" width="460" height="1000" loading="lazy"><figcaption>{e(c)}</figcaption></figure>' for n, c in SHOTS[lang])}</div>
  </section>

  <section class="support" id="guides">
    <h2>{e(t["guides_h"])}</h2>
    <div class="guides-links">{"".join(f'<a href="{h}">{e(l)} →</a>' for l, h in t["guides"])}</div>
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


if __name__ == "__main__":
    write("petshopboss/privacy.html", privacy())
    write("petshopboss/index.html", page(T["en"]))
    write("petshopboss/tr/index.html", page(T["tr"]))
