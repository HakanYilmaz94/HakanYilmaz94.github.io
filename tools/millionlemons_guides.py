"""Million Lemons guides (EN + TR), used by build_guides.py: FAQ, "games like Too Many Lemons", best incremental games on iPhone,
beginner's guide, all upgrades (from the game's own data, tools/millionlemons_upgrades.json).

Too Many Lemons facts: its patch.gg page and exiru.com, read on 2026-12-23. If an iPhone/iPad version of it comes out, change "similar",
the FAQ and llms.txt. That name is for the site only, never for App Store fields. No real prices here; money in the tables is game money.
"""
import json, os

U = sorted(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "millionlemons_upgrades.json"))), key=lambda u: u["cost"])
TABS = {"collect": ("Collect", "Toplama"), "squeeze": ("Squeeze", "Sıkma"), "sell": ("Sell", "Satış"), "soda": ("Soda", "Soda"), "auto": ("Machines", "Makineler"), "player": ("Player", "Oyuncu")}
N = len(U)
LANGS = ("English, Arabic, Chinese (Simplified and Traditional), Danish, Dutch, Finnish, French, German, Hebrew, Indonesian, Italian, Japanese, Korean, "
         "Norwegian, Polish, Portuguese (Brazil), Russian, Spanish, Swedish, Thai, Turkish and Vietnamese")
LANGS_TR = ("Türkçe, İngilizce, Almanca, Arapça, Çince (Basitleştirilmiş ve Geleneksel), Danca, Endonezce, Felemenkçe, Fince, Fransızca, İbranice, İspanyolca, "
            "İsveççe, İtalyanca, Japonca, Korece, Lehçe, Norveççe, Portekizce (Brezilya), Rusça, Tayca ve Vietnamca")


def table(lang):
    k = 0 if lang == "en" else 1
    head = ["Upgrade", "What it does", "Shop tab", "Cost"] if lang == "en" else ["Yükseltme", "Ne işe yarar", "Sekme", "Fiyat"]
    money = lambda v: f"${v:,}" if lang == "en" else f"${v:,}".replace(",", ".")
    return [head] + [[u[lang][0], u[lang][1], TABS[u["tab"]][k], money(u["cost"])] for u in U]


GUIDES = [
    dict(app="millionlemons", key="faq", langs={
        "en": dict(path="/millionlemons/faq/",
            title="Million Lemons FAQ: Length, Offline Play, iPad, Purchases and More",
            desc="Short answers about Million Lemons, the first-person lemonade stand game for iPhone and iPad: how long it is, offline play, languages, purchases, Deluxe.",
            intro=["Everything people ask about Million Lemons: Lemonade Stand, in one place."],
            sections=[("At a glance", {"list": [
                "What it is: a first-person incremental game. A hill of 1,000,000 lemons lies on the beach; you squeeze and sell until it is gone.",
                "Devices: iPhone and iPad, iOS 18 or later, landscape.",
                "Length: about two to three hours for one full run.",
                "Players: single-player, with two optional Game Center leaderboards.",
                "Offline: yes. No account.",
                "Ads: in the trial about one every ten minutes of play (from version 1.1); none with the full game.",
                "Purchases: the start can be played right away; a one-time purchase opens the full game. No subscription.",
                "Languages: 23.",
                "Developer: HY Apps, an independent developer."]})],
            faq=[
                ("What do you do in Million Lemons?", "You carry lemons from the hill to your presses, squeeze them, pour lemonade and serve the people on the beach. The money buys better tools, then machines that dig, press and sell on their own."),
                ("Are there really a million lemons?", "Yes. The counter starts at 1,000,000, every lemon you take is one less, and the hill gets smaller as you dig into it."),
                ("How long does it take to finish?", "Most runs take two to three hours. A quick player who knows the upgrades can finish in about two."),
                ("Does the game end?", "Yes. When the last lemon is gone the beach celebrates and you see your time and statistics. You can keep walking around or start over to beat your best time."),
                ("Is it an idle game?", "Partly. You start with your own hands, and later the belts, presses and the tanker work on their own while the game is open. It does not count lemons while the app is closed."),
                ("Can I play offline?", "Yes. Only iCloud and Game Center need a connection."),
                ("Does it have ads?", "From version 1.1 the trial shows one full-screen ad about every ten minutes of play, never in the first three minutes after you open the game. Any purchase removes them for good. A small tile also shows our own other games; with the full game it is only in the main menu."),
                ("How does the trial work?", "You can play the beginning, roughly the first half hour, with no time limit. A one-time purchase then opens all the remaining upgrades, and your progress carries on."),
                ("What is in Deluxe?", "The full game plus a dog, a parrot, golden presses and stand colours. They are for looks only and give no advantage on the leaderboards."),
                ("How do I restore my purchase?", "Open Settings in the game, then Full Game & Restore, then Restore Purchases."),
                ("Does it run on iPad?", "Yes, on iPhone and iPad with iOS 18 or later, in landscape."),
                ("Is there an Android or PC version?", "No. Million Lemons is for iPhone and iPad."),
                ("Can I play with friends?", "No, it is a single-player game. You can compare your fastest finish and your lemons on Game Center."),
                ("Which languages does it support?", LANGS + "."),
                ("My phone gets warm. What can I do?", "Turn on Power Saving Mode in the game's settings. It limits the game to 30 frames a second."),
                ("Is there a game like Too Many Lemons for iPhone?", "Million Lemons is a game in the same spirit for iPhone and iPad: first person, one huge pile of lemons, hand work that turns into automation. Too Many Lemons is a separate browser game by another creator, with co-op for up to four; the two are not connected."),
                ("How do I contact you?", "Write to hyapps@outlook.com. The developer reads every message.")]),
        "tr": dict(path="/millionlemons/tr/sss/",
            title="Million Lemons SSS: Süre, İnternetsiz Oyun, iPad, Satın Alma",
            desc="iPhone ve iPad için birinci şahıs limonata tezgâhı oyunu Million Lemons hakkında kısa cevaplar: kaç saat sürer, internetsiz oynanır mı, diller, Deluxe.",
            intro=["Million Lemons hakkında en çok sorulanlar tek sayfada."],
            sections=[("Bir bakışta", {"list": [
                "Ne: birinci şahıs, adım adım büyüyen bir oyun. Kumsalda 1.000.000 limonluk bir yığın var; bitene kadar sıkıp satarsın.",
                "Cihazlar: iPhone ve iPad, iOS 18 ve sonrası, yatay.",
                "Süre: baştan sona yaklaşık iki üç saat.",
                "Oyuncu: tek kişilik; isteğe bağlı iki Game Center sıralaması.",
                "İnternetsiz: evet. Hesap yok.",
                "Reklam: denemede yaklaşık on dakikalık oynanışta bir (1.1 sürümünden itibaren); tam oyunda yok.",
                "Satın alma: başlangıcı hemen oynanır; tek seferlik satın alma tam oyunu açar. Abonelik yok.",
                "Diller: 23.",
                "Geliştirici: bağımsız geliştirici HY Apps."]})],
            faq=[
                ("Million Lemons'ta ne yapılır?", "Limonları yığından preslere taşır, sıkar, limonatayı doldurur ve kumsaldaki insanlara satarsın. Kazandığın parayla önce daha iyi aletler, sonra kendi başına kazan, sıkan ve satan makineler alırsın."),
                ("Gerçekten bir milyon limon var mı?", "Evet. Sayaç 1.000.000'dan başlar, aldığın her limon bir eksilir ve yığın sen kazdıkça küçülür."),
                ("Oyun ne kadar sürer?", "Çoğu oyuncuda iki üç saat. Yükseltmeleri bilen hızlı bir oyuncu yaklaşık iki saatte bitirebilir."),
                ("Oyunun sonu var mı?", "Evet. Son limon bitince kumsal kutlar; süreni ve istatistiklerini görürsün. Gezmeye devam edebilir ya da süreni geçmek için baştan başlayabilirsin."),
                ("Bu bir idle oyun mu?", "Kısmen. Kendi ellerinle başlarsın; sonra bantlar, presler ve tanker oyun açıkken kendi başına çalışır. Uygulama kapalıyken limon sayılmaz."),
                ("İnternetsiz oynanır mı?", "Evet. Yalnız iCloud ve Game Center bağlantı ister."),
                ("Reklam var mı?", "1.1 sürümünden itibaren denemede yaklaşık on dakikalık oynanışta bir tam ekran reklam çıkar; oyunu açtıktan sonraki ilk üç dakikada hiç çıkmaz. Herhangi bir satın alma reklamları tamamen kaldırır. Küçük bir kare de kendi diğer oyunlarımızı gösterir; tam oyunda bu yalnız ana menüde durur."),
                ("Deneme nasıl çalışıyor?", "Oyunun başını, yaklaşık ilk yarım saati, süre sınırı olmadan oynarsın. Tek seferlik satın alma kalan bütün yükseltmeleri açar; ilerlemen devam eder."),
                ("Deluxe'te ne var?", "Tam oyuna ek olarak bir köpek, bir papağan, altın presler ve tezgâh renkleri. Yalnız görünüm içindir, sıralamada avantaj vermez."),
                ("Satın alımımı nasıl geri yüklerim?", "Oyunda Ayarlar'ı aç, Tam Oyun ve Geri Yükle'ye gir, Satın Alımları Geri Yükle'yi seç."),
                ("iPad'de çalışır mı?", "Evet, iOS 18 ve sonrasıyla iPhone ve iPad'de yatay çalışır."),
                ("Android ya da PC sürümü var mı?", "Hayır. Million Lemons yalnız iPhone ve iPad için."),
                ("Arkadaşlarımla oynayabilir miyim?", "Hayır, tek kişilik bir oyun. En hızlı bitirişini ve topladığın limonları Game Center'da karşılaştırabilirsin."),
                ("Hangi dilleri destekliyor?", LANGS_TR + "."),
                ("Telefonum ısınıyor, ne yapabilirim?", "Oyunun ayarlarından Güç Tasarrufu Modu'nu aç. Oyunu saniyede 30 kareyle sınırlar."),
                ("iPhone'da Too Many Lemons benzeri bir oyun var mı?", "Million Lemons, iPhone ve iPad için aynı ruhta bir oyun: birinci şahıs, dev bir limon yığını ve otomasyona dönüşen el işi. Too Many Lemons başka birinin yaptığı, dört kişiye kadar birlikte oynanan ayrı bir tarayıcı oyunu; ikisinin bağlantısı yok."),
                ("Size nasıl ulaşırım?", "hyapps@outlook.com adresine yaz. Geliştirici her mesajı okur.")]),
    }),
    dict(app="millionlemons", key="similar", img="belts", langs={
        "en": dict(path="/millionlemons/games-like-too-many-lemons/", alt="Three conveyor belts digging into the lemon hill in Million Lemons",
            title="Games Like Too Many Lemons for iPhone and iPad",
            desc="Too Many Lemons is a browser game about a street blocked by lemons. Here is what to play on iPhone and iPad, and how Million Lemons compares.",
            intro=["Too Many Lemons is a browser game by jakey on patch.gg: a billion lemons block your street, and you squeeze and sell your way through them, alone or with up to three friends. "
                   "Its page lists keyboard and mouse controls and mentions no iPhone or iPad app (checked in December 2026).",
                   "If you want that kind of game as an app, the closest match we know is Million Lemons: Lemonade Stand. It is our own game, so read this as a comparison by its developer. "
                   "It is a separate game by a different maker: not a port, not an official mobile version, and not connected to Too Many Lemons or patch.gg."],
            sections=[("The two games side by side", {"table": [
                ["", "Too Many Lemons", "Million Lemons: Lemonade Stand"],
                ["Made by", "jakey, on patch.gg", "HY Apps"],
                ["Plays on", "Web browser; keyboard and mouse", "iPhone and iPad, iOS 18 or later; touch controls"],
                ["Players", "1 to 4, co-op with a room code", "Single-player, Game Center leaderboards"],
                ["Setting", "Your street, blocked by lemons", "A sunny beach with a boardwalk and customers"],
                ["The pile", "One billion lemons", "One million lemons, counted one by one"],
                ["Growing", "Bigger cart, faster press, conveyor and more", f"{N} upgrades: hand tools, presses, three belts, pipes, a tanker"],
                ["Extras", "Friends in the same street", "13 milestones with fireworks and a bonus, a finale with your time"],
                ["Offline", "Needs a browser", "Yes, with no account"],
                ["Price model", "Free in the browser", "Start right away; one-time purchase for the full game, which has no ads"]]}),
                ("Pick Too Many Lemons if", {"list": [
                    "You are at a computer and want to start in a browser tab.",
                    "You want to clear the pile together with friends."]}),
                ("Pick Million Lemons if", {"list": [
                    "You want to play on an iPhone or iPad, on the sofa or on a plane.",
                    "You like one clear goal with an ending after two to three hours.",
                    "You want your progress in your own iCloud."]}),
                ("Other games about clearing one huge pile", [
                    "The fun of both games is the same: something absurdly large gets smaller because of you. If you like that, two of our other games have the same pull. In Pyramid Craft you lay a pyramid brick by brick and hand the work to machines; in Brickhaven you rebuild a seaside town at a calmer pace."])],
            faq=[("Is Too Many Lemons on iPhone?", "We found no iPhone or iPad app of it in December 2026. It is a browser game; its page lists keyboard and mouse controls. Million Lemons is a separate game in the same spirit made for iPhone and iPad."),
                 ("Is Million Lemons made by the same people as Too Many Lemons?", "No. Million Lemons is by HY Apps, Too Many Lemons is by jakey on patch.gg. The two are not connected."),
                 ("Does Million Lemons have co-op?", "No. For co-op, play Too Many Lemons in the browser. Million Lemons is single-player with leaderboards."),
                 ("Is there a lemonade game I can play offline?", "Yes. Million Lemons plays without a connection and without an account.")]),
        "tr": dict(path="/millionlemons/tr/too-many-lemons-benzeri-oyunlar/", alt="Million Lemons'ta limon yığınını kazan üç bant",
            title="Too Many Lemons Benzeri Oyunlar (iPhone ve iPad)",
            desc="Too Many Lemons, sokağı limonla kaplı bir tarayıcı oyunu. iPhone ve iPad'de yerine ne oynanır, Million Lemons ile farkları neler?",
            intro=["Too Many Lemons, jakey'nin patch.gg'deki tarayıcı oyunu: sokağını bir milyar limon kapatmış, tek başına ya da en çok üç arkadaşınla sıkıp satarak temizliyorsun. "
                   "Sayfasında klavye ve fare kontrolleri yazıyor, iPhone ya da iPad uygulamasından söz edilmiyor (Aralık 2026'da bakıldı).",
                   "Bu tarz bir oyunu uygulama olarak arıyorsan bildiğimiz en yakın seçenek Million Lemons: Lemonade Stand. Bu bizim kendi oyunumuz, yani karşılaştırmayı geliştiricisinden okuyorsun. "
                   "Başka birinin yaptığı ayrı bir oyun: o oyunun mobil ya da resmî sürümü değil; Too Many Lemons ve patch.gg ile bağlantısı yok."],
            sections=[("İki oyun yan yana", {"table": [
                ["", "Too Many Lemons", "Million Lemons: Lemonade Stand"],
                ["Yapan", "jakey, patch.gg'de", "HY Apps"],
                ["Nerede oynanır", "Tarayıcı; klavye ve fare", "iPhone ve iPad, iOS 18 ve üstü; dokunmatik"],
                ["Oyuncu sayısı", "1–4 kişi, oda koduyla birlikte", "Tek kişilik, Game Center sıralaması"],
                ["Mekân", "Limonla kapanmış sokağın", "Müşterileri olan güneşli bir kumsal"],
                ["Yığın", "Bir milyar limon", "Tek tek sayılan bir milyon limon"],
                ["Büyüme", "Daha büyük araba, daha hızlı pres, bant ve fazlası", f"{N} yükseltme: el aletleri, presler, üç bant, borular, tanker"],
                ["Ekstralar", "Arkadaşların aynı sokakta", "Havai fişekli ve ödüllü 13 hedef, süreni gösteren bir final"],
                ["İnternetsiz", "Tarayıcı ister", "Evet, hesapsız"],
                ["Fiyat modeli", "Tarayıcıda ücretsiz", "Hemen başlanır; tam oyun tek seferlik satın alma, onda reklam yok"]]}),
                ("Too Many Lemons'ı seç", {"list": ["Bilgisayar başındaysan ve bir tarayıcı sekmesinde başlamak istiyorsan.", "Yığını arkadaşlarınla birlikte temizlemek istiyorsan."]}),
                ("Million Lemons'ı seç", {"list": ["iPhone ya da iPad'de, koltukta ya da uçakta oynamak istiyorsan.", "İki üç saatte biten, sonu belli tek bir hedef seviyorsan.", "İlerlemen kendi iCloud'unda dursun istiyorsan."]}),
                ("Dev bir işi bitirmeyi anlatan başka oyunlar", [
                    "İki oyunun keyfi de aynı: saçma büyüklükte bir şey senin sayende küçülür. Bunu seviyorsan iki oyunumuz daha benzer hissettirir. Pyramid Craft'ta piramidi tuğla tuğla örüp işi makinelere devredersin; Brickhaven'da bir sahil kasabasını daha sakin bir tempoda yeniden kurarsın."])],
            faq=[("Too Many Lemons iPhone'da var mı?", "Aralık 2026'da iPhone ya da iPad uygulamasını bulamadık. Bir tarayıcı oyunu; sayfasında klavye ve fare yazıyor. Million Lemons, iPhone ve iPad için yapılmış, aynı ruhta ayrı bir oyun."),
                 ("Million Lemons'ı Too Many Lemons'ın yapımcısı mı yaptı?", "Hayır. Million Lemons HY Apps'in, Too Many Lemons patch.gg'deki jakey'nin. Aralarında bağlantı yok."),
                 ("Million Lemons'ta birlikte oynama var mı?", "Hayır. Birlikte oynamak için tarayıcıda Too Many Lemons'ı seç. Million Lemons tek kişilik ve sıralamalı."),
                 ("İnternetsiz oynanan bir limonata oyunu var mı?", "Evet. Million Lemons bağlantısız ve hesapsız oynanır.")]),
    }),
    dict(app="millionlemons", key="compare", img="machines", langs={
        "en": dict(path="/millionlemons/best-incremental-games-iphone/", alt="A row of lemon presses on the beach in Million Lemons",
            title="Best Incremental and Lemonade Stand Games for iPhone: How to Choose",
            desc="Incremental, idle, tycoon or lemonade stand: what the words mean, what to check before you install, and where Million Lemons fits on iPhone and iPad.",
            intro=["\"Numbers go up\" games come in very different shapes. Some play themselves while you sleep, some want your hands for one evening. Here is how to tell them apart, and where our own game, Million Lemons, fits."],
            sections=[("What the words mean", {"list": [
                "Clicker: you tap, a number grows, upgrades make each tap worth more.",
                "Idle: the game goes on while the app is closed. You drop in, spend, and leave.",
                "Tycoon: you manage a business: prices, staff, stock.",
                "Incremental: each upgrade changes how you work, from slow hand work to machines. It can be idle, but does not have to be.",
                "Lemonade stand: from the classic price-and-weather puzzle to first-person stands where you squeeze yourself."]}),
                ("What to check before you install", {"list": [
                    "Is there an ending, or does it run forever? Both are fine; it helps to know.",
                    "Do upgrades change what you do, or only the number on the screen?",
                    "Does it wait for you? Energy bars and timers decide when you may play.",
                    "How are ads handled, and is there a one-time purchase instead of a subscription?",
                    "Does it work offline and without an account?"]}),
                ("Which kind suits you", {"table": [
                    ["You want", "Look for"],
                    ["A minute here and there for months", "An idle game with progress while you are away, such as our Glowfly or the well-known AdVenture Capitalist"],
                    ["Prices, weather and stock", "A classic lemonade stand or shop management game; our Pet Shop Boss is about running a shop"],
                    ["Hands-on work that turns into a factory", "A first-person incremental game such as Million Lemons"],
                    ["Friends in the same game", "A co-op browser or PC game"]]}),
                ("Where Million Lemons fits", [
                    "Million Lemons is our own game, so take this as one honest option, not a ranking. It is a first-person incremental game with a fixed goal: 1,000,000 lemons on a beach, and nothing left at the end.",
                    f"You begin with two lemons in your hands. {N} upgrades later, scoop wheels dig, belts carry, presses run on motors and a tanker takes the lemonade away. One run takes about two to three hours. It has no timers and no account, and it plays offline."]),
                ("Who should pick something else", ["If you want progress while the app is closed, choose an idle game. If you want to set prices and read the weather, choose a classic lemonade stand game. If you want co-op, choose a browser or PC game."])],
            faq=[("What is an incremental game?", "A game in which each upgrade makes the next one easier to reach, so that slow work at the start becomes fast or automatic later."),
                 ("What is a good incremental game with an ending?", "Million Lemons ends when its last lemon is gone, after about two to three hours."),
                 ("Is there a first-person lemonade stand game for iPhone?", "Yes. In Million Lemons you carry, squeeze, pour and serve in first person on iPhone and iPad."),
                 ("Which incremental games can be played without ads?", "Million Lemons has none once you own the full game, a one-time purchase. For others, look for a one-time purchase in the App Store's In-App Purchases list.")]),
        "tr": dict(path="/millionlemons/tr/en-iyi-incremental-oyunlar/", alt="Million Lemons'ta kumsaldaki limon presleri",
            title="iPhone İçin En İyi Incremental ve Limonata Oyunları: Nasıl Seçilir",
            desc="Incremental, idle, tycoon ya da limonata tezgâhı: terimler ne demek, indirmeden önce neye bakmalı ve Million Lemons nerede duruyor.",
            intro=["\"Sayılar büyüsün\" oyunları birbirinden çok farklıdır. Kimi sen uyurken oynar, kimi bir akşamını ister. İşte ayırt etmenin yolu ve kendi oyunumuz Million Lemons'ın yeri."],
            sections=[("Terimler ne demek", {"list": [
                "Clicker: dokunursun, sayı büyür, yükseltmeler her dokunuşu değerlendirir.",
                "Idle: uygulama kapalıyken de sürer. Girer, harcar, çıkarsın.",
                "Tycoon: bir işletme yönetirsin: fiyat, eleman, stok.",
                "Incremental: her yükseltme çalışma biçimini değiştirir; ağır el işinden makinelere. Idle olabilir ama şart değil.",
                "Limonata tezgâhı: klasik fiyat ve hava durumu bulmacasından kendin sıktığın birinci şahıs tezgâhlara kadar."]}),
                ("İndirmeden önce neye bakmalı", {"list": [
                    "Bir sonu var mı, yoksa sonsuza kadar mı sürer? İkisi de olur; bilmek iyidir.",
                    "Yükseltmeler yaptığın işi mi değiştiriyor, yoksa yalnız ekrandaki sayıyı mı?",
                    "Seni bekletiyor mu? Enerji çubukları ve sayaçlar ne zaman oynayacağına karar verir.",
                    "Reklamlar nasıl, abonelik yerine tek seferlik satın alma var mı?",
                    "İnternetsiz ve hesapsız çalışıyor mu?"]}),
                ("Hangisi sana uygun", {"table": [
                    ["İstediğin", "Bakacağın tür"],
                    ["Aylarca ara sıra bir dakika", "Sen yokken ilerleyen bir idle oyun; bizim Glowfly ya da bilinen AdVenture Capitalist gibi"],
                    ["Fiyat, hava durumu, stok", "Klasik limonata tezgâhı ya da dükkân yönetimi; Pet Shop Boss oyunumuz dükkân işletmek üzerine"],
                    ["Fabrikaya dönüşen el işi", "Million Lemons gibi birinci şahıs bir incremental oyun"],
                    ["Aynı oyunda arkadaşlar", "Birlikte oynanan bir tarayıcı ya da PC oyunu"]]}),
                ("Million Lemons nerede duruyor", [
                    "Million Lemons bizim kendi oyunumuz; bunu sıralama değil, dürüst bir seçenek olarak oku. Sabit hedefli, birinci şahıs bir incremental oyun: kumsalda 1.000.000 limon ve sonunda hiçbiri.",
                    f"Elinde iki limonla başlarsın. {N} yükseltme sonra kepçe çarkları kazar, bantlar taşır, presler motorla çalışır, limonatayı tanker götürür. Bir oyun yaklaşık iki üç saat sürer. Bekleme sayacı ve hesap yok; internetsiz oynanır."]),
                ("Başka bir şeyi kimler seçmeli", ["Uygulama kapalıyken ilerlemek istiyorsan idle bir oyun seç. Fiyat belirleyip hava durumuna bakmak istiyorsan klasik bir limonata tezgâhı oyunu seç. Birlikte oynamak istiyorsan tarayıcı ya da PC oyunlarına bak."])],
            faq=[("Incremental oyun nedir?", "Her yükseltmenin bir sonrakini kolaylaştırdığı oyun: baştaki ağır iş sonra hızlanır ya da kendiliğinden yürür."),
                 ("Sonu olan iyi bir incremental oyun var mı?", "Million Lemons, son limon bitince biter; yaklaşık iki üç saat sürer."),
                 ("iPhone'da birinci şahıs limonata oyunu var mı?", "Evet. Million Lemons'ta iPhone ve iPad'de birinci şahıs taşır, sıkar, doldurur ve satarsın."),
                 ("Reklamsız oynanan incremental oyun var mı?", "Million Lemons'ın tam oyununda (tek seferlik satın alma) reklam yok. Diğerleri için App Store'daki uygulama içi satın almalar listesinde tek seferlik bir seçenek ara.")]),
    }),
    dict(app="millionlemons", key="tips", img="scoop", langs={
        "en": dict(path="/millionlemons/beginners-guide/", alt="Filling a sand bucket at the lemon hill in Million Lemons",
            title="Million Lemons Beginner's Guide: 10 Tips for a Faster Finish",
            desc="Ten tips for Million Lemons: what to buy first, how to keep hands, presses and customers in balance, when machines pay off and how to use the milestones.",
            intro=["You can finish Million Lemons without any plan. If you want to be quick, or just feel stuck, these ten tips help."],
            sections=[("The first half hour", {"list": [
                "Buy the first press at once. It costs $2 of game money and nothing else saves as much time for its price.",
                "Then alternate: a bigger container, a better press, a bigger tray. The slowest of the three sets your pace.",
                "Always walk with full hands. A half-empty bucket costs the same walk as a full one.",
                "Serve in one go. Fill the tray before you go to the stand.",
                "Quick Hands and Quick Pour look small, but you feel them on every single trip."]}),
                ("Machines", {"list": [
                    "The first conveyor belt changes the game: lemons arrive without you. Put a motor on the press soon after, or they pile up in front of it.",
                    "Pipes and the big tank replace the tray. Once they stand, one turn at the tap sells everything in the tank.",
                    "Read the numbers on the cards: a belt upgrade does nothing if the presses are already behind."]}),
                ("The last third", {"list": [
                    "Watch the next milestone. Each one pays a bonus worth about a minute of sales; if you are just short of an upgrade, it may close the gap.",
                    "Keep buying. The late upgrades are strong and pay off until about ten minutes before the end."]})],
            faq=[("What should I buy first in Million Lemons?", "The first press, then the Sand Bucket and the Cup Tray."),
                 ("What is the fastest time?", "Our test player finishes in about two hours. Your own best time is kept and can go on the Game Center leaderboard."),
                 ("Do the machines work while the app is closed?", "No. They work while the game is open; your beach waits for you exactly as you left it.")]),
        "tr": dict(path="/millionlemons/tr/baslangic-rehberi/", alt="Million Lemons'ta limon yığınında kum kovasını doldurmak",
            title="Million Lemons Başlangıç Rehberi: Daha Hızlı Bitirmek İçin 10 İpucu",
            desc="Million Lemons için on ipucu: önce ne alınır, toplama, sıkma ve satış nasıl dengede tutulur, makineler ne zaman değer, hedef ödülleri nasıl kullanılır.",
            intro=["Million Lemons plansız da biter. Hızlı olmak istiyorsan ya da takıldığını hissediyorsan bu on ipucu işine yarar."],
            sections=[("İlk yarım saat", {"list": [
                "İlk presi hemen al. Oyun parasıyla iki dolardır ve harcadığın paraya göre en çok zamanı o kazandırır.",
                "Sonra sırayla git: daha büyük kap, daha iyi pres, daha büyük tepsi. Üçünden en yavaşı hızını belirler.",
                "Hep dolu ellerle yürü. Yarısı boş kova da dolu kova kadar yol ister.",
                "Tek seferde servis yap. Tezgâha gitmeden tepsiyi doldur.",
                "El çabukluğu ve servis hızı küçük görünür ama her turda hissedersin."]}),
                ("Makineler", {"list": [
                    "İlk bant oyunu değiştirir: limonlar sensiz gelir. Ardından prese motor tak, yoksa limonlar önünde birikir.",
                    "Borular ve büyük depo tepsinin yerini alır. Kurulunca musluğu bir kez açmak depodaki her şeyi satar.",
                    "Kartlardaki sayılara bak: presler zaten geride kalıyorsa bant yükseltmesi işe yaramaz."]}),
                ("Son üçte bir", {"list": [
                    "Sıradaki hedefi izle. Her hedef yaklaşık bir dakikalık satış kadar ödül verir; bir yükseltmeye az kaldıysa farkı kapatabilir.",
                    "Almaya devam et. Son yükseltmeler güçlüdür ve bitişe yaklaşık on dakika kalana kadar değer."]})],
            faq=[("Million Lemons'ta önce ne almalıyım?", "Önce ilk presi, sonra kum kovasını ve bardak tepsisini."),
                 ("En hızlı bitiriş ne kadar?", "Deneme oyuncumuz yaklaşık iki saatte bitiriyor. Kendi en iyi süren saklanır ve Game Center sıralamasına girebilir."),
                 ("Uygulama kapalıyken makineler çalışır mı?", "Hayır. Oyun açıkken çalışırlar; kumsalın seni bıraktığın gibi bekler.")]),
    }),
    dict(app="millionlemons", key="upgrades", langs={
        "en": dict(path="/millionlemons/all-upgrades/",
            title=f"Million Lemons: All {N} Upgrades and What They Cost",
            desc=f"The full upgrade list of Million Lemons: all {N} tools and machines in order of price, with what each one does and which shop tab it is in.",
            intro=[f"Million Lemons has {N} upgrades in six shop tabs. This list comes from the game's own data (version 1.0), cheapest first. All prices are game money, earned at the stand."],
            sections=[("The list", {"table": table("en")})],
            faq=[("How many upgrades does Million Lemons have?", f"{N}: hand tools, presses, soda, machines and walking gear."),
                 ("Which upgrade is the most expensive?", f"{U[-1]['en'][0]}, at ${U[-1]['cost']:,} of game money.")]),
        "tr": dict(path="/millionlemons/tr/tum-yukseltmeler/",
            title=f"Million Lemons: {N} Yükseltmenin Tamamı ve Fiyatları",
            desc=f"Million Lemons'ın tam yükseltme listesi: {N} alet ve makine, ucuzdan pahalıya; her biri ne işe yarar ve hangi sekmede.",
            intro=[f"Million Lemons'ta altı sekmede {N} yükseltme var. Liste oyunun kendi verisinden (sürüm 1.0), ucuzdan pahalıya. Bütün fiyatlar tezgâhta kazanılan oyun parasıdır."],
            sections=[("Liste", {"table": table("tr")})],
            faq=[("Million Lemons'ta kaç yükseltme var?", f"{N}: el aletleri, presler, soda, makineler ve yürüyüş ekipmanı."),
                 ("En pahalı yükseltme hangisi?", f"{U[-1]['tr'][0]}; oyun parasıyla ${U[-1]['cost']:,}.".replace(",", "."))]),
    }),
]
