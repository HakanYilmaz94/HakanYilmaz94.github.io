#!/usr/bin/env python3
"""Piecefully pages on hyapps.app: support page + privacy policy (EN + TR). Run: python3 -I tools/build_piecefully.py"""
import html, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANALYTICS = ("<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' "
             "data-cf-beacon='{\"token\": \"89e9ceae59114244a972f60af4a20851\"}'></script><!-- End Cloudflare Web Analytics -->")
NAME = "Jigsaw Puzzle Art: Piecefully"
MAIL = '<a href="mailto:hyapps@outlook.com?subject=Piecefully">hyapps@outlook.com</a>'
LIVE = False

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
  <meta name="description" content="Piecefully privacy policy: no account; ads by Google AdMob with Google's consent form and Apple's tracking permission, anonymous Firebase statistics, Game Center and local reminders explained.">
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


def support():
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{NAME} · Support</title>
  <meta name="description" content="Piecefully: a calm shattered-glass jigsaw puzzle game with 200 realistic photos of world wonders and beautiful places. Support and contact.">
  <link rel="canonical" href="https://hyapps.app/piecefully/">
  <link rel="icon" href="/piecefully/img/icon.png">
  <link rel="stylesheet" href="/piecefully/piecefully.css">
  {ANALYTICS}
</head>
<body class="policy">
<main>
  <nav class="crumbs"><a href="/">HY Apps</a> · <a href="privacy.html">Privacy</a> · <a href="#tr">Türkçe</a></nav>
  <section lang="en">
    <p><img src="img/icon.png" alt="Piecefully icon" width="96" height="96" style="border-radius:22px"></p>
    <h1>{NAME}</h1>
    <p>Put shattered pictures back together, piece by piece: 200 realistic photos of world wonders, landmarks and nature, and a cozy craft-album look.{"" if LIVE else " Coming soon to the App Store."}</p>
    <h2 id="support">Support</h2>
    <p>Questions, bugs or ideas: {MAIL}. Please include your device model and iOS version.</p>
    <p><a href="privacy.html">Privacy Policy</a></p>
  </section>
  <section lang="tr" id="tr">
    <h1>Piecefully: Yapboz</h1>
    <p>Kırık resimleri parça parça birleştir: dünya harikaları, ünlü yapılar ve doğadan 200 gerçekçi fotoğraf ve el işi albüm havası.{"" if LIVE else " Yakında App Store'da."}</p>
    <h2>Destek</h2>
    <p>Soru, hata ya da fikir için: {MAIL}. Lütfen cihaz modelini ve iOS sürümünü de yaz.</p>
    <p><a href="privacy.html#tr">Gizlilik Politikası</a></p>
  </section>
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


write("piecefully/privacy.html", privacy())
write("piecefully/index.html", support())
