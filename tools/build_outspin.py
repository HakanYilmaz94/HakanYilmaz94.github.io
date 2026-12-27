#!/usr/bin/env python3
"""Outspin pages on hyapps.app: landing pages (EN + TR, also the App Store support page) + privacy policy.

Run: python3 -I tools/build_outspin.py   (then build_press.py, build_guides.py and build_llms.py)
Until the app is on the App Store, LIVE is False: a "coming soon" badge instead of the store button, no Smart App Banner.
When Apple approves it: LIVE = True + LIVE_SINCE, rerun this and the others, put the store links into outspin/join/index.html, update llms.txt + the studio home pages (remove "Coming soon/Yakında").
Pictures: img/*.jpg are screens of the game (Topac/Tools/shot.py), hero.jpg is its opening picture; icon.png is the app icon.
No prices here. The privacy policy must match Topac/App/Track.swift, Room.swift, News.swift, Store.swift, PrivacyInfo.xcprivacy and Topac/Server/src/index.ts.
The game's folder, bundle id and room server are still called topac. version.json: tools/set_version.py outspin.
"""
import html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANALYTICS = ("<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' "
             "data-cf-beacon='{\"token\": \"89e9ceae59114244a972f60af4a20851\"}'></script><!-- End Cloudflare Web Analytics -->")
NAME = "Outspin"
MAIL = '<a href="mailto:hyapps@outlook.com?subject=Outspin">hyapps@outlook.com</a>'
LIVE = False
LIVE_SINCE = ""
APP_ID = "6851887543"

PRIVACY = {
    "en": dict(h="Privacy Policy", date=f"{NAME} · Effective December 27, 2026", sections=[
        (None, "Outspin is a spinning top battle game for iPhone and iPad. It needs no account, shows no ads and does not track you. This page "
               "explains in plain words what the game stores, what leaves your device, and why."),
        ("No account", "You do not need an account to play. We never ask for your e-mail address, contacts or location."),
        ("Stored on your device", "Your tops, progress, settings and the player name you choose are stored on your device. Deleting the app deletes them from the device."),
        ("iCloud", "If iCloud is on, a copy of your progress and player name is also kept in your own iCloud account, so that you can carry on with another iPhone or iPad. "
         "It is between you and Apple; we cannot see it. You can turn it off in the game's settings."),
        ("Friend rooms", "Only when you open or join a friend room, the game connects to our room server, which runs on Cloudflare. The server passes your player "
         "name, your top and your moves to the others in the room. It keeps only the names in the room and a random seat number, and deletes them when everybody has "
         "left, or after 30 minutes without activity. The fights are not recorded. As with every internet connection, Cloudflare processes your IP address to carry the data, and "
         "technical logs are kept for a few days to find faults. Anyone who has the room code can join and see your player name, so choose a name you are happy to show. "
         "If you have not chosen one, the game uses your Game Center nickname."),
        ("Anonymous usage statistics (Google Analytics for Firebase)", "Copies installed from the App Store send anonymous events, for example a match that "
         "started or ended, the parts of the top used in it, a part bought with coins, a step of the tutorial, or whether the packs page was opened. They carry a random "
         "app-instance identifier and basic device information (model, iOS version, language), and Google derives an approximate location such as your country or "
         "city from the IP address. We use them only to make the game better. They contain no player name, room code, e-mail or advertising identifier, are not "
         "linked to you and are not used for advertising."),
        ("Crash reports (Firebase Crashlytics)", "If the game crashes, a copy installed from the App Store sends a report with the technical state of the game, the "
         "device model, the iOS version and a random installation identifier, so that we can fix the problem. Google processes the statistics and crash reports for us "
         "under the <a href=\"https://firebase.google.com/support/privacy\">Firebase privacy terms</a>."),
        ("Game Center", "If you are signed in to Game Center, the game sends your stars, wins, best floor, daily score and achievements to Apple's Game Center, where "
         "other players can see them next to your Game Center nickname. This is between you and Apple, under Apple's privacy policy; we do not store it. Without Game "
         "Center the game plays the same."),
        ("Reminders", "If you turn on the daily reminder, the game schedules it on your device. Nothing is sent over the internet for this."),
        ("Version check", "About once a day the game reads a small file from hyapps.app to see whether there is a newer version. Nothing about you or your game is sent with it."),
        ("No ads, no tracking", "The game contains no advertising, does not use the advertising identifier and does not follow you across other apps or websites. We do not sell data."),
        ("Purchases", "Purchases are handled entirely by Apple through the App Store. We never see your payment details; the game only learns which of its packs are "
         "active. A purchase is also counted in the anonymous statistics above (which product, its price and currency), without anything that identifies you."),
        ("If you write to us", "When you send us an e-mail, we use your address and message only to answer you."),
        ("This website", "hyapps.app uses Cloudflare Web Analytics, which counts visits without cookies and without identifying you."),
        ("Children", "The game has no chat, and there is no list of open rooms: a room can only be joined with its code. The player name is the only text other players in "
         "a room can see. Purchases follow Apple's Ask to Buy and Screen Time limits."),
        ("Your choices", "You can start over from the game's settings, which also clears the copy in iCloud, and delete the data on your device by deleting the app."),
        ("Changes and contact", "If a future version changes any of this, this page will say so, with a new date. Questions: " + MAIL + "."),
    ]),
    "tr": dict(h="Gizlilik Politikası", date=f"{NAME} · Yürürlük: 27 Aralık 2026", sections=[
        (None, "Outspin, iPhone ve iPad için bir topaç savaşı oyunudur. Hesap gerektirmez, reklam göstermez ve seni izlemez. Bu sayfa oyunun neyi "
               "sakladığını, cihazından neyin çıktığını ve nedenini sade bir dille anlatır."),
        ("Hesap yok", "Oynamak için hesap gerekmez. E-posta adresini, kişilerini ya da konumunu hiçbir zaman istemeyiz."),
        ("Cihazında saklananlar", "Topaçların, ilerlemen, ayarların ve seçtiğin oyuncu adı cihazında saklanır. Uygulamayı silmek onları cihazdan siler."),
        ("iCloud", "iCloud açıksa ilerlemenin ve oyuncu adının bir kopyası kendi iCloud hesabında da durur; böylece başka bir iPhone ya da iPad'de kaldığın yerden sürdürürsün. "
         "Bu, Apple ile senin aranda; biz göremeyiz. Oyunun ayarlarından kapatabilirsin."),
        ("Arkadaş odaları", "Oyun yalnız bir arkadaş odası açtığında ya da bir odaya katıldığında, Cloudflare üzerinde çalışan oda sunucumuza bağlanır. Sunucu oyuncu "
         "adını, topacını ve hamlelerini odadaki öteki oyunculara iletir. Yalnız odadaki adları ve rastgele bir koltuk numarasını tutar; herkes çıkınca ya da 30 "
         "dakika hareketsizlikten sonra siler. Maçlar kaydedilmez. Her internet bağlantısında olduğu gibi Cloudflare veriyi taşımak için IP adresini işler; arızaları bulmak için "
         "teknik kayıtlar birkaç gün tutulur. Oda kodunu bilen herkes katılıp oyuncu adını görebilir; bu yüzden göstermekten rahatsız olmayacağın bir ad seç. Ad "
         "seçmediysen oyun Game Center takma adını kullanır."),
        ("Anonim kullanım istatistikleri (Google Analytics for Firebase)", "App Store'dan kurulan kopyalar anonim olaylar gönderir; örneğin başlayan ya da biten "
         "bir maç, o maçtaki topacın parçaları, jetonla alınan bir parça, öğreticinin bir adımı ya da paketler sayfasının açılması. Bunlar rastgele bir uygulama örneği "
         "kimliği ve temel cihaz bilgisi (model, iOS sürümü, dil) taşır; Google, IP adresinden ülke ya da şehir gibi yaklaşık bir konum çıkarır. Yalnız oyunu "
         "iyileştirmek için kullanırız. Oyuncu adı, oda kodu, e-posta ya da reklam kimliği içermez, sana bağlanmaz, reklam için kullanılmaz."),
        ("Çökme raporları (Firebase Crashlytics)", "Oyun çökerse App Store'dan kurulan kopya; oyunun teknik durumunu, cihaz modelini, iOS sürümünü ve rastgele bir "
         "kurulum kimliğini içeren bir rapor gönderir; sorunu böyle düzeltebiliriz. Google, istatistikleri ve çökme raporlarını bizim adımıza "
         "<a href=\"https://firebase.google.com/support/privacy\">Firebase gizlilik koşulları</a> kapsamında işler."),
        ("Game Center", "Game Center'a giriş yaptıysan oyun yıldızlarını, galibiyetlerini, en iyi katını, günlük puanını ve başarımlarını Apple'ın Game Center'ına gönderir; "
         "başka oyuncular bunları Game Center takma adının yanında görebilir. Bu, Apple'ın gizlilik politikası kapsamında Apple ile senin aranda; biz saklamayız. "
         "Oyun Game Center olmadan da aynıdır."),
        ("Hatırlatma", "Günlük hatırlatmayı açarsan oyun onu cihazında planlar. Bunun için internetten hiçbir şey gönderilmez."),
        ("Sürüm denetimi", "Oyun yaklaşık günde bir kez, yeni sürüm olup olmadığını görmek için hyapps.app'ten küçük bir dosya okur. Bununla sen ya da oyunun hakkında hiçbir şey gönderilmez."),
        ("Reklam yok, izleme yok", "Oyunda reklam yoktur; oyun reklam kimliğini kullanmaz ve seni başka uygulama ya da sitelerde takip etmez. Veri satmayız."),
        ("Satın almalar", "Satın almaları tamamen Apple, App Store üzerinden yürütür. Ödeme bilgilerini hiçbir zaman görmeyiz; oyun yalnız hangi paketin açık olduğunu "
         "öğrenir. Bir satın alma, seni tanıtan hiçbir bilgi olmadan yukarıdaki anonim istatistiklerde de sayılır (hangi ürün, fiyatı ve para birimi)."),
        ("Bize yazarsan", "Bize e-posta gönderdiğinde adresini ve mesajını yalnız sana cevap vermek için kullanırız."),
        ("Bu web sitesi", "hyapps.app, ziyaretleri çerezsiz ve seni tanımadan sayan Cloudflare Web Analytics kullanır."),
        ("Çocuklar", "Oyunda sohbet yoktur ve açık odaların listesi gösterilmez: bir odaya yalnız koduyla girilir. Odadaki öteki oyuncuların görebildiği tek yazı oyuncu "
         "adıdır. Satın almalar Apple'ın Satın Alma İzni ve Ekran Süresi sınırlarına tabidir."),
        ("Seçimlerin", "Oyunun ayarlarından baştan başlayabilir (iCloud'daki kopya da silinir), cihazındaki verileri uygulamayı silerek silebilirsin."),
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
  <title>Outspin Privacy Policy · Gizlilik Politikası</title>
  <meta name="description" content="Outspin privacy policy: no account, no ads, no tracking; anonymous Firebase statistics and crash reports, friend rooms with a code, iCloud save.">
  <link rel="canonical" href="https://hyapps.app/outspin/privacy.html">
  <link rel="icon" href="/outspin/img/icon.png">
  <link rel="stylesheet" href="/outspin/outspin.css">
  {ANALYTICS}
</head>
<body class="policy">
<main>
  <nav class="crumbs"><a href="/">HY Apps</a> · <a href="./">Outspin</a> · <a href="./#support">Support</a> · <a href="#tr">Türkçe</a></nav>
  {"".join(body)}
</main>
</body>
</html>
'''


T = {
    "en": dict(
        lang="en", path="/outspin/", img="img/", other_href="tr/", other_label="Türkçe", privacy_href="privacy.html",
        store=f"https://apps.apple.com/app/apple-store/id{APP_ID}?pt=129592179&ct=web&mt=8",
        title="Outspin: a Spinning Top Battle Game for iPhone and iPad",
        desc="Build a spinning top part by part, launch it by hand and outfight your rival with dashes, parries and special powers. Solo, on one phone or in friend rooms.",
        eyebrow="A spinning top battle game",
        h1="Pull back. <em>Let go.</em>",
        lead="Build your top part by part, launch it on the count and steer the fight with one finger. The round ends when one of you is in pieces.",
        soon="Coming soon to the App Store", cta="Download on the App Store",
        note="iPhone and iPad · landscape · solo play works offline",
        nav_features="Features", nav_support="Support",
        pic_alt="The Outspin logo beside a red spinning top throwing sparks on a blue arena",
        features=[
            ("🌀", "A launch you can feel", "Pull back, wait for the count and let go at the right moment. A perfect release starts the fight in your favor."),
            ("⚔️", "You steer the fight", "Swipe to dash, hold for a heavier blow, press the shield button to parry. Hit a rival who is aiming and it is critical."),
            ("🔧", "226 parts", "Cap, ring, body and tip: each part changes how the top moves, hits and holds. There are 16 special powers and secret recipes to find."),
            ("🏟️", "Eight arenas", "Ice that slides, a forge that burns, a rooftop with wind. Every arena has its own shape and its own trick."),
            ("🗺️", "50 rivals", "Travel through five chapters, learn how each rival fights and take on the bosses."),
            ("👥", "With friends", "Two players on one device, or a friend room for up to four, opened with a short code."),
            ("🎁", "Choose your reward", "Beat a rival and pick one of three parts. The chances are shown on the screen."),
            ("🪙", "Coins for the shop", "You win coins by playing and spend them on parts and repairs. If you want more, you can also buy them."),
            ("📴", "No ads, no account", "Solo and same-device matches work offline. There is no subscription."),
        ],
        gallery_h="Pictures from the game",
        gallery=[("en-fight", "A duel in the courtyard"), ("en-bench", "The workshop"), ("en-road", "The road and the daily battle"),
                 ("forge", "The forge"), ("ice", "The ice rink"), ("market", "The night market"), ("fair", "The fairground")],
        day_kicker="How it plays", day_h="From four parts to a winner.",
        steps=[("Build", "Combine a cap, a ring, a body and a tip."),
               ("Launch", "Pull back, watch the count, let go."),
               ("Fight", "Dash, parry and save your power for the right moment."),
               ("Collect", "Pick a new part and try another top.")],
        support_h="Support",
        contact="A bug, an idea or a question? Write to us at {mail}. Please include your device model and iOS version. We read every message.",
        faq=[
            ("Where can I get it?", LIVE and "Outspin is on the App Store for iPhone and iPad (iOS 18 or later)." or "It is not out yet. Outspin is coming to the App Store for iPhone and iPad (iOS 18 or later)."),
            ("Is it free?", "The first chapter, 40 parts, the daily battle, same-device matches and friend rooms for two are free to play, with no time limit. The Full pack adds "
             "186 more parts for the shop, four more chapters, the endless arena and hosting rooms for three or four. You pay once; there is no subscription."),
            ("What is in Deluxe?", "Everything in the Full pack, parts that never wear out or break, and all colors, finishes and trails. If you own the Full pack, you can upgrade."),
            ("How do I restore my purchase?", "Open Settings in the game and choose Restore purchases. Use the same Apple Account you bought it with."),
            ("Does it have ads?", "No."),
            ("Does it work offline?", "Yes, solo and same-device matches do. Friend rooms, purchases, iCloud and Game Center need a connection."),
            ("How do I play with a friend?", "Open Friends and create a room, then share the code or the invitation link. Your friend taps the link or enters the code in the same place. Joining never needs a purchase."),
            ("The room says our versions differ.", "Everyone in a room needs the same version of the game. Update Outspin on all devices and try again."),
            ("My part broke. Is it gone?", "No. You can mend it with glue or repair it in the shop with coins. Starter parts never break."),
            ("Launching is hard for me.", "Turn on Easy launch in Settings; you then have more time to let go. You can also play the tutorial again from there."),
            ("The effects are too much for me.", "Settings has switches for shake, flashes, slow motion and a color-blind friendly look."),
            ("Will my progress move to a new device?", "Yes, if iCloud sync is on in the game's settings and you use the same Apple Account."),
            ("Which languages does it speak?", "25: English, Turkish, Arabic, Danish, Dutch, Finnish, French, German, Hebrew, Hindi, Indonesian, Italian, Japanese, Korean, Norwegian, Polish, Portuguese (Brazil), Russian, Simplified and Traditional Chinese, Spanish, Swedish, Thai, Ukrainian and Vietnamese."),
            ("What data does it collect?", "Only anonymous usage statistics and crash reports; no account and no tracking. Everything is in the <a href=\"privacy.html\">privacy policy</a>."),
        ],
        made="Made with care by an independent developer.", footer_privacy="Privacy policy",
    ),
    "tr": dict(
        lang="tr", path="/outspin/tr/", img="../img/", other_href="../", other_label="English", privacy_href="../privacy.html#tr",
        store=f"https://apps.apple.com/tr/app/apple-store/id{APP_ID}?pt=129592179&ct=web&mt=8",
        title="Outspin: iPhone ve iPad için Topaç Savaşı Oyunu",
        desc="Topacını parça parça kur, elinle fırlat; atılış, savuşturma ve özel güçlerle rakibini alt et. Tek başına, aynı telefonda ya da arkadaş odasında.",
        eyebrow="Bir topaç savaşı oyunu",
        h1="Çek, bekle. <em>Bırak!</em>",
        lead="Topacını parça parça kur, sayım bitince fırlat, kapışmayı tek parmakla yönet. Tur, biriniz paramparça olunca biter.",
        soon="Yakında App Store'da", cta="App Store'dan indir",
        note="iPhone ve iPad · yatay · tek kişilik oyun internetsiz çalışır",
        nav_features="Özellikler", nav_support="Destek",
        pic_alt="Outspin logosu ve mavi arenada kıvılcım saçan kırmızı bir topaç",
        features=[
            ("🌀", "Elinde hissettiğin fırlatma", "Geri çek, sayımı bekle, tam yerinde bırak. Kusursuz fırlatış tura önde başlatır."),
            ("⚔️", "Kapışmayı sen yönetirsin", "Kaydırıp atıl, basılı tutup daha sert vur, kalkan düğmesiyle savuştur. Nişan alan rakibe vurursan darbe kritik olur."),
            ("🔧", "226 parça", "Kapak, halka, gövde ve uç: her parça topacın gidişini, vuruşunu ve dayanıklılığını değiştirir. 16 özel güç ve bulunacak gizli tarifler var."),
            ("🏟️", "Sekiz arena", "Kaydıran buz, yakan demirci atölyesi, rüzgârlı bir çatı. Her arenanın şekli de huyu da başka."),
            ("🗺️", "50 rakip", "Beş bölümü geç, her rakibin nasıl dövüştüğünü öğren, patronların karşısına çık."),
            ("👥", "Arkadaşlarınla", "Aynı cihazda iki kişi ya da kısa bir kodla açılan, dört kişiye kadar arkadaş odası."),
            ("🎁", "Ödülünü sen seç", "Rakibini yen, üç parçadan birini al. Şanslar ekranda yazar."),
            ("🪙", "Dükkân için jeton", "Oynayarak jeton kazanır, parça ve tamir için harcarsın. Daha fazlasını istersen satın da alabilirsin."),
            ("📴", "Reklam yok, hesap yok", "Tek kişilik ve aynı cihazdaki maçlar internetsiz çalışır. Abonelik yoktur."),
        ],
        gallery_h="Oyundan görüntüler",
        gallery=[("tr-fight", "Avluda bir düello"), ("tr-bench", "Atölye"), ("tr-road", "Yolculuk ve günün kapışması"),
                 ("forge", "Demirci atölyesi"), ("ice", "Buz pisti"), ("market", "Gece pazarı"), ("fair", "Lunapark")],
        day_kicker="Nasıl oynanır", day_h="Dört parçadan bir şampiyona.",
        steps=[("Kur", "Kapak, halka, gövde ve ucu birleştir."),
               ("Fırlat", "Geri çek, sayımı izle, bırak."),
               ("Kapış", "Atıl, savuştur, gücünü doğru ana sakla."),
               ("Topla", "Yeni bir parça seç, başka bir topaç dene.")],
        support_h="Destek",
        contact="Bir hata, bir fikir ya da bir soru mu var? {mail} adresine yaz. Lütfen cihaz modelini ve iOS sürümünü de ekle. Her mesajı okuyoruz.",
        faq=[
            ("Nereden indirilir?", LIVE and "Outspin, iPhone ve iPad için App Store'da (iOS 18 ve sonrası)." or "Henüz çıkmadı. Outspin yakında iPhone ve iPad için App Store'da olacak (iOS 18 ve sonrası)."),
            ("Ücretsiz mi?", "İlk bölüm, 40 parça, günün kapışması, aynı cihazda iki kişilik maçlar ve iki kişilik arkadaş odası ücretsizdir, süre sınırı yoktur. Tam paket dükkâna "
             "186 parça daha, dört bölüm daha, sonsuz arenayı ve 3-4 kişilik oda açmayı ekler. Bir kez ödersin; abonelik yoktur."),
            ("Deluxe'te ne var?", "Tam paketteki her şey, hiç yıpranmayan ve kırılmayan parçalar, bütün renkler, yüzeyler ve izler. Tam paketin varsa yükseltebilirsin."),
            ("Satın alımımı nasıl geri yüklerim?", "Oyunda Ayarlar'ı aç ve Satın alımları geri yükle'yi seç. Satın aldığın Apple Hesabı ile giriş yapmış olmalısın."),
            ("Reklam var mı?", "Hayır."),
            ("İnternetsiz oynanır mı?", "Evet, tek kişilik ve aynı cihazdaki maçlar oynanır. Arkadaş odası, satın alma, iCloud ve Game Center bağlantı ister."),
            ("Arkadaşımla nasıl oynarım?", "Arkadaşlar sekmesinden bir oda aç, kodu ya da davet bağlantısını paylaş. Arkadaşın bağlantıya dokunur ya da kodu aynı yere yazar. Katılmak için satın alma gerekmez."),
            ("Oda, sürümlerimizin farklı olduğunu söylüyor.", "Odadaki herkesin aynı sürümü kullanması gerekir. Bütün cihazlarda Outspin'i güncelleyip yeniden deneyin."),
            ("Parçam kırıldı, gitti mi?", "Hayır. Tutkalla yapıştırabilir ya da dükkânda jetonla tamir edebilirsin. Başlangıç parçaları hiç kırılmaz."),
            ("Fırlatmakta zorlanıyorum.", "Ayarlar'dan Kolay fırlatma'yı aç; bırakmak için daha çok zamanın olur. Öğreticiyi de oradan yeniden oynayabilirsin."),
            ("Efektler bana fazla geliyor.", "Ayarlar'da sarsıntı, parlama, yavaş çekim ve renk körü dostu görünüm için seçenekler var."),
            ("İlerlemem yeni cihaza geçer mi?", "Evet, oyunun ayarlarında iCloud eşitlemesi açıksa ve aynı Apple Hesabı'nı kullanıyorsan geçer."),
            ("Hangi dilleri destekliyor?", "25 dil: Türkçe, İngilizce, Almanca, Arapça, Basitleştirilmiş ve Geleneksel Çince, Danca, Endonezce, Fince, Fransızca, Hintçe, Hollandaca, İbranice, İspanyolca, İsveççe, İtalyanca, Japonca, Korece, Lehçe, Norveççe, Portekizce (Brezilya), Rusça, Tayca, Ukraynaca ve Vietnamca."),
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
        "applicationCategory": "GameApplication", "applicationSubCategory": "Action", "genre": ["Action", "Strategy"], "softwareVersion": "1.0", "contentRating": "9+",
        "screenshot": [f"https://hyapps.app/outspin/img/{n}.jpg" for n, _ in t["gallery"]],
        "description": t["desc"], "url": canonical, "inLanguage": lang, "availableLanguage": ["en", "tr", "ar", "da", "de", "es", "fi", "fr", "he", "hi", "id", "it", "ja", "ko", "nb", "nl", "pl", "pt-BR", "ru", "sv", "th", "uk", "vi", "zh-Hans", "zh-Hant"],
        "image": "https://hyapps.app/outspin/img/icon.png",
        "gamePlatform": ["iPhone", "iPad"], "playMode": ["SinglePlayer", "MultiPlayer"], "numberOfPlayers": {"@type": "QuantitativeValue", "minValue": 1, "maxValue": 4},
        "keywords": ("spinning top game, top battle game, build a top, two player game, friend room, offline game, no ads"
                     if lang == "en" else "topaç oyunu, topaç savaşı, topaç yapma, iki kişilik oyun, arkadaş odası, internetsiz oyun, reklamsız oyun"),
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
  <meta name="theme-color" content="#1e2448">
  <link rel="canonical" href="{canonical}">
  <link rel="alternate" hreflang="en" href="https://hyapps.app/outspin/">
  <link rel="alternate" hreflang="tr" href="https://hyapps.app/outspin/tr/">
  <link rel="alternate" hreflang="x-default" href="https://hyapps.app/outspin/">{itunes}
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="HY Apps">
  <meta property="og:title" content="{e(t["title"])}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:image" content="https://hyapps.app/assets/og/outspin-{lang}.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:url" content="{canonical}">
  <meta property="og:locale" content="{"en_US" if lang == "en" else "tr_TR"}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="alternate" type="application/rss+xml" title="HY Apps" href="{"/tr/feed.xml" if lang == "tr" else "/feed.xml"}">
  <link rel="icon" href="/outspin/img/icon.png">
  <link rel="apple-touch-icon" href="/outspin/img/icon.png">
  <link rel="stylesheet" href="/outspin/outspin.css">
  <script type="application/ld+json">{json.dumps(app_ld, ensure_ascii=False)}</script>
  <script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
  {ANALYTICS}
</head>
<body>
<header class="bar">
  <a class="brand" href="./"><img src="{i}icon.png" alt="" width="28" height="28">Outspin</a>
  <nav><a href="#features">{t["nav_features"]}</a><a href="#support">{t["nav_support"]}</a>
    <span class="lang"><a href="{en_href}" hreflang="en" lang="en"{en_on}>EN</a><a href="{tr_href}" hreflang="tr" lang="tr"{tr_on}>TR</a></span></nav>
</header>

<section class="hero">
  <img class="icon" src="{i}icon.png" alt="Outspin app icon" width="112" height="112">
  <p class="eyebrow">{e(t["eyebrow"])}</p>
  <h1>{t["h1"]}</h1>
  <p class="lead">{e(t["lead"])}</p>
  {store_button(t)}
  <p class="note">{e(t["note"])}</p>
  <figure class="hero-pic"><img class="beach" src="{i}hero.jpg" alt="{e(t["pic_alt"])}" width="1600" height="736"></figure>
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


write("outspin/privacy.html", privacy())
write("outspin/index.html", page(T["en"]))
write("outspin/tr/index.html", page(T["tr"]))
