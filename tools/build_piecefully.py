#!/usr/bin/env python3
"""Piecefully pages on hyapps.app: landing pages (EN + TR, also the App Store support page) + privacy policy.

Run: python3 -I tools/build_piecefully.py   (then build_guides.py and build_llms.py)
Until the app is on the App Store, LIVE is False: a "coming soon" badge instead of the store button, no Smart App Banner.
When Apple approves it: LIVE = True, rerun this, build_guides.py, build_llms.py, update llms.txt + the studio home pages.
Pictures: piecefully/img/<lang>-<shot>.jpg (App Store screenshots, 600 px) and chapter1-8.jpg (the chapter pictures).
Do not state ad frequency or prices here (they change); the privacy policy describes the ads.
"""
import html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANALYTICS = ("<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' "
             "data-cf-beacon='{\"token\": \"89e9ceae59114244a972f60af4a20851\"}'></script><!-- End Cloudflare Web Analytics -->")
NAME = "Jigsaw Puzzle Art: Piecefully"
MAIL = '<a href="mailto:hyapps@outlook.com?subject=Piecefully">hyapps@outlook.com</a>'
LIVE = False
APP_ID = "6840491994"

PRIVACY = {
    "en": dict(h="Privacy Policy", date=f"{NAME} · Effective November 29, 2026", sections=[
        (None, "Piecefully is a jigsaw puzzle game with realistic pictures. It needs no account. It shows ads, may "
               "offer optional in-app purchases, sends anonymous usage statistics, and asks your permission before ads may "
               "track you. This page explains in plain words what the game stores, what is shared with whom, and why."),
        ("No account", "You do not need an account to play. We never ask for your name, e-mail address, contacts or precise "
         "location. Nothing we collect is linked to your name or Apple Account."),
        ("Stored on your device", "Your progress, coins, boosters and settings are stored only on your device. We cannot see "
         "them. Deleting the app deletes them."),
        ("Tracking permission (App Tracking Transparency)", "After your first finished puzzle, before ads start, the game shows "
         "Apple's \"Allow to track\" prompt once. If you allow it, Google AdMob may use your device's advertising identifier "
         "(IDFA) to show ads that are more relevant to you and to measure them. If you ask the app not to track, the IDFA is "
         "not shared and you still see ads, just less personalized ones. The game works the same either way. You can change "
         "your answer at any time in iOS Settings → Privacy & Security → Tracking. We never use the IDFA ourselves."),
        ("Ads (Google AdMob)", "The game shows a banner below the puzzle, occasional full-screen ads between levels (never in "
         "the middle of a puzzle and not in the first levels) and optional rewarded video ads that you choose to watch for "
         "extra time, a booster, lives or coins. Ads are served by Google AdMob. To show and measure ads, prevent fraud and "
         "comply with the law, Google receives technical data from your device: device and app information, an app-specific "
         "device identifier, your IP address (from which a coarse location such as your country is derived), ad interactions "
         "and diagnostic data, and the advertising identifier only if you allow tracking. Ads are limited to content suitable "
         "for all ages. In the European Economic Area, the UK and Switzerland the game first asks for your consent through "
         "Google's consent form (with our list of ad partners), and you can change your choice at any time in the game's "
         "Settings → Ad privacy choices. See <a href=\"https://policies.google.com/technologies/partner-sites\">how Google "
         "uses information from apps that use its services</a> and <a href=\"https://policies.google.com/privacy\">Google's "
         "privacy policy</a>. Buying \"Remove ads\" stops the banner and between-level ads; rewarded ads stay optional."),
        ("iCloud backup", "Your game progress (finished levels, coins, boosters and statistics) is saved in your own iCloud "
         "account through Apple's iCloud key-value storage, so it comes back on a new device. We cannot see this data; you "
         "can remove it by turning off iCloud for Piecefully in iOS Settings."),
        ("In-app purchases", "Any purchases are handled entirely by Apple through the App Store. We never see your payment "
         "details; the game only learns which item was bought so it can deliver it. \"Restore purchases\" brings back "
         "permanent items."),
        ("Anonymous usage statistics (Firebase)", "Copies installed from the App Store send anonymous events to Google Analytics "
         "for Firebase, for example a level started, finished or failed, a booster used, a setting changed or a screen opened, "
         "with a random app-instance identifier and basic device information (model, iOS version, country). We use them only "
         "to make the game better (for example to see which levels are too hard). They contain no name, e-mail, precise "
         "location or advertising identifier, are not linked to you and are not used for advertising. Google processes them "
         "under the <a href=\"https://firebase.google.com/support/privacy\">Firebase privacy terms</a>."),
        ("Game Center", "Game Center is optional. If you are signed in, the game sends your number of finished levels, pieces "
         "placed and best combo to Game Center leaderboards, which Apple runs. Your Game Center nickname is shown to other "
         "players there. You can manage this in the Settings app."),
        ("Notifications", "If you allow notifications, the game schedules one local reminder a day on your device (\"pick up "
         "where you left off\"). It is created on your phone; no server and no push service is involved. You can turn it off "
         "in the game's Settings or in iOS Settings."),
        ("This website", "hyapps.app uses Cloudflare Web Analytics, which counts visits without cookies and without identifying you."),
        ("Children", "Piecefully is suitable for all ages but is not directed at children under 13. It has no chat and no way "
         "to share personal information with other players. Ads are restricted to content suitable for everyone."),
        ("Your choices", "Change your ad consent in the game's Settings, the tracking permission in iOS Settings → Privacy & "
         "Security → Tracking, turn off reminders and Game Center, and delete all game data by deleting the app."),
        ("Changes and contact", "If a future version changes any of this, this page will say so first, with a new date. "
         "Questions: " + MAIL + "."),
    ]),
    "tr": dict(h="Gizlilik Politikası", date=f"{NAME} · Yürürlük: 29 Kasım 2026", sections=[
        (None, "Piecefully, gerçekçi resimlerden oluşan bir yapboz oyunudur. Hesap gerektirmez. Reklam "
               "gösterir, isteğe bağlı uygulama içi satın alma sunabilir, anonim kullanım istatistikleri gönderir ve reklamların "
               "seni izleyebilmesi için önce iznini ister. Bu sayfa oyunun neyi sakladığını, neyin kiminle ve neden "
               "paylaşıldığını sade bir dille anlatır."),
        ("Hesap yok", "Oynamak için hesap gerekmez. Adını, e-posta adresini, kişilerini ya da kesin konumunu hiçbir zaman "
         "istemeyiz. Topladığımız hiçbir şey adına ya da Apple Hesabına bağlanmaz."),
        ("Cihazında saklananlar", "İlerlemen, puanların, güçlendiricilerin ve ayarların yalnız cihazında saklanır. Bunları "
         "göremeyiz. Uygulamayı silmek onları siler."),
        ("İzleme izni (App Tracking Transparency)", "İlk yapbozunu bitirdikten sonra, reklamlar başlamadan önce oyun Apple'ın "
         "\"İzlemeye izin ver\" penceresini bir kez gösterir. İzin verirsen Google AdMob, sana daha ilgili reklamlar göstermek "
         "ve onları ölçmek için cihazının reklam kimliğini (IDFA) kullanabilir. Uygulamadan izlememesini istersen IDFA "
         "paylaşılmaz; reklam yine görürsün, yalnız daha az kişiselleştirilmiş olur. Oyun iki durumda da aynı çalışır. "
         "Cevabını istediğin zaman iOS Ayarlar → Gizlilik ve Güvenlik → İzleme'den değiştirebilirsin. IDFA'yı kendimiz hiç kullanmayız."),
        ("Reklamlar (Google AdMob)", "Oyun yapbozun altında bir banner, seviyeler arasında ara sıra tam ekran reklam (yapbozun "
         "ortasında ve ilk seviyelerde asla) ve ek süre, güçlendirici, can ya da puan için izlemeyi kendin seçtiğin ödüllü video "
         "reklamlar gösterir. Reklamları Google AdMob sunar. Reklamı göstermek, ölçmek, sahtekârlığı önlemek ve yasalara uymak "
         "için Google cihazından teknik veriler alır: cihaz ve uygulama bilgileri, uygulamaya özel bir cihaz kimliği, IP adresin "
         "(buradan ülke gibi kaba bir konum çıkarılır), reklam etkileşimleri ve tanılama verileri; reklam kimliğini yalnız "
         "izlemeye izin verirsen. Reklamlar her yaşa uygun içerikle sınırlıdır. Avrupa Ekonomik Alanı, Birleşik Krallık ve "
         "İsviçre'de oyun önce Google'ın onay formuyla (reklam ortaklarımızın listesiyle) iznini ister; seçimini istediğin "
         "zaman oyunun Ayarlar → Reklam gizlilik seçenekleri bölümünden değiştirebilirsin. Ayrıntı: "
         "<a href=\"https://policies.google.com/technologies/partner-sites?hl=tr\">Google, hizmetlerini kullanan uygulamalardaki "
         "bilgileri nasıl kullanır</a> ve <a href=\"https://policies.google.com/privacy?hl=tr\">Google gizlilik politikası</a>. "
         "\"Reklamları kaldır\" alınınca banner ve seviye arası reklamlar durur; ödüllü reklamlar isteğe bağlı kalır."),
        ("iCloud yedeği", "Oyun ilerlemen (biten seviyeler, puanlar, güçlendiriciler ve istatistikler) Apple'ın iCloud anahtar-değer "
         "depolaması ile kendi iCloud hesabına kaydedilir; böylece yeni cihazda geri gelir. Bu veriyi biz göremeyiz; iOS "
         "Ayarlar'da Piecefully için iCloud'u kapatarak kaldırabilirsin."),
        ("Uygulama içi satın almalar", "Satın almaları tamamen Apple, App Store üzerinden yürütür. Ödeme bilgilerini hiçbir zaman "
         "görmeyiz; oyun yalnız hangi ürünün alındığını öğrenir ve onu verir. \"Satın alımları geri yükle\" kalıcı ürünleri geri getirir."),
        ("Anonim kullanım istatistikleri (Firebase)", "App Store'dan kurulan kopyalar Google Analytics for Firebase'e anonim "
         "olaylar gönderir; örneğin bir seviye başladı, bitti ya da süre doldu, güçlendirici kullanıldı, ayar değişti, bir ekran "
         "açıldı. Bunlar rastgele bir uygulama örneği kimliği ve temel cihaz bilgisi (model, iOS sürümü, ülke) taşır. Yalnız oyunu "
         "iyileştirmek için kullanırız (ör. hangi seviyeler fazla zor). Ad, e-posta, kesin konum ya da reklam kimliği içermez, "
         "sana bağlanmaz, reklam için kullanılmaz. Google bunları <a href=\"https://firebase.google.com/support/privacy\">Firebase "
         "gizlilik koşulları</a> kapsamında işler."),
        ("Game Center", "Game Center isteğe bağlıdır. Giriş yaptıysan oyun bitirdiğin seviye sayısını, yerleştirdiğin parça sayısını "
         "ve en iyi serini Apple'ın işlettiği Game Center sıralamalarına gönderir. Orada Game Center takma adın diğer oyunculara "
         "görünür. Bunu Ayarlar uygulamasından yönetebilirsin."),
        ("Bildirimler", "Bildirime izin verirsen oyun cihazında günde bir yerel hatırlatma kurar (\"kaldığın yerden devam et\"). "
         "Telefonunda oluşturulur; sunucu ya da push servisi kullanılmaz. Oyunun Ayarlar'ından ya da iOS Ayarlar'dan kapatabilirsin."),
        ("Bu web sitesi", "hyapps.app, ziyaretleri çerezsiz ve seni tanımadan sayan Cloudflare Web Analytics kullanır."),
        ("Çocuklar", "Piecefully her yaşa uygundur ama 13 yaş altı çocuklara yönelik değildir. Sohbet ya da diğer oyuncularla "
         "kişisel bilgi paylaşma yolu yoktur. Reklamlar herkese uygun içerikle sınırlıdır."),
        ("Seçimlerin", "Reklam iznini oyunun Ayarlar'ından, izleme iznini iOS Ayarlar → Gizlilik ve Güvenlik → İzleme'den "
         "değiştirebilir, hatırlatmaları ve Game Center'ı kapatabilir, uygulamayı silerek bütün oyun verilerini silebilirsin."),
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
  <title>Piecefully Privacy Policy · Gizlilik Politikası</title>
  <meta name="description" content="Piecefully privacy policy: no account; Google AdMob ads with consent and Apple's tracking prompt, anonymous Firebase statistics, iCloud backup, Game Center.">
  <link rel="canonical" href="https://hyapps.app/piecefully/privacy.html">
  <link rel="icon" href="/piecefully/img/icon.png">
  <link rel="stylesheet" href="/piecefully/piecefully.css">
  {ANALYTICS}
</head>
<body class="policy">
<main>
  <nav class="crumbs"><a href="/">HY Apps</a> · <a href="./">Piecefully</a> · <a href="./#support">Support</a> · <a href="#tr">Türkçe</a></nav>
  {"".join(body)}
</main>
</body>
</html>
'''


LANGS = ["en", "tr", "de", "fr", "es", "it", "pt-BR", "nl", "sv", "da", "nb", "fi", "pl", "ru", "ja", "ko", "zh-Hans",
         "zh-Hant", "id", "th", "vi", "ar", "he"]
CHAPTER_IMG = [f"chapter{i}" for i in range(1, 9)]

T = {
    "en": dict(
        lang="en", path="/piecefully/", img="img/", other_href="tr/", other_label="Türkçe", privacy_href="privacy.html",
        store=f"https://apps.apple.com/app/apple-store/id{APP_ID}?pt=129592179&ct=web&mt=8",
        title="Piecefully: Shattered Glass Jigsaw Puzzle Game for iPhone and iPad",
        desc="Piecefully: a calm jigsaw puzzle game for iPhone and iPad. 200 realistic pictures of world wonders and nature "
             "break like glass into unique pieces.",
        eyebrow="A relaxing jigsaw puzzle game for iPhone and iPad",
        h1="Every picture breaks like glass. <em>Piece it back together.</em>",
        lead="Pick a shard from the tray, drop it into place and watch a picture of the Taj Mahal, a misty fjord or a sleepy "
             "harbour come back to life. 200 realistic pictures, one calm piece at a time.",
        soon="Coming soon to the App Store", cta="Download on the App Store",
        note="iPhone and iPad · 200 puzzles · 23 languages",
        nav_chapters="Chapters", nav_support="Support",
        hero=[("wonder", "A world wonder almost finished"), ("shards", "Glass-like pieces, each one unique"), ("photos", "The chapter mosaic")],
        shots_kicker="In the game", shots_h="An album page, a cutting mat and a picture in pieces.",
        shots=[("wonder", "Puzzle the world's wonders"), ("shards", "Every piece is one of a kind"), ("photos", "200 realistic pictures"),
               ("tricky", "Easy to start, tricky later"), ("finish", "Relax and unwind"), ("gallery", "Build your collection")],
        features=[
            ("🪟", "Pieces that break like glass", "No square tabs and blanks: every picture shatters into natural, uneven shards. "
             "Each level always breaks the same way, so a puzzle feels hand-cut."),
            ("🗺️", "200 realistic pictures", "World wonders, famous landmarks, cozy streets, coral reefs, mountains and the "
             "northern lights, in 8 chapters of 25."),
            ("🧩", "A mosaic for every chapter", "Each finished puzzle lights up one shard of a big chapter picture on the home screen."),
            ("🌱", "Gentle start, more depth later", "From 4 pieces to 48. New twists arrive slowly: hidden outlines, turned, "
             "frozen, locked, black-and-white and mystery pieces."),
            ("💡", "Helpful boosters", "Hint places a piece, Freeze Time stops the clock, Preview shows the whole picture for a moment."),
            ("🖼️", "Replay without a timer", "Every finished picture waits in the gallery. Solve it again with no clock, at 16, 30 or 48 pieces."),
        ],
        ch_kicker="8 chapters", ch_h="From spring gardens to the northern lights.",
        chapters=[("Colorful Beginnings", "gardens, pets, markets"), ("Summer Holiday", "beaches, reefs, islands"),
                  ("Cities and Tales", "old towns and castles"), ("Winter Tale", "snow, cabins, lights"),
                  ("Wonders of the World", "Taj Mahal, Machu Picchu…"), ("European Tour", "from Santorini to the Alps"),
                  ("Asia and Africa", "temples, deserts, savanna"), ("Americas and Oceania", "canyons, glaciers, reefs")],
        tw_kicker="Twists", tw_h="Easy to start, tricky later.",
        twists=[("Hidden outlines", "No dashed lines on the board: place pieces by the picture alone."),
                ("Turned pieces", "Some shards arrive rotated; tap to turn them upright."),
                ("Frozen pieces", "Blurred in place until a neighbour is placed, then they thaw and snap in."),
                ("Locked pieces", "Open after a number of other pieces are placed."),
                ("Black-and-white", "No colour until they are in place. Match light and shape."),
                ("Mystery pieces", "Only the shape shows. Place it by its outline and the picture appears.")],
        guides_h="Guides",
        guides=[("/piecefully/faq/", "Piecefully FAQ"),
                ("/piecefully/shattered-glass-jigsaw-puzzle/", "A jigsaw puzzle with glass-like pieces"),
                ("/piecefully/best-jigsaw-puzzle-apps-iphone/", "Best jigsaw puzzle apps for iPhone"),
                ("/piecefully/beginners-guide/", "Beginner's guide: 10 tips")],
        support_h="Support",
        contact="A bug, an idea or a question? Write to us at {mail}. Please include your device model and iOS version. We read every message.",
        faq=[
            ("Is Piecefully free?", "Yes, it is free to play. Ads support it: a small banner and an occasional full-screen ad between "
             "levels (never in the middle of a puzzle), plus optional video ads you can choose to watch for a reward. Optional "
             "purchases remove ads or add coins for boosters. Every level can be finished without paying."),
            ("Does it work offline?", "Yes. All 200 pictures are inside the app, so the puzzles play without internet. Ads and Game "
             "Center need a connection."),
            ("How is it different from a classic jigsaw?", "Instead of square pieces with tabs, every picture breaks like glass into "
             "uneven shards. You drag them from a tray below the board; a gentle magnet snaps a piece in when it is close."),
            ("Does it work on iPad?", "Yes. Piecefully runs on iPhone and iPad (iOS 17 or later), with sharp pictures on the big screen."),
            ("Will my progress move to a new device?", "Yes. Finished levels, coins and boosters are backed up to your own iCloud "
             "and come back when you sign in with the same Apple Account."),
            ("Which languages does it speak?", "23, including English, Turkish, German, French, Spanish, Japanese, Korean and "
             "Chinese. It follows your iPhone language; you can change it in iOS Settings → Piecefully → Language."),
            ("Is it suitable for children?", "The pictures are places, animals and nature, with no violence and no chat. Ads are "
             "limited to content suitable for everyone, and purchases follow Apple's Ask to Buy and Screen Time limits."),
        ],
        made="Made with care by an independent developer.", footer_privacy="Privacy policy",
    ),
    "tr": dict(
        lang="tr", path="/piecefully/tr/", img="../img/", other_href="../", other_label="English", privacy_href="../privacy.html#tr",
        store=f"https://apps.apple.com/tr/app/apple-store/id{APP_ID}?pt=129592179&ct=web&mt=8",
        title="Piecefully: Kırık Cam Parçalı Yapboz Oyunu (iPhone ve iPad)",
        desc="Piecefully: iPhone ve iPad için sakin bir yapboz oyunu. Dünya harikaları ve doğadan 200 gerçekçi resim cam gibi "
             "kırılıp eşsiz parçalara ayrılır.",
        eyebrow="iPhone ve iPad için rahatlatıcı bir yapboz oyunu",
        h1="Her resim cam gibi kırılır. <em>Parça parça birleştir.</em>",
        lead="Tepsiden bir parça al, yerine bırak ve Tac Mahal'in, sisli bir fiyordun ya da sakin bir limanın yeniden "
             "canlanışını izle. 200 gerçekçi resim, her seferinde bir sakin parça.",
        soon="Yakında App Store'da", cta="App Store'dan indir",
        note="iPhone ve iPad · 200 yapboz · 23 dil",
        nav_chapters="Bölümler", nav_support="Destek",
        hero=[("wonder", "Bitmek üzere bir dünya harikası"), ("shards", "Cam gibi, her biri eşsiz parçalar"), ("photos", "Bölüm mozaiği")],
        shots_kicker="Oyundan", shots_h="Bir albüm sayfası, bir kesim matı ve parçalanmış bir resim.",
        shots=[("wonder", "Dünya harikalarını birleştir"), ("shards", "Her parça eşsiz"), ("photos", "200 gerçekçi resim"),
               ("tricky", "Kolay başlar, sonra zorlaşır"), ("finish", "Rahatla ve dinlen"), ("gallery", "Koleksiyonunu oluştur")],
        features=[
            ("🪟", "Cam gibi kırılan parçalar", "Kare girintili parçalar yok: her resim doğal, düzensiz kırıklara ayrılır. Bir "
             "seviye hep aynı şekilde kırılır; yapboz elde kesilmiş gibi hissettirir."),
            ("🗺️", "200 gerçekçi resim", "Dünya harikaları, ünlü yapılar, şirin sokaklar, mercan resifleri, dağlar ve kuzey "
             "ışıkları; 25'erli 8 bölümde."),
            ("🧩", "Her bölüme bir mozaik", "Biten her yapboz, ana ekrandaki büyük bölüm resminin bir cam parçasını aydınlatır."),
            ("🌱", "Yumuşak başlangıç, sonra derinlik", "4 parçadan 48'e. Yenilikler yavaş gelir: gizli çizgiler, dönmüş, buzlu, "
             "kilitli, siyah-beyaz ve gizemli parçalar."),
            ("💡", "Yardımcı güçlendiriciler", "İpucu bir parçayı yerleştirir, Süre Dondur saati durdurur, Önizleme bütün resmi bir an gösterir."),
            ("🖼️", "Süresiz tekrar", "Biten her resim galeride bekler. Saatsiz, 16, 30 ya da 48 parçayla yeniden çöz."),
        ],
        ch_kicker="8 bölüm", ch_h="Bahar bahçelerinden kuzey ışıklarına.",
        chapters=[("Renkli Başlangıç", "bahçeler, hayvanlar, pazarlar"), ("Yaz Tatili", "plajlar, resifler, adalar"),
                  ("Şehirler ve Masallar", "eski kentler ve şatolar"), ("Kış Masalı", "kar, kulübeler, ışıklar"),
                  ("Dünya Harikaları", "Tac Mahal, Machu Picchu…"), ("Avrupa Turu", "Santorini'den Alpler'e"),
                  ("Asya ve Afrika", "tapınaklar, çöller, savan"), ("Amerika ve Okyanusya", "kanyonlar, buzullar, resifler")],
        tw_kicker="Zorluklar", tw_h="Kolay başlar, sonra zorlaşır.",
        twists=[("Gizli çizgiler", "Tahtada kesik çizgi yok: parçaları yalnız resme bakarak yerleştir."),
                ("Dönmüş parçalar", "Bazı parçalar yan gelir; düzeltmek için dokun."),
                ("Buzlu parçalar", "Komşusu yerleşene kadar yerinde bulanık durur, sonra çözülüp oturur."),
                ("Kilitli parçalar", "Belirli sayıda parça yerleşince açılır."),
                ("Siyah-beyaz", "Yerine oturana kadar renksiz. Işığa ve şekle bak."),
                ("Gizemli parçalar", "Yalnız şekli görünür. Şekline göre yerleştir, resim ortaya çıksın.")],
        guides_h="Rehberler",
        guides=[("/piecefully/tr/sss/", "Piecefully SSS"),
                ("/piecefully/tr/kirik-cam-yapboz-oyunu/", "Cam gibi kırılan parçalarla yapboz"),
                ("/piecefully/tr/en-iyi-yapboz-oyunlari/", "iPhone için en iyi yapboz oyunları"),
                ("/piecefully/tr/baslangic-rehberi/", "Başlangıç rehberi: 10 ipucu")],
        support_h="Destek",
        contact="Bir hata, bir fikir ya da bir soru mu var? {mail} adresine yaz. Lütfen cihaz modelini ve iOS sürümünü de ekle. Her mesajı okuyoruz.",
        faq=[
            ("Piecefully ücretsiz mi?", "Evet, ücretsiz oynanır. Reklamlarla desteklenir: küçük bir banner ve seviyeler arasında ara "
             "sıra tam ekran reklam (asla yapbozun ortasında değil), bir de ödül için izlemeyi seçebileceğin isteğe bağlı videolar. "
             "İsteğe bağlı satın almalar reklamları kaldırır ya da güçlendiriciler için puan ekler. Her seviye ödeme yapmadan bitirilebilir."),
            ("İnternetsiz oynanır mı?", "Evet. 200 resmin hepsi uygulamanın içinde; yapbozlar internetsiz oynanır. Reklamlar ve Game "
             "Center bağlantı ister."),
            ("Klasik yapbozdan farkı ne?", "Girintili kare parçalar yerine her resim cam gibi düzensiz kırıklara ayrılır. Parçaları "
             "tahtanın altındaki tepsiden sürüklersin; yaklaşınca hafif bir mıknatıs onu yerine oturtur."),
            ("iPad'de çalışır mı?", "Evet. Piecefully iPhone ve iPad'de çalışır (iOS 17 ve sonrası); büyük ekranda da resimler nettir."),
            ("İlerlemem yeni cihaza geçer mi?", "Evet. Biten seviyeler, puanlar ve güçlendiriciler kendi iCloud'una yedeklenir; aynı "
             "Apple Hesabı ile giriş yapınca geri gelir."),
            ("Hangi dilleri destekliyor?", "Türkçe, İngilizce, Almanca, Fransızca, İspanyolca, Japonca, Korece ve Çince dahil 23 dil. "
             "iPhone dilini izler; iOS Ayarlar → Piecefully → Dil'den değiştirebilirsin."),
            ("Çocuklar için uygun mu?", "Resimler yerler, hayvanlar ve doğa; şiddet ve sohbet yok. Reklamlar herkese uygun içerikle "
             "sınırlıdır; satın almalar Apple'ın Satın Alma İzni ve Ekran Süresi sınırlarına tabidir."),
        ],
        made="Bağımsız bir geliştirici tarafından özenle yapıldı.", footer_privacy="Gizlilik politikası",
    ),
}


def store_button(t):
    if LIVE:
        return f'<a class="store" href="{html.escape(t["store"])}">{html.escape(t["cta"])}</a>'
    return f'<span class="store off">{html.escape(t["soon"])}</span>'


def page(t):
    i, lang, e = t["img"], t["lang"], html.escape
    mail = '<a href="mailto:hyapps@outlook.com?subject=Piecefully">hyapps@outlook.com</a>'
    feats = "".join(f'<div class="feat"><span class="em" aria-hidden="true">{em}</span><h3>{e(h)}</h3><p>{e(p)}</p></div>'
                    for em, h, p in t["features"])
    hero = "".join(f'<img src="{i}{lang}-{k}.jpg" alt="{e(c)}" width="600" height="1303">' for k, c in t["hero"])
    shots = "".join(f'<figure><img src="{i}{lang}-{k}.jpg" alt="{e(c)}" width="600" height="1303" loading="lazy">'
                    f'<figcaption>{e(c)}</figcaption></figure>' for k, c in t["shots"])
    cards = "".join(f'<figure><img src="{i}{img}.jpg" alt="{e(n)}" width="420" height="560" loading="lazy">'
                    f'<figcaption><b>{e(n)}</b>{e(s)}</figcaption></figure>' for img, (n, s) in zip(CHAPTER_IMG, t["chapters"]))
    twists = "".join(f"<div><b>{e(n)}</b><span>{e(d)}</span></div>" for n, d in t["twists"])
    guides = "".join(f'<a href="{h}">{e(n)} →</a>' for h, n in t["guides"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in t["faq"])
    canonical = f"https://hyapps.app{t['path']}"
    app_ld = {
        "@context": "https://schema.org", "@type": ["VideoGame", "MobileApplication"], "name": NAME,
        "alternateName": ["Piecefully", "Yapboz Puzzle: Piecefully"], "operatingSystem": "iOS 17 or later",
        "applicationCategory": "GameApplication", "applicationSubCategory": "Jigsaw puzzle", "genre": ["Puzzle", "Jigsaw", "Casual"],
        "description": t["desc"], "url": canonical, "inLanguage": lang, "availableLanguage": LANGS, "softwareVersion": "1.0",
        "image": "https://hyapps.app/piecefully/img/icon.png",
        "screenshot": [f"https://hyapps.app/piecefully/img/{lang}-{k}.jpg" for k, _ in t["shots"]],
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "gamePlatform": ["iPhone", "iPad"], "playMode": "SinglePlayer", "numberOfPlayers": {"@type": "QuantitativeValue", "value": 1},
        "keywords": ("jigsaw puzzle, relaxing puzzle game, picture puzzle, shattered glass puzzle, world wonders, landscapes, offline puzzle, puzzles for adults"
                     if lang == "en" else "yapboz, puzzle, resimli yapboz, rahatlatıcı oyun, kırık cam yapboz, dünya harikaları, manzara, internetsiz oyun"),
        "isFamilyFriendly": True,
        "featureList": [f"{f[1]}: {f[2]}" for f in t["features"]],
        "author": {"@type": "Organization", "name": "HY Apps", "url": "https://hyapps.app/"},
        "publisher": {"@type": "Organization", "name": "HY Apps", "url": "https://hyapps.app/", "email": "hyapps@outlook.com"},
    }
    if LIVE:
        app_ld["installUrl"] = t["store"]
        app_ld["sameAs"] = [f"https://apps.apple.com/app/id{APP_ID}"]
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}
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
  <meta name="description" content="{e(t["desc"])}">
  <meta name="theme-color" content="#e4f6ee">
  <link rel="canonical" href="{canonical}">
  <link rel="alternate" hreflang="en" href="https://hyapps.app/piecefully/">
  <link rel="alternate" hreflang="tr" href="https://hyapps.app/piecefully/tr/">
  <link rel="alternate" hreflang="x-default" href="https://hyapps.app/piecefully/">{itunes}
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="HY Apps">
  <meta property="og:title" content="{e(t["title"])}">
  <meta property="og:description" content="{e(t["desc"])}">
  <meta property="og:image" content="https://hyapps.app/assets/og/piecefully-{lang}.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:url" content="{canonical}">
  <meta property="og:locale" content="{"en_US" if lang == "en" else "tr_TR"}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="alternate" type="application/rss+xml" title="HY Apps" href="{"/tr/feed.xml" if lang == "tr" else "/feed.xml"}">
  <link rel="icon" href="/piecefully/img/icon.png">
  <link rel="apple-touch-icon" href="/piecefully/img/icon.png">
  <link rel="stylesheet" href="/piecefully/piecefully.css">
  <script type="application/ld+json">{json.dumps(app_ld, ensure_ascii=False)}</script>
  <script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
  {ANALYTICS}
</head>
<body>
<header class="bar">
  <a class="brand" href="./"><img src="{i}icon.png" alt="" width="28" height="28">Piecefully</a>
  <nav><a href="#chapters">{t["nav_chapters"]}</a><a href="#support">{t["nav_support"]}</a>
    <span class="lang"><a href="{en_href}" hreflang="en" lang="en"{en_on}>EN</a><a href="{tr_href}" hreflang="tr" lang="tr"{tr_on}>TR</a></span></nav>
</header>

<section class="hero">
  <img class="icon" src="{i}icon.png" alt="Piecefully app icon" width="112" height="112">
  <p class="eyebrow">{e(t["eyebrow"])}</p>
  <h1>{t["h1"]}</h1>
  <p class="lead">{e(t["lead"])}</p>
  {store_button(t)}
  <p class="note">{e(t["note"])}</p>
  <div class="hero-shots">{hero}</div>
</section>

<main>
  <section class="features">{feats}</section>

  <section class="chapters" id="chapters">
    <p class="kicker">{e(t["ch_kicker"])}</p>
    <h2>{e(t["ch_h"])}</h2>
    <div class="cards">{cards}</div>
  </section>

  <section>
    <p class="kicker">{e(t["tw_kicker"])}</p>
    <h2>{e(t["tw_h"])}</h2>
    <div class="twists">{twists}</div>
  </section>

  <section class="shots-sec">
    <p class="kicker">{e(t["shots_kicker"])}</p>
    <h2>{e(t["shots_h"])}</h2>
    <div class="shots">{shots}</div>
  </section>

  <section class="guides-sec">
    <h2>{e(t["guides_h"])}</h2>
    <div class="guides-links">{guides}</div>
  </section>

  <section class="support" id="support">
    <h2>{e(t["support_h"])}</h2>
    <p class="card">{t["contact"].format(mail=mail)}</p>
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


write("piecefully/privacy.html", privacy())
write("piecefully/index.html", page(T["en"]))
write("piecefully/tr/index.html", page(T["tr"]))
