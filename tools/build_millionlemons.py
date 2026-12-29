#!/usr/bin/env python3
"""Million Lemons pages on hyapps.app: landing pages (EN + TR, also the App Store support page) + privacy policy.

Run: python3 -I tools/build_millionlemons.py   (then build_press.py, build_guides.py and build_llms.py)
Until the app is on the App Store, LIVE is False: a "coming soon" badge instead of the store button, no Smart App Banner.
When Apple approves it: LIVE = True, rerun this and the others, update llms.txt + the studio home pages (remove "Coming soon/Yakında").
Pictures: frames of the game (Store/raw in the game's folder, made by its Tools/store/raw_shots.sh), scaled to 1200 px; img/hero.jpg is the first one.
No prices here. The privacy policy must match App/Usage.swift, App/Leaderboards.swift and App/SaveStore.swift.
"""
import html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANALYTICS = ("<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' "
             "data-cf-beacon='{\"token\": \"89e9ceae59114244a972f60af4a20851\"}'></script><!-- End Cloudflare Web Analytics -->")
NAME = "Million Lemons: Lemonade Stand"
SHORT = "Million Lemons"
MAIL = '<a href="mailto:hyapps@outlook.com?subject=Million%20Lemons">hyapps@outlook.com</a>'
LIVE = True
APP_ID = "6850410668"

PRIVACY = {
    "en": dict(h="Privacy Policy", date=f"{NAME} · Effective December 29, 2026", sections=[
        (None, "Million Lemons is a first-person lemonade stand game for iPhone and iPad. It needs no account. "
               "This page explains in plain words what the game stores, what leaves your device, and why."),
        ("No account", "You do not need an account to play. We never ask for your name, e-mail address, contacts or location."),
        ("Stored on your device", "Your beach, money, upgrades, statistics and settings are stored on your device. Deleting the app "
         "deletes them (see also iCloud below)."),
        ("iCloud", "Your save is also kept in your own iCloud account through Apple's iCloud key-value storage, so it can come back "
         "on a new device. We cannot see it. You can turn it off for Million Lemons in the iOS Settings app."),
        ("Game Center", "Game Center is optional. If you are signed in, the game sends your fastest finish and the number of lemons "
         "you have picked to Game Center leaderboards, which Apple runs, and shows your place in the world. Other players can see "
         "your Game Center nickname there. You can manage this in the iOS Settings app."),
        ("Evening reminder", "If you allow notifications, your device itself schedules a reminder for the evenings after you last played. "
         "Nothing is sent to us or anyone else for this. You can turn it off in the game's settings or in the iOS Settings app."),
        ("Anonymous usage statistics (Firebase)", "Copies installed from the App Store send anonymous events to Google Analytics for "
         "Firebase, for example the first lemonade sold, an upgrade bought with game money, how many lemons are gone, a setting "
         "changed, how smoothly the game runs (frames per second, and on some older devices whether the picture is drawn properly), or that the game crashed or froze and where in its code. They carry a random app-instance identifier and basic device information (model, iOS version), and Google "
         "derives an approximate location such as your country or city from the IP address. We use them only to make the game "
         "better. They contain no name, e-mail or advertising identifier, are not linked to you and are not used for advertising. "
         "Google processes them under the <a href=\"https://firebase.google.com/support/privacy\">Firebase privacy terms</a>."),
        ("Update check", "About once a day the game reads a small public file on hyapps.app to learn whether there is a newer version. "
         "Nothing about you or your game is sent with it. It also asks Apple's App Store which of our other games are out in your country; only the country code of your device is sent for this."),
        ("Ads (Google AdMob)", "From version 1.1 on, players who have not bought the game now and then see a full-screen ad from Google AdMob. To show ads, measure them and "
         "prevent fraud, Google processes your IP address (and from it an approximate location), device identifiers, how you interact with ads, and diagnostic data. "
         "The advertising identifier is used only if you allow tracking when iOS asks; the game works the same if you refuse. In the European Economic Area, the UK and Switzerland, Google's consent message "
         "asks you first, and you can change your answer in the game's settings under Ad Privacy Choices. Once you have bought the full game or Deluxe, no ads are loaded or shown. "
         "More: <a href=\"https://policies.google.com/technologies/partner-sites\">how Google uses data from its partners</a>. A small tile also shows our own other games and opens their App Store page; it sends nothing about you."),
        ("Purchases", "Purchases are handled entirely by Apple through the App Store. We never see your payment details; the game "
         "only learns which of its own purchases are active. A completed purchase is also counted in the anonymous statistics above "
         "(which product, its price and currency), without anything that identifies you."),
        ("This website", "hyapps.app uses Cloudflare Web Analytics, which counts visits without cookies and without identifying you."),
        ("Children", "The game has no chat and no way to share personal information with other players. Purchases follow Apple's Ask "
         "to Buy and Screen Time limits."),
        ("Your choices", "You can turn off iCloud and Game Center in the iOS Settings app, start over from the game's settings, and "
         "delete the data on your device by deleting the app."),
        ("Changes and contact", "If a future version changes any of this, this page will say so, with a new date. "
         "Questions: " + MAIL + "."),
    ]),
    "tr": dict(h="Gizlilik Politikası", date=f"{NAME} · Yürürlük: 29 Aralık 2026", sections=[
        (None, "Million Lemons, iPhone ve iPad için birinci şahıs bir limonata tezgâhı oyunudur. Hesap gerektirmez. "
               "Bu sayfa oyunun neyi sakladığını, cihazından neyin çıktığını ve nedenini sade bir dille anlatır."),
        ("Hesap yok", "Oynamak için hesap gerekmez. Adını, e-posta adresini, kişilerini ya da konumunu hiçbir zaman istemeyiz."),
        ("Cihazında saklananlar", "Kumsalın, paran, yükseltmelerin, istatistiklerin ve ayarların cihazında saklanır. Uygulamayı "
         "silmek onları siler (aşağıdaki iCloud bölümüne de bak)."),
        ("iCloud", "Kaydın ayrıca Apple'ın iCloud anahtar-değer depolaması ile kendi iCloud hesabında tutulur; böylece yeni cihazda "
         "geri gelebilir. Bu veriyi biz göremeyiz. iOS Ayarlar uygulamasında Million Lemons için kapatabilirsin."),
        ("Game Center", "Game Center isteğe bağlıdır. Giriş yaptıysan oyun en hızlı bitirişini ve topladığın limon sayısını Apple'ın "
         "işlettiği Game Center sıralamalarına gönderir ve dünyadaki yerini gösterir. Diğer oyuncular orada Game Center takma adını "
         "görebilir. Bunu iOS Ayarlar uygulamasından yönetebilirsin."),
        ("Akşam hatırlatması", "Bildirimlere izin verirsen, son oynadığın günden sonraki akşamlar için hatırlatmayı cihazının kendisi "
         "kurar. Bunun için bize ya da başkasına hiçbir şey gönderilmez. Oyunun ayarlarından ya da iOS Ayarlar uygulamasından kapatabilirsin."),
        ("Anonim kullanım istatistikleri (Firebase)", "App Store'dan kurulan kopyalar Google Analytics for Firebase'e anonim olaylar "
         "gönderir; örneğin satılan ilk limonata, oyun parasıyla alınan bir yükseltme, kaç limonun bittiği, değişen bir ayar, oyunun ne kadar akıcı çalıştığı (saniyedeki kare sayısı, bazı eski cihazlarda görüntünün düzgün çizilip çizilmediği) ya da oyunun çöktüğü veya donduğu ve bunun kodun neresinde olduğu. "
         "Bunlar rastgele bir uygulama örneği kimliği ve temel cihaz bilgisi (model, iOS sürümü) taşır; Google, IP adresinden ülke ya "
         "da şehir gibi yaklaşık bir konum çıkarır. Yalnız oyunu iyileştirmek için kullanırız. Ad, e-posta ya da reklam kimliği "
         "içermez, sana bağlanmaz, reklam için kullanılmaz. Google bunları <a "
         "href=\"https://firebase.google.com/support/privacy\">Firebase gizlilik koşulları</a> kapsamında işler."),
        ("Güncelleme denetimi", "Oyun yaklaşık günde bir kez, yeni sürüm olup olmadığını öğrenmek için hyapps.app'teki küçük, herkese açık bir dosyayı "
         "okur. Bununla sana ya da oyununa dair hiçbir şey gönderilmez. Oyun ayrıca diğer oyunlarımızdan hangilerinin ülkende yayında olduğunu Apple'ın App Store'una sorar; bunun için yalnız cihazının ülke kodu gönderilir."),
        ("Reklamlar (Google AdMob)", "1.1 sürümünden itibaren oyunu satın almamış oyuncular ara sıra Google AdMob'dan tam ekran bir reklam görür. Google; reklamı göstermek, ölçmek ve "
         "sahteciliği önlemek için IP adresini (ve ondan yaklaşık konumu), cihaz kimliklerini, reklamlarla etkileşimini ve tanılama verilerini işler. "
         "Reklam kimliği yalnız iOS sorduğunda izlemeye izin verirsen kullanılır; reddedersen oyun aynı şekilde çalışır. Avrupa Ekonomik Alanı, Birleşik Krallık ve İsviçre'de önce Google'ın onay mesajı "
         "sorar; cevabını oyunun ayarlarındaki Reklam Gizliliği Seçenekleri'nden değiştirebilirsin. Tam oyunu ya da Deluxe'ü aldıysan reklam yüklenmez ve gösterilmez. "
         "Ayrıntı: <a href=\"https://policies.google.com/technologies/partner-sites\">Google iş ortaklarından gelen verileri nasıl kullanır</a>. Küçük bir kare de kendi diğer oyunlarımızı gösterir ve App Store sayfalarını açar; sana dair hiçbir şey göndermez."),
        ("Satın almalar", "Satın almaları tamamen Apple, App Store üzerinden yürütür. Ödeme bilgilerini hiçbir zaman görmeyiz; oyun "
         "yalnız kendi ürünlerinden hangilerinin açık olduğunu öğrenir. Tamamlanan bir satın alma, seni tanıtan hiçbir bilgi olmadan "
         "yukarıdaki anonim istatistiklerde de sayılır (hangi ürün, fiyatı ve para birimi)."),
        ("Bu web sitesi", "hyapps.app, ziyaretleri çerezsiz ve seni tanımadan sayan Cloudflare Web Analytics kullanır."),
        ("Çocuklar", "Oyunda sohbet ya da diğer oyuncularla kişisel bilgi paylaşma yolu yoktur. Satın almalar Apple'ın Satın Alma İzni "
         "ve Ekran Süresi sınırlarına tabidir."),
        ("Seçimlerin", "iCloud'u ve Game Center'ı iOS Ayarlar uygulamasından kapatabilir, oyunun ayarlarından baştan başlayabilir, "
         "cihazındaki verileri uygulamayı silerek silebilirsin."),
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
  <title>Million Lemons Privacy Policy · Gizlilik Politikası</title>
  <meta name="description" content="Million Lemons privacy policy: no account; anonymous Firebase statistics, Google AdMob ads for players without the full game, iCloud save, optional Game Center.">
  <link rel="canonical" href="https://hyapps.app/millionlemons/privacy.html">
  <link rel="icon" href="/millionlemons/img/icon.png">
  <link rel="stylesheet" href="/millionlemons/millionlemons.css">
  {ANALYTICS}
</head>
<body class="policy">
<main>
  <nav class="crumbs"><a href="/">HY Apps</a> · <a href="./">Million Lemons</a> · <a href="./#support">Support</a> · <a href="#tr">Türkçe</a></nav>
  {"".join(body)}
</main>
</body>
</html>
'''


T = {
    "en": dict(
        lang="en", path="/millionlemons/", img="img/", other_href="tr/", other_label="Türkçe", privacy_href="privacy.html",
        store=f"https://apps.apple.com/app/apple-store/id{APP_ID}?pt=129592179&ct=web&mt=8",
        title="Million Lemons: a First-Person Lemonade Stand Game for iPhone and iPad",
        desc="A hill of 1,000,000 lemons and one lemonade stand. Squeeze and sell by hand, then build the machines that clear the beach. Offline, with a real ending.",
        eyebrow="A first-person lemonade stand game",
        h1="One stand. <em>A million lemons.</em>",
        lead="Someone left a mountain of lemons on the beach. Squeeze them by hand, sell the lemonade, buy better gear and keep going "
             "until the very last lemon is gone.",
        soon="Coming soon to the App Store", cta="Download on the App Store",
        note="iPhone and iPad · landscape · plays offline",
        nav_features="Features", nav_support="Support",
        pic_alt="A hill of one million lemons between trees and mountains, with a board that counts the lemons left",
        pic_cap="The hill at the start of the game: 1,000,000 lemons",
        features=[
            ("🍋", "A pile that really shrinks", "Every lemon you take comes off the mountain. Dig in and watch the slopes slide down."),
            ("🔪", "Work with your own hands", "Carry the lemons, cut them on the board, squeeze the juice and fill the cups in first person."),
            ("🏖️", "Customers on the beach", "People stop by the stand while you work. Fill the cups, carry them over and sell; nobody rushes you."),
            ("🧺", "52 upgrades", "From a sand bucket to a scoop wagon, from a twist squeezer to a factory press: a new tool is always the next step."),
            ("⚙️", "Let the machines run", "Scoop wheels dig, up to three belts carry, the presses squeeze and a tanker takes the lemonade away."),
            ("🎆", "13 milestones", "Fireworks and a bonus on the way from the first thousand lemons to the last one."),
            ("🏁", "A real ending", "When the last lemon is gone the beach throws a party, and you can start over to beat your time."),
            ("🏆", "World ranking", "Compare your fastest finish and the lemons you have picked on Game Center."),
            ("📴", "Plays offline", "No account and no connection needed."),
        ],
        gallery_h="Pictures from the game", guides_h="Guides",
        guides=[("/millionlemons/faq/", "Million Lemons FAQ"), ("/millionlemons/beginners-guide/", "Beginner's guide: 10 tips"), ("/millionlemons/all-upgrades/", "All 52 upgrades"),
                ("/millionlemons/games-like-too-many-lemons/", "Games like Too Many Lemons for iPhone"), ("/millionlemons/best-incremental-games-iphone/", "Best incremental games for iPhone")],
        gallery=[("scoop", "Scoop lemons into a bucket"), ("press", "Squeeze them by hand"), ("serve", "Serve cold lemonade"), ("machines", "A row of presses on the boardwalk"),
                 ("belts", "Three belts dig into the hill"), ("stand", "The first press next to the stand"), ("en-shop", "The upgrade shop"), ("tanker", "The tanker takes the lemonade")],
        day_kicker="How it plays", day_h="From two lemons to a lemonade factory.",
        steps=[("Pick", "Walk to the pile and take as many lemons as you can carry."),
               ("Squeeze", "Cut them on the board and press the juice into the pitcher."),
               ("Sell", "Fill the cups, serve them at the stand and collect the money."),
               ("Grow", "Buy upgrades and machines until the beach is clear.")],
        support_h="Support",
        contact="A bug, an idea or a question? Write to us at {mail}. Please include your device model and iOS version. We read every message.",
        faq=[
            ("Where can I get it?", "Million Lemons is on the App Store for iPhone and iPad (iOS 18 or later)."),
            ("Does it have ads?", "From version 1.1 the trial shows one full-screen ad about every ten minutes of play, never in the first three minutes after you open the game. Any purchase removes them for good. A small tile also shows our own other games; with the full game it is only in the main menu."),
            ("Is there a trial?", "Yes. The first part of the game is the trial and has no time limit: roughly the first half "
             "hour at the stand, all by hand. A one-time purchase unlocks the full game with all its machines. There is no subscription."),
            ("What is in Deluxe?", "The full game plus a dog and a parrot that come along, golden presses and cart paints. These extras "
             "are only for looks and give no advantage in the ranking. If you already own the full game, you can upgrade."),
            ("How do I restore my purchase?", "Open the settings, then Full Game &amp; Restore, and choose Restore Purchases."),
            ("Does it work offline?", "Yes. Only iCloud and Game Center need a connection."),
            ("How long is it?", "About two to three hours for one full run. Your best time is kept."),
            ("Does the game have an end?", "Yes. It ends when all 1,000,000 lemons are gone. After that you can keep strolling on the beach "
             "or start over and try to be faster."),
            ("Will my progress move to a new device?", "Yes, through your own iCloud, when you sign in with the same Apple Account."),
            ("My device gets warm. What can I do?", "Turn on Power Saving Mode in the game's settings. It limits the game to 30 frames a "
             "second, and it also turns on by itself while the device is hot."),
            ("How do I start over?", "Open the settings with the gear button and choose Start Over. Your best time is kept."),
            ("I cannot see my place in the ranking.", "Sign in to Game Center in the iOS Settings app and open the game again. The fastest "
             "finish appears after you clear the beach once."),
            ("Which languages does it speak?", "23, among them English, Spanish, German, French, Japanese, Korean, Chinese, Arabic and Turkish. The <a href=\"/millionlemons/faq/\">FAQ page</a> has the full list."),
            ("What data does it collect?", "Only anonymous usage statistics; no account and no tracking. Everything is in the "
             "<a href=\"privacy.html\">privacy policy</a>."),
        ],
        made="Made with care by an independent developer.", footer_privacy="Privacy policy",
    ),
    "tr": dict(
        lang="tr", path="/millionlemons/tr/", img="../img/", other_href="../", other_label="English", privacy_href="../privacy.html#tr",
        store=f"https://apps.apple.com/tr/app/apple-store/id{APP_ID}?pt=129592179&ct=web&mt=8",
        title="Million Lemons: iPhone ve iPad için Birinci Şahıs Limonata Tezgâhı Oyunu",
        desc="1.000.000 limonluk bir yığın ve tek bir limonata tezgâhı. Elinle sık ve sat, sonra kumsalı temizleyecek makineleri kur. İnternetsiz oynanan, sonu olan bir oyun.",
        eyebrow="Birinci şahıs limonata tezgâhı oyunu",
        h1="Tek tezgâh. <em>Bir milyon limon.</em>",
        lead="Biri kumsala bir limon dağı bırakmış. Limonları elinle sık, limonatayı sat, daha iyi ekipman al ve son limon bitene kadar "
             "devam et.",
        soon="Yakında App Store'da", cta="App Store'dan indir",
        note="iPhone ve iPad · yatay · internetsiz oynanır",
        nav_features="Özellikler", nav_support="Destek",
        pic_alt="Ağaçların ve dağların önünde bir milyon limonluk yığın ve kalan limonu sayan tabela",
        pic_cap="Oyunun başında yığın: 1.000.000 limon",
        features=[
            ("🍋", "Gerçekten eriyen bir yığın", "Aldığın her limon dağdan eksilir. Kazdıkça yamaçların kaydığını görürsün."),
            ("🔪", "Kendi ellerinle çalış", "Limonları taşı, tahtada kes, suyunu sık ve bardakları birinci şahıs gözünden doldur."),
            ("🏖️", "Kumsaldaki müşteriler", "Sen çalışırken insanlar tezgâha uğrar. Bardakları doldur, taşı ve sat; kimse acele ettirmez."),
            ("🧺", "52 yükseltme", "Kum kovasından kürekli römorka, el sıkacağından fabrika presine: sırada hep yeni bir alet var."),
            ("⚙️", "İşi makinelere bırak", "Kepçe çarkları kazar, üç banda kadar taşır, presler sıkar, tanker limonatayı götürür."),
            ("🎆", "13 hedef", "İlk bin limondan son limona kadar havai fişek ve ödül."),
            ("🏁", "Gerçek bir son", "Son limon bitince kumsalda kutlama başlar; istersen baştan başlayıp süreni geçmeye çalışırsın."),
            ("🏆", "Dünya sıralaması", "En hızlı bitirişini ve topladığın limonları Game Center'da karşılaştır."),
            ("📴", "İnternetsiz oynanır", "Hesap ya da bağlantı gerekmez."),
        ],
        gallery_h="Oyundan görüntüler", guides_h="Rehberler",
        guides=[("/millionlemons/tr/sss/", "Million Lemons SSS"), ("/millionlemons/tr/baslangic-rehberi/", "Başlangıç rehberi: 10 ipucu"), ("/millionlemons/tr/tum-yukseltmeler/", "52 yükseltmenin tamamı"),
                ("/millionlemons/tr/too-many-lemons-benzeri-oyunlar/", "iPhone için Too Many Lemons benzeri oyunlar"), ("/millionlemons/tr/en-iyi-incremental-oyunlar/", "iPhone için en iyi incremental oyunlar")],
        gallery=[("scoop", "Limonları kovaya doldur"), ("press", "Elinle sık"), ("serve", "Buz gibi limonata sat"), ("machines", "Yürüyüş yolunda sıra sıra pres"),
                 ("belts", "Üç bant yığını kazıyor"), ("stand", "Tezgâhın yanında ilk presler"), ("tr-shop", "Yükseltme mağazası"), ("tanker", "Tanker limonatayı götürüyor")],
        day_kicker="Nasıl oynanır", day_h="İki limondan limonata fabrikasına.",
        steps=[("Topla", "Yığına yürü, taşıyabildiğin kadar limon al."),
               ("Sık", "Tahtada kes, suyunu sürahiye sık."),
               ("Sat", "Bardakları doldur, tezgâhta servis yap, parayı topla."),
               ("Büyüt", "Kumsal temizlenene kadar yükseltme ve makine al.")],
        support_h="Destek",
        contact="Bir hata, bir fikir ya da bir soru mu var? {mail} adresine yaz. Lütfen cihaz modelini ve iOS sürümünü de ekle. Her mesajı okuyoruz.",
        faq=[
            ("Nereden indirilir?", "Million Lemons, iPhone ve iPad için App Store'da (iOS 18 ve sonrası)."),
            ("Reklam var mı?", "1.1 sürümünden itibaren denemede yaklaşık on dakikalık oynanışta bir tam ekran reklam çıkar; oyunu açtıktan sonraki ilk üç dakikada hiç çıkmaz. Herhangi bir satın alma reklamları tamamen kaldırır. Küçük bir kare de kendi diğer oyunlarımızı gösterir; tam oyunda bu yalnız ana menüde durur."),
            ("Deneme sürümü var mı?", "Evet. Oyunun ilk bölümü denemedir ve süre sınırı yoktur: tezgâhta her işi elle yaptığın ilk yarım saat kadar. "
             "Tek seferlik bir satın alma, bütün makineleriyle tam oyunu açar. Abonelik yoktur."),
            ("Deluxe'te ne var?", "Tam oyuna ek olarak seninle gelen bir köpek ve bir papağan, altın presler ve tezgâh renkleri. Bu "
             "ekstralar yalnız görünüm içindir, sıralamada avantaj sağlamaz. Tam oyunu aldıysan Deluxe'e yükseltebilirsin."),
            ("Satın alımımı nasıl geri yüklerim?", "Ayarları aç, Tam Oyun ve Geri Yükle'ye gir, Satın Alımları Geri Yükle'yi seç."),
            ("İnternetsiz oynanır mı?", "Evet. Yalnız iCloud ve Game Center bağlantı ister."),
            ("Ne kadar sürer?", "Baştan sona yaklaşık iki üç saat. En iyi süren saklanır."),
            ("Oyunun sonu var mı?", "Evet. 1.000.000 limonun hepsi bitince oyun biter. Sonra kumsalda gezmeye devam edebilir ya da baştan "
             "başlayıp daha hızlı bitirmeyi deneyebilirsin."),
            ("İlerlemem yeni cihaza geçer mi?", "Evet, aynı Apple Hesabı ile giriş yapınca kendi iCloud'un üzerinden geçer."),
            ("Cihazım ısınıyor, ne yapabilirim?", "Oyunun ayarlarından Güç Tasarrufu Modu'nu aç. Oyunu saniyede 30 kareyle sınırlar; "
             "cihaz çok ısınınca kendiliğinden de açılır."),
            ("Baştan nasıl başlarım?", "Dişli düğmesiyle ayarları aç ve Baştan Başla'yı seç. En iyi süren saklanır."),
            ("Sıralamadaki yerimi göremiyorum.", "iOS Ayarlar uygulamasından Game Center'a giriş yapıp oyunu yeniden aç. En hızlı bitiriş, "
             "kumsalı bir kez temizledikten sonra görünür."),
            ("Hangi dilleri destekliyor?", "23 dil; aralarında Türkçe, İngilizce, Almanca, Fransızca, İspanyolca, Japonca, Korece, Çince ve Arapça var. Tam liste <a href=\"/millionlemons/tr/sss/\">SSS sayfasında</a>."),
            ("Hangi verileri topluyor?", "Yalnız anonim kullanım istatistikleri; hesap ve izleme yok. Hepsi "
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
        "alternateName": [SHORT, "Million Lemons game", "1 Million Lemons"], "operatingSystem": "iOS 18 or later",
        "applicationCategory": "GameApplication", "applicationSubCategory": "Simulation", "genre": ["Incremental", "Simulation", "Casual"], "softwareVersion": "1.0", "contentRating": "4+",
        "screenshot": [f"https://hyapps.app/millionlemons/img/{n}.jpg" for n, _ in t["gallery"]],
        "description": t["desc"], "url": canonical, "inLanguage": lang, "availableLanguage": ["en", "ar", "zh-Hans", "zh-Hant", "da", "nl", "fi", "fr", "de", "he", "id", "it", "ja", "ko", "nb", "pl", "pt-BR", "ru", "es", "sv", "th", "tr", "vi"],
        "image": "https://hyapps.app/millionlemons/img/icon.png",
        "gamePlatform": ["iPhone", "iPad"], "playMode": "SinglePlayer", "numberOfPlayers": {"@type": "QuantitativeValue", "value": 1},
        "keywords": ("lemonade stand game, lemon game, first-person incremental game, satisfying game, automation, factory, offline game"
                     if lang == "en" else "limonata oyunu, limon oyunu, birinci şahıs incremental oyun, rahatlatıcı oyun, otomasyon, fabrika, internetsiz oyun"),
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
  <meta name="theme-color" content="#fffbe6">
  <link rel="canonical" href="{canonical}">
  <link rel="alternate" hreflang="en" href="https://hyapps.app/millionlemons/">
  <link rel="alternate" hreflang="tr" href="https://hyapps.app/millionlemons/tr/">
  <link rel="alternate" hreflang="x-default" href="https://hyapps.app/millionlemons/">{itunes}
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="HY Apps">
  <meta property="og:title" content="{e(t["title"])}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:image" content="https://hyapps.app/assets/og/millionlemons-{lang}.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:url" content="{canonical}">
  <meta property="og:locale" content="{"en_US" if lang == "en" else "tr_TR"}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="alternate" type="application/rss+xml" title="HY Apps" href="{"/tr/feed.xml" if lang == "tr" else "/feed.xml"}">
  <link rel="icon" href="/millionlemons/img/icon.png">
  <link rel="apple-touch-icon" href="/millionlemons/img/icon.png">
  <link rel="stylesheet" href="/millionlemons/millionlemons.css">
  <script type="application/ld+json">{json.dumps(app_ld, ensure_ascii=False)}</script>
  <script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
  {ANALYTICS}
</head>
<body>
<header class="bar">
  <a class="brand" href="./"><img src="{i}icon.png" alt="" width="28" height="28">Million Lemons</a>
  <nav><a href="#features">{t["nav_features"]}</a><a href="#support">{t["nav_support"]}</a>
    <span class="lang"><a href="{en_href}" hreflang="en" lang="en"{en_on}>EN</a><a href="{tr_href}" hreflang="tr" lang="tr"{tr_on}>TR</a></span></nav>
</header>

<section class="hero">
  <img class="icon" src="{i}icon.png" alt="Million Lemons app icon" width="112" height="112">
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


write("millionlemons/privacy.html", privacy())
write("millionlemons/index.html", page(T["en"]))
write("millionlemons/tr/index.html", page(T["tr"]))
