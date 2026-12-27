"""Untangle the Cables guides (EN + TR), used by build_guides.py: FAQ, "games like Untangle the Internet", how to choose a cable /
tidying game, beginner's guide.

Untangle The Internet facts: its Steam page (app 5577160), Loudbox press release of 2026-12-23 (gamespress.com) and an App Store search,
all read on 2026-12-27. If Loudbox announces an iPhone/iPad version, or the App Store app of the same name changes, update "similar",
the FAQ and llms.txt. That name is for these site pages only: never in App Store fields, in the game, or on the landing page (which is
the App Store support page). Game facts: Packages/LineKit and Tools/strings of the game. No real prices here.
When the game goes live, the "not out yet" answers follow LIVE in build_untanglethecables.py.
"""
import os

LIVE = "\nLIVE = True" in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_untanglethecables.py")).read()
OUT_EN = "It is on the App Store for iPhone and iPad (iOS 18 or later)." if LIVE else "It is not out yet. It is coming to the App Store for iPhone and iPad (iOS 18 or later)."
OUT_TR = "iPhone ve iPad için App Store'da (iOS 18 ve sonrası)." if LIVE else "Henüz çıkmadı. Yakında iPhone ve iPad için App Store'da olacak (iOS 18 ve sonrası)."

GUIDES = [
    dict(app="untanglethecables", key="faq", langs={
        "en": dict(path="/untanglethecables/faq/",
            title="Untangle the Cables FAQ: Offline Play, iPad, Trial, Length and More",
            desc="Short answers about Untangle the Cables, the first-person cable game for iPhone and iPad: how it plays, trial, offline play, languages, Deluxe, contact.",
            intro=["Everything people ask about Untangle the Cables, in one place."],
            sections=[("At a glance", {"list": [
                "What it is: a first-person cable sorting game set in a 1950s telephone exchange after a storm.",
                "Goal: connect 1,500 cables to 100 boards in 5 wings and light up the city again.",
                "Devices: iPhone and iPad, iOS 18 or later, landscape. " + ("On the App Store." if LIVE else "Coming soon."),
                "Players: single-player, with two optional Game Center leaderboards and ten achievements.",
                "Offline: yes. No account.",
                "Ads: none.",
                "Purchases: the first 60 cables are the trial; a one-time purchase opens the rest. No subscription.",
                "Languages: 25, including English and Turkish.",
                "Developer: HY Apps, an independent developer."]})],
            faq=[
                ("What do you do in Untangle the Cables?", "You pull a cable out of a heap, read the tag in your hand, find that board and socket, plug it in, then go back for the other end. A finished line earns money and lights a few more windows in the city."),
                ("Where can I get it?", OUT_EN),
                ("Is there an Android or PC version?", "No. Untangle the Cables is made for iPhone and iPad."),
                ("Can I play offline?", "Yes. Only iCloud, Game Center and purchases need a connection."),
                ("Does it have ads?", "No."),
                ("How does the trial work?", "The first 60 cables are the trial, with the whole hall open and no time limit. A one-time purchase connects the rest, and your cables, money and upgrades stay."),
                ("Does the game end?", "Yes. When all 1,500 cables are connected the city says good morning. Then you can stroll through the bright hall or begin a new night with other wiring and your best time to beat."),
                ("Is it a puzzle game where you drag lines apart?", "No. It is a first-person game: you walk through a hall, carry real lengths of cable and look for the right socket. Knots are a small job on the side."),
                ("Can I play with friends?", "No, it is a single-player game. You can compare your fastest night and your cables on Game Center."),
                ("What are the upgrades?", "28 of them: softer shoes, a cable belt to carry more, a rake that coils up cables of one wing, a lamp that lights the right socket, roller skates and a ceiling carriage that lays cables by itself, among others."),
                ("What is in Deluxe?", "The whole city plus a cat or a dog, more halls, cable cloths, plugs and radio music, and a brass plate with your name. Looks and sound only, no advantage."),
                ("Which languages does it speak?", "25, among them English, Turkish, German, French, Spanish, Italian, Portuguese, Japanese, Korean and Chinese."),
                ("Is it the same game as Untangle the Internet?", "No. Untangle The Internet is a PC game by Loudbox. Untangle the Cables is a separate single-player game by HY Apps for iPhone and iPad, set in a 1950s telephone exchange. The two are not connected."),
                ("How do I contact you?", "Write to hyapps@outlook.com. The developer reads every message.")]),
        "tr": dict(path="/untanglethecables/tr/sss/",
            title="Untangle the Cables SSS: İnternetsiz Oyun, iPad, Deneme, Süre",
            desc="iPhone ve iPad için birinci şahıs kablo oyunu Untangle the Cables hakkında kısa cevaplar: nasıl oynanır, deneme, internetsiz oyun, diller, Deluxe.",
            intro=["Untangle the Cables hakkında en çok sorulanlar tek sayfada."],
            sections=[("Bir bakışta", {"list": [
                "Ne: fırtına sonrası 1950'lerden bir telefon santralinde geçen birinci şahıs kablo toplama oyunu.",
                "Amaç: 1500 kabloyu 5 kanattaki 100 panoya bağlayıp şehrin ışıklarını yeniden yakmak.",
                "Cihazlar: iPhone ve iPad, iOS 18 ve sonrası, yatay. " + ("App Store'da." if LIVE else "Yakında."),
                "Oyuncu: tek kişilik; isteğe bağlı iki Game Center sıralaması ve on başarım.",
                "İnternetsiz: evet. Hesap yok.",
                "Reklam: yok.",
                "Satın alma: ilk 60 kablo denemedir; tek seferlik satın alma kalanını açar. Abonelik yok.",
                "Diller: Türkçe ve İngilizce dahil 25 dil.",
                "Geliştirici: bağımsız geliştirici HY Apps."]})],
            faq=[
                ("Untangle the Cables'ta ne yapılır?", "Yığından bir kablo çeker, elindeki etiketi okur, o panoyu ve yuvayı bulup takar, sonra öbür ucu için geri dönersin. Biten hat para kazandırır ve şehirde birkaç pencere daha yakar."),
                ("Nereden indirilir?", OUT_TR),
                ("Android ya da PC sürümü var mı?", "Hayır. Untangle the Cables iPhone ve iPad için yapıldı."),
                ("İnternetsiz oynanır mı?", "Evet. Yalnız iCloud, Game Center ve satın almalar bağlantı ister."),
                ("Reklam var mı?", "Hayır."),
                ("Deneme nasıl çalışıyor?", "İlk 60 kablo denemedir; salonun tamamı açıktır ve süre sınırı yoktur. Tek seferlik satın alma kalanını açar; kabloların, paran ve yükseltmelerin durur."),
                ("Oyunun sonu var mı?", "Evet. 1500 kablonun hepsi bağlanınca şehir günaydın der. Sonra aydınlık salonda dolaşabilir ya da başka kablolarla, süreni geçmek için yeni bir geceye başlayabilirsin."),
                ("Çizgileri sürükleyip ayırdığın bulmacalardan mı?", "Hayır. Birinci şahıs bir oyun: salonda yürür, gerçek uzunlukta kablo taşır ve doğru yuvayı ararsın. Düğümler arada çıkan küçük bir iştir."),
                ("Arkadaşlarımla oynayabilir miyim?", "Hayır, tek kişilik. En hızlı geceni ve kablo sayını Game Center'da karşılaştırabilirsin."),
                ("Hangi yükseltmeler var?", "28 tane: rahat ayakkabı, daha çok kablo taşıtan kemer, aynı kanadın kablolarını sarmal yapan tırmık, doğru yuvayı yakan lamba, paten ve kabloları kendi kendine döşeyen tavan arabası bunlardan bazıları."),
                ("Deluxe'te ne var?", "Bütün şehir ve yanında bir kedi ya da köpek, başka salonlar, kablo kumaşları, fişler, radyo müzikleri ve adını taşıyan pirinç bir levha. Yalnız görünüm ve ses; avantaj yok."),
                ("Hangi dilleri destekliyor?", "Türkçe ve İngilizce dahil 25 dil."),
                ("Untangle the Internet ile aynı oyun mu?", "Hayır. Untangle The Internet, Loudbox'ın PC oyunu. Untangle the Cables ise HY Apps'in iPhone ve iPad için yaptığı, 1950'lerden bir telefon santralinde geçen ayrı ve tek kişilik bir oyun. İkisinin bağlantısı yok."),
                ("Size nasıl ulaşırım?", "hyapps@outlook.com adresine yaz. Geliştirici her mesajı okur.")]),
    }),
    dict(app="untanglethecables", key="similar", img="pile", langs={
        "en": dict(path="/untanglethecables/games-like-untangle-the-internet/", alt="A heap of coloured telephone cables on the wooden floor in Untangle the Cables",
            title="Games Like Untangle the Internet for iPhone and iPad",
            desc="Untangle The Internet is a PC game on Steam. Is there an iPhone version, what is similar on iPhone and iPad, and how does Untangle the Cables compare?",
            intro=["Untangle The Internet is a first-person PC game by Loudbox: every cable in the world lies in one heap on a data center floor, and you plug them back in, alone or with friends. "
                   "Its Steam page lists Windows and a release date of January 13, 2027, with a demo already available (checked on December 27, 2026).",
                   "If you want that kind of game on an iPhone or iPad, one option is Untangle the Cables. It is our own game, so read this as a comparison by its developer"
                   + (". " if LIVE else ", and it is not out yet: it is coming soon to the App Store. ")
                   + "It is a separate game by a different maker: not a port, not an official mobile version, and not connected to Loudbox or Untangle The Internet."],
            sections=[("Is Untangle the Internet on iPhone?", [
                    "Loudbox's announcement of December 23, 2026 names PC via Steam and no phone or tablet version.",
                    "The App Store does have an app with the same name (we saw it on December 27, 2026), listed under a seller name other than Loudbox. We found no statement from Loudbox about it. "
                    "If you are looking for the PC game's own studio, start from the game's Steam page and check the seller before you buy."]),
                ("The two games side by side", {"table": [
                    ["", "Untangle The Internet", "Untangle the Cables"],
                    ["Made by", "Loudbox", "HY Apps"],
                    ["Plays on", "Windows PC, on Steam", "iPhone and iPad, iOS 18 or later; touch controls"],
                    ["Release", "January 13, 2027; demo on Steam", "On the App Store" if LIVE else "Coming soon to the App Store"],
                    ["Players", "1 to 6, online co-op", "Single-player, Game Center leaderboards"],
                    ["Setting", "A huge data center", "A 1950s telephone exchange on a stormy night"],
                    ["The job", "Thousands of cables, to bring the internet back", "1,500 cables on 100 boards, to light up a city"],
                    ["Growing", "Tools and upgrades", "28 upgrades, from soft shoes to a ceiling carriage"],
                    ["Languages", "10, listed on Steam", "25, English and Turkish included"]]}),
                ("Pick Untangle The Internet if", {"list": [
                    "You play on a Windows PC.",
                    "You want to clear the heap together with friends."]}),
                ("Pick Untangle the Cables if", {"list": [
                    "You want to play on an iPhone or iPad, offline and without an account.",
                    "You like a clear goal with an ending, and a new night with other wiring after it.",
                    "You prefer brass, wood and old telephones to server racks."]}),
                ("Other games about clearing one huge mess", [
                    "The pull of both games is the same: something absurdly large gets tidy because of you. Two of our other iPhone and iPad games share it. In Million Lemons a hill of a million lemons shrinks to nothing; in Pyramid Craft you lay a pyramid brick by brick."])],
            faq=[("Is there an Untangle the Internet mobile version?", "Loudbox has announced the game for PC via Steam only, as of December 27, 2026. An App Store app with the same name is listed under a different seller. Untangle the Cables is a separate game for iPhone and iPad."),
                 ("Is Untangle the Cables made by the makers of Untangle the Internet?", "No. Untangle the Cables is by HY Apps, Untangle The Internet is by Loudbox. The two are not connected."),
                 ("What game is like Untangle the Internet on iPad?", "Untangle the Cables is a first-person game with the same kind of work, pulling cables from a heap and finding their sockets, made for iPhone and iPad. " + OUT_EN),
                 ("Does Untangle the Cables have co-op?", "No, it is single-player. For co-op, look at Untangle The Internet on PC, which lists online play for up to six.")]),
        "tr": dict(path="/untanglethecables/tr/untangle-the-internet-benzeri-oyunlar/", alt="Untangle the Cables'ta ahşap zeminde renkli telefon kablosu yığını",
            title="Untangle the Internet Benzeri Oyunlar (iPhone ve iPad)",
            desc="Untangle The Internet, Steam'de bir PC oyunu. iPhone sürümü var mı, iPhone ve iPad'de benzeri ne, Untangle the Cables ile farkları neler?",
            intro=["Untangle The Internet, Loudbox'ın birinci şahıs PC oyunu: dünyanın bütün kabloları bir veri merkezinin zeminine yığılmış, tek başına ya da arkadaşlarınla yerlerine takıyorsun. "
                   "Steam sayfasında Windows ve 13 Ocak 2027 çıkış tarihi yazıyor, demosu da var (27 Aralık 2026'da bakıldı).",
                   "Bu tarz bir oyunu iPhone ya da iPad'de arıyorsan seçeneklerden biri Untangle the Cables. Bu bizim kendi oyunumuz, yani karşılaştırmayı geliştiricisinden okuyorsun"
                   + (". " if LIVE else "; henüz çıkmadı, yakında App Store'da olacak. ")
                   + "Başka birinin yaptığı ayrı bir oyun: o oyunun mobil ya da resmî sürümü değil; Loudbox ve Untangle The Internet ile bağlantısı yok."],
            sections=[("Untangle the Internet iPhone'da var mı?", [
                    "Loudbox'ın 23 Aralık 2026 tarihli duyurusu yalnız Steam üzerinden PC'yi anıyor; telefon ya da tablet sürümünden söz etmiyor.",
                    "App Store'da aynı adı taşıyan bir uygulama var (27 Aralık 2026'da gördük); satıcı adı Loudbox değil. Loudbox'ın bu uygulama hakkında bir açıklamasını bulamadık. "
                    "PC oyununun kendi stüdyosunu arıyorsan oyunun Steam sayfasından başla ve satın almadan önce satıcı adına bak."]),
                ("İki oyun yan yana", {"table": [
                    ["", "Untangle The Internet", "Untangle the Cables"],
                    ["Yapan", "Loudbox", "HY Apps"],
                    ["Nerede oynanır", "Windows PC, Steam'de", "iPhone ve iPad, iOS 18 ve üstü; dokunmatik"],
                    ["Çıkış", "13 Ocak 2027; demosu Steam'de", "App Store'da" if LIVE else "Yakında App Store'da"],
                    ["Oyuncu sayısı", "1–6 kişi, çevrimiçi birlikte", "Tek kişilik, Game Center sıralaması"],
                    ["Mekân", "Dev bir veri merkezi", "Fırtınalı bir gecede 1950'lerden bir telefon santrali"],
                    ["İş", "İnterneti geri getirmek için binlerce kablo", "Bir şehri aydınlatmak için 100 panoda 1500 kablo"],
                    ["Büyüme", "Aletler ve yükseltmeler", "Rahat ayakkabıdan tavan arabasına 28 yükseltme"],
                    ["Diller", "Steam'de 10 dil yazıyor, Türkçe listede yok", "Türkçe dahil 25 dil"]]}),
                ("Untangle The Internet'i seç", {"list": ["Windows bilgisayarda oynuyorsan.", "Yığını arkadaşlarınla birlikte temizlemek istiyorsan."]}),
                ("Untangle the Cables'ı seç", {"list": ["iPhone ya da iPad'de, internetsiz ve hesapsız oynamak istiyorsan.", "Sonu olan net bir hedef, ardından kabloları değişen yeni bir gece seviyorsan.", "Sunucu dolapları yerine pirinç, ahşap ve eski telefonlar sana daha yakınsa."]}),
                ("Dev bir dağınıklığı toplayan başka oyunlar", [
                    "İki oyunun keyfi de aynı: saçma büyüklükte bir şey senin sayende düzene girer. iPhone ve iPad için iki oyunumuz daha bunu paylaşıyor. Million Lemons'ta bir milyon limonluk yığın eriyip biter; Pyramid Craft'ta bir piramidi tuğla tuğla örersin."])],
            faq=[("Untangle the Internet'in mobil sürümü var mı?", "27 Aralık 2026 itibarıyla Loudbox oyunu yalnız Steam üzerinden PC için duyurdu. App Store'da aynı adlı bir uygulama var ama satıcısı farklı. Untangle the Cables ise iPhone ve iPad için ayrı bir oyun."),
                 ("Untangle the Cables'ı Untangle the Internet'in yapımcısı mı yaptı?", "Hayır. Untangle the Cables HY Apps'in, Untangle The Internet Loudbox'ın. Aralarında bağlantı yok."),
                 ("iPad'de Untangle the Internet'e benzeyen oyun hangisi?", "Untangle the Cables, aynı türden bir işi, yığından kablo çekip yuvasını bulmayı, iPhone ve iPad'e getiren birinci şahıs bir oyun. " + OUT_TR),
                 ("Untangle the Cables'ta birlikte oynama var mı?", "Hayır, tek kişilik. Birlikte oynamak için PC'deki Untangle The Internet'e bak; sayfasında altı kişiye kadar çevrimiçi oyun yazıyor.")]),
    }),
    dict(app="untanglethecables", key="compare", img="wing", langs={
        "en": dict(path="/untanglethecables/best-cable-and-tidying-games-iphone/", alt="A wing of the telephone exchange with twelve switchboards in Untangle the Cables",
            title="Cable, Untangle and Tidying Games for iPhone: How to Choose",
            desc="Knot puzzles, cable games, cozy tidying games: what the kinds are, what to check before you install, and which one suits you on iPhone and iPad.",
            intro=["Search for \"untangle\" or \"cable game\" and you get very different things: thirty-second knot puzzles, calm tidying games and first-person work games. Here is how to tell them apart, and where our own game, Untangle the Cables, fits."],
            sections=[("The kinds of games", {"list": [
                "Line untangling puzzles: you drag points or ropes until nothing crosses. Short levels, one screen.",
                "Tidying games: you put things where they belong, often without a timer. Unpacking and A Little to the Left are well-known ones.",
                "First-person work games: you walk through a place and do a big job by hand, then with better tools.",
                "Connection puzzles: you turn tiles or draw pipes until a circuit closes."]}),
                ("What to check before you install", {"list": [
                    "Levels or one big job? A level game fits a queue; a big job fits an evening.",
                    "Is there an ending?",
                    "Is there a timer or an energy bar that decides when you may play?",
                    "How are ads handled, and is there a one-time purchase?",
                    "Does it work offline and without an account?"]}),
                ("Which kind suits you", {"table": [
                    ["You want", "Look for"],
                    ["A quick brain teaser", "A line or rope untangling puzzle"],
                    ["A quiet story told by objects", "A tidying game such as Unpacking"],
                    ["Small, neat puzzles about order", "A tidying puzzle such as A Little to the Left"],
                    ["To walk around and turn a huge mess into order", "A first-person game such as Untangle the Cables"],
                    ["To do it with friends", "A co-op PC game"]]}),
                ("Where Untangle the Cables fits", [
                    "Untangle the Cables is our own game, so take this as one honest option, not a ranking. " + OUT_EN,
                    "You stand in a 1950s telephone exchange with 1,500 cables in fifteen heaps on the floor. You pull one out, read its tag, find the socket and go back for the other end. 28 upgrades take over parts of the walking and searching. It has no ads and no timer, and it plays offline."]),
                ("Who should pick something else", ["If you want levels of a minute each, choose a knot puzzle. If you do not enjoy looking for things, choose a puzzle on one screen: finding the right board is the heart of our game."])],
            faq=[("Is there a first-person cable game for iPhone?", "Untangle the Cables is one, for iPhone and iPad. " + OUT_EN),
                 ("Is there a cable game without ads?", "Untangle the Cables has no ads and no subscription. The first 60 cables are the trial and a one-time purchase opens the rest."),
                 ("What is a relaxing organizing game to play offline?", "Untangle the Cables plays offline with no account and no timer. For other games, check the App Store page for the need of a connection.")]),
        "tr": dict(path="/untanglethecables/tr/kablo-ve-duzenleme-oyunlari/", alt="Untangle the Cables'ta on iki panolu bir santral kanadı",
            title="iPhone İçin Kablo, Düğüm Çözme ve Düzenleme Oyunları: Nasıl Seçilir",
            desc="Düğüm bulmacaları, kablo oyunları, rahat düzenleme oyunları: türler neler, indirmeden önce neye bakılır, iPhone ve iPad'de hangisi sana uyar?",
            intro=["\"Kablo oyunu\" ya da \"düğüm çözme\" diye arayınca çok farklı şeyler çıkar: otuz saniyelik düğüm bulmacaları, sakin düzenleme oyunları ve birinci şahıs iş oyunları. Aralarındaki farkı ve kendi oyunumuz Untangle the Cables'ın yerini anlattık."],
            sections=[("Oyun türleri", {"list": [
                "Çizgi çözme bulmacaları: hiçbir şey kesişmeyene kadar noktaları ya da ipleri sürüklersin. Kısa bölümler, tek ekran.",
                "Düzenleme oyunları: eşyaları ait olduğu yere koyarsın, çoğunda süre yoktur. Unpacking ve A Little to the Left en bilinenlerden.",
                "Birinci şahıs iş oyunları: bir mekânda yürür, büyük bir işi önce elinle, sonra daha iyi aletlerle yaparsın.",
                "Bağlantı bulmacaları: devre kapanana kadar parçaları çevirir ya da boru çizersin."]}),
                ("İndirmeden önce neye bakmalı", {"list": [
                    "Bölümler mi, tek büyük iş mi? Bölümlü oyun sırada beklerken, büyük iş bir akşam için uygundur.",
                    "Oyunun bir sonu var mı?",
                    "Ne zaman oynayacağına karar veren bir sayaç ya da enerji çubuğu var mı?",
                    "Reklamlar nasıl, tek seferlik satın alma var mı?",
                    "İnternetsiz ve hesapsız çalışıyor mu?"]}),
                ("Hangisi sana uyar", {"table": [
                    ["İstediğin", "Bakacağın tür"],
                    ["Kısa bir zihin jimnastiği", "Çizgi ya da ip çözme bulmacası"],
                    ["Eşyaların anlattığı sessiz bir hikâye", "Unpacking gibi bir düzenleme oyunu"],
                    ["Düzen üzerine küçük, derli toplu bulmacalar", "A Little to the Left gibi bir düzenleme bulmacası"],
                    ["Dolaşıp dev bir dağınıklığı toplamak", "Untangle the Cables gibi birinci şahıs bir oyun"],
                    ["Bunu arkadaşlarla yapmak", "Birlikte oynanan bir PC oyunu"]]}),
                ("Untangle the Cables'ın yeri", [
                    "Untangle the Cables bizim oyunumuz; bunu bir sıralama değil, dürüst bir seçenek olarak oku. " + OUT_TR,
                    "1950'lerden bir telefon santralindesin, zeminde on beş yığın halinde 1500 kablo var. Birini çeker, etiketini okur, yuvasını bulur, öbür ucu için geri dönersin. 28 yükseltme yürümenin ve aramanın bir kısmını üstlenir. Reklam ve süre yok, internetsiz oynanır."]),
                ("Kim başka oyun seçmeli", ["Birer dakikalık bölümler istiyorsan düğüm bulmacası seç. Bir şey aramayı sevmiyorsan tek ekranlık bir bulmaca seç: doğru panoyu bulmak bizim oyunun özü."])],
            faq=[("iPhone'da birinci şahıs kablo oyunu var mı?", "Untangle the Cables böyle bir oyun; iPhone ve iPad için. " + OUT_TR),
                 ("Reklamsız kablo oyunu var mı?", "Untangle the Cables'ta reklam ve abonelik yok. İlk 60 kablo denemedir, tek seferlik satın alma kalanını açar."),
                 ("İnternetsiz oynanan rahatlatıcı bir düzenleme oyunu var mı?", "Untangle the Cables internetsiz, hesapsız ve süresiz oynanır. Başka oyunlarda bağlantı gerekip gerekmediğine App Store sayfasından bak.")]),
    }),
    dict(app="untanglethecables", key="tips", img="coil", langs={
        "en": dict(path="/untanglethecables/beginners-guide/", alt="Cables coiled up with the rake in Untangle the Cables",
            title="Untangle the Cables Beginner's Guide: 10 Tips for the First Night",
            desc="How to read a cable tag, where to look for the socket, what to do about knots, repairs and fuses, and which upgrades change how you work.",
            intro=["The hall is big and nothing glows to show you the way. These ten tips make the first hour of Untangle the Cables easier."],
            sections=[("Reading the tag", {"list": [
                "1. A tag such as HK 17 means board HK, socket 17. The first letter is the wing; its sign hangs under the ceiling.",
                "2. Sockets are counted row by row, six in a row. So 17 is in the third row, fifth from the left.",
                "3. Every cable has two plugs for two different boards. The line earns money only when both are in.",
                "4. The other end stays where it lay in the heap. Remember the spot before you walk off."]}),
                ("Small jobs", {"list": [
                    "5. A cable that jams has a knot. Pull each loop the way it points, then go on.",
                    "6. A board marked out of order takes no plugs until you join its loose wires, each to its own colour. It pays a little too.",
                    "7. A blown fuse does not lower your income. Change it at the box at the end of the aisle when you pass by."]}),
                ("Spending money", {"list": [
                    "8. Cables finished shortly after one another pay more with Quick hands, so carry several for the same wing. The cable belt lets you.",
                    "9. The rake coils up cables that have a plug for the same wing. Look at a coil to see which wing it is for.",
                    "10. If you dislike the searching, buy the socket lamp and the floor lamps; if you dislike the walking, buy shoes, then roller skates."]})],
            faq=[("What does the number on the cable tag mean?", "The letters are the board and the number is the socket on it. The first letter tells you the wing."),
                 ("Where is the other end of the cable?", "Where it lay in the heap. It does not move until the cable is finished."),
                 ("Do I lose money when a fuse blows?", "No. The income goes on, and a new fuse earns a small bonus."),
                 ("Are parts of the hall locked?", "No. All five wings are open from the start.")]),
        "tr": dict(path="/untanglethecables/tr/baslangic-rehberi/", alt="Untangle the Cables'ta tırmıkla sarmal yapılmış kablolar",
            title="Untangle the Cables Başlangıç Rehberi: İlk Gece için 10 İpucu",
            desc="Kablo etiketi nasıl okunur, yuva nerede aranır, düğüm, onarım ve sigortada ne yapılır, hangi yükseltmeler çalışma biçimini değiştirir?",
            intro=["Salon büyük ve yolu gösteren bir parıltı yok. Bu on ipucu Untangle the Cables'ın ilk saatini kolaylaştırır."],
            sections=[("Etiketi okumak", {"list": [
                "1. HK 17 gibi bir etiket, HK panosunun 17. yuvası demektir. İlk harf kanattır; tabelası tavandan sarkar.",
                "2. Yuvalar sıra sıra sayılır, her sırada altı tane var. Yani 17, üçüncü sırada soldan beşincidir.",
                "3. Her kablonun iki ayrı panoya giden iki fişi var. Hat ancak ikisi de takılınca kazandırır.",
                "4. Öbür uç yığında durduğu yerde kalır. Uzaklaşmadan yerini aklında tut."]}),
                ("Küçük işler", {"list": [
                    "5. Sıkışan kabloda düğüm vardır. Her ilmeği gösterdiği yöne çek, sonra devam et.",
                    "6. Arızalı yazan pano, kopuk tellerini kendi renklerine birleştirene kadar fiş almaz. Onarım da biraz kazandırır.",
                    "7. Atan sigorta gelirini düşürmez. Yolun düşünce koridorun sonundaki kutudan değiştir."]}),
                ("Parayı harcamak", {"list": [
                    "8. Seri bağlantı yükseltmesiyle art arda biten kablolar daha çok kazandırır; aynı kanada giden birkaçını birlikte taşı. Kablo kemeri bunu sağlar.",
                    "9. Tırmık, aynı kanada fişi olan kabloları sarmal yapar. Hangi kanat olduğunu görmek için sarmala bak.",
                    "10. Aramayı sevmiyorsan yuva lambası ve yer lambaları al; yürümeyi sevmiyorsan önce ayakkabı, sonra paten."]})],
            faq=[("Kablo etiketindeki numara ne demek?", "Harfler panoyu, sayı o panodaki yuvayı gösterir. İlk harf kanadı söyler."),
                 ("Kablonun öbür ucu nerede?", "Yığında ilk durduğu yerde. Kablo bitene kadar yerinden oynamaz."),
                 ("Sigorta atınca para kaybeder miyim?", "Hayır. Gelir sürer, yeni sigorta küçük bir prim kazandırır."),
                 ("Salonun kilitli yeri var mı?", "Hayır. Beş kanat da baştan açık.")]),
    }),
]
