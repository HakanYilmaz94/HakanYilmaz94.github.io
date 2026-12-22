"""Pet Shop Boss guides made from the game's own data (used by build_guides.py).

petshopboss_products.json is exported from the game (balance.json + its Turkish names). When a version changes products,
levels, staff or prices: export it again, check the numbers below against balance.json and Store.swift.
Game money only; never real prices here.
"""
import json, os

_D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "petshopboss_products.json")))
P, V = _D["products"], _D["version"]
FIX = {"stand_bins": ("Bin stand", "Kasalı stant"), "shelf_low": ("Shelf", "Raf"), "cooler": ("Cooler", "Soğutucu"),
       "pegboard": ("Pegboard", "Askı panosu"), "pallet": ("Pallet", "Palet")}


def _money(v, lang):
    s = f"{v:.2f}"
    return f"${s}" if lang == "en" else f"${s.replace('.', ',')}"


def _products(lang):
    k = 0 if lang == "en" else 1
    head = [("Level", "Product", "Category", "Display", "Market price"), ("Seviye", "Ürün", "Kategori", "Reyon", "Piyasa fiyatı")][k]
    return [head] + [(str(p["level"]), p[lang], p["cat_" + lang], FIX[p["fix"]][k], _money(p["market"], lang)) for p in P]


def _by_category(lang):
    cats = {}
    for p in P:
        cats.setdefault(p["cat_" + lang], []).append(p)
    word = "from level {}" if lang == "en" else "{}. seviyeden itibaren"
    return [f"{c}: {len(v)} ({word.format(min(p['level'] for p in v))})" for c, v in sorted(cats.items(), key=lambda x: (-len(x[1]), x[0]))]


_top = sorted(P, key=lambda p: -p["market"])[:3]
_n = len(P)
_ncat = len({p["cat_en"] for p in P})

UNLOCKS = {
    "en": [("Level", "What opens"),
           ("1", "First checkout and first bin stand"), ("2", "First shelf"), ("3", "First cooler; shopping carts"),
           ("5", "Cashier for the first checkout; pegboard"), ("7", "Information desk; first pallet"), ("8", "Shelf stockers (hired at the desk)"),
           ("10", "First expansion: the shop grows towards the back"), ("13", "Warehouse, then porters"), ("18", "Car park"),
           ("25", "Second expansion; second checkout and its cashier"), ("38", "Third expansion"), ("50", "Escalator and upper floor (an empty floor for now)")],
    "tr": [("Seviye", "Ne açılır"),
           ("1", "İlk kasa ve ilk kasalı stant"), ("2", "İlk raf"), ("3", "İlk soğutucu; alışveriş arabaları"),
           ("5", "İlk kasaya kasiyer; askı panosu"), ("7", "Danışma; ilk palet"), ("8", "Raf görevlileri (danışmadan tutulur)"),
           ("10", "İlk genişleme: dükkân arkaya doğru büyür"), ("13", "Depo, ardından taşıyıcılar"), ("18", "Otopark"),
           ("25", "İkinci genişleme; ikinci kasa ve kasiyeri"), ("38", "Üçüncü genişleme"), ("50", "Yürüyen merdiven ve üst kat (kat şimdilik boş)")],
}

GUIDES = [
    dict(app="petshopboss", key="petshopboss/products-and-unlock-levels", langs={
        "en": dict(
            path="/petshopboss/products-and-unlock-levels/",
            title=f"Pet Shop Boss Product List: All {_n} Products and Unlock Levels",
            desc=f"Every product in Pet Shop Boss: Store Tycoon with its unlock level, category, display type and market price. All {_n} products, from dog bones to cat trees.",
            intro=[f"Pet Shop Boss: Store Tycoon has {_n} products in {_ncat} categories, and each one is licensed at a set level between 1 and 50. "
                   f"This list comes straight from the game's own data (version {V}). Prices are game money.",
                   f"You start with Dog Bone and Play Ball. The most valuable product is the {_top[0]['en']} ({_money(_top[0]['market'], 'en')}), "
                   f"followed by the {_top[1]['en']} and the {_top[2]['en']}."],
            sections=[("All products by level", {"table": _products("en")}),
                      ("Products per category", {"list": _by_category("en")}),
                      ("How to use the list", {"list": [
                          "Check the display column before you buy a licence: a product only sells if you own that kind of display and it has a free section.",
                          "The market price is what customers think is fair. You can charge a little more, but not much, before they start to walk away.",
                          "Dear products such as dog food sit on pallets in small numbers, so they empty quickly; cheap wet food fills a cooler in larger packs.",
                          "At most three new products open per level, so there is time to build the display for them."]})],
            faq=[(f"How many products are there in Pet Shop Boss?", f"{_n} products in {_ncat} categories as of version {V}, unlocked between level 1 and level 50."),
                 ("Which products do I start with?", "Dog Bone and Play Ball. Dog Biscuits, Plush Mouse and Fish Flakes follow at level 2."),
                 ("What is the most expensive product?", f"The {_top[0]['en']}, with a market price of {_money(_top[0]['market'], 'en')} in game money. It unlocks at level {_top[0]['level']}."),
                 ("Can I sell live animals?", "No. The shop sells food, toys and supplies. Customers bring their own dogs along.")]),
        "tr": dict(
            path="/petshopboss/tr/urunler-ve-seviyeler/",
            title=f"Pet Shop Boss Ürün Listesi: {_n} Ürün ve Açıldıkları Seviyeler",
            desc=f"Pet Shop Boss'taki bütün ürünler: açıldığı seviye, kategori, reyon türü ve piyasa fiyatı. Köpek kemiğinden kedi ağacına {_n} ürünün tamamı.",
            intro=[f"Pet Shop Boss: Store Tycoon'da {_ncat} kategoride {_n} ürün var; her birinin ruhsatı 1 ile 50 arasında belli bir seviyede açılır. "
                   f"Bu liste doğrudan oyunun kendi verisinden alındı (sürüm {V}). Fiyatlar oyun parasıdır.",
                   f"Köpek Kemiği ve Oyun Topu ile başlarsın. En değerli ürün {_top[0]['tr']} ({_money(_top[0]['market'], 'tr')}); "
                   f"onu {_top[1]['tr']} ve {_top[2]['tr']} izler."],
            sections=[("Seviyeye göre bütün ürünler", {"table": _products("tr")}),
                      ("Kategori başına ürün", {"list": _by_category("tr")}),
                      ("Liste nasıl kullanılır", {"list": [
                          "Ruhsat almadan önce reyon sütununa bak: ürün ancak o tür bir reyonun ve boş bölmen varsa satılır.",
                          "Piyasa fiyatı müşterinin adil bulduğu fiyattır. Biraz üstüne çıkabilirsin; fazlasında müşteri vazgeçmeye başlar.",
                          "Köpek maması gibi pahalı ürünler palette az sayıda durur, çabuk biter; ucuz yaş mama soğutucuya daha büyük kolilerle gelir.",
                          "Her seviyede en çok üç yeni ürün açılır; reyonunu kurmaya zaman kalır."]})],
            faq=[("Pet Shop Boss'ta kaç ürün var?", f"Sürüm {V} itibarıyla {_ncat} kategoride {_n} ürün; 1. ile 50. seviye arasında açılır."),
                 ("Hangi ürünlerle başlanır?", "Köpek Kemiği ve Oyun Topu. 2. seviyede Köpek Bisküvisi, Peluş Fare ve Balık Yemi gelir."),
                 ("En pahalı ürün hangisi?", f"{_top[0]['tr']}; oyun parasıyla piyasa fiyatı {_money(_top[0]['market'], 'tr')}. {_top[0]['level']}. seviyede açılır."),
                 ("Canlı hayvan satılıyor mu?", "Hayır. Dükkân mama, oyuncak ve malzeme satar. Müşteriler kendi köpekleriyle gelir.")]),
    }),
    dict(app="petshopboss", key="petshopboss/prices-staff-and-unlocks", langs={
        "en": dict(
            path="/petshopboss/prices-staff-and-unlocks/",
            title="Pet Shop Boss Prices, Staff and Unlock Levels: The Real Numbers",
            desc="How prices, customers and staff work in Pet Shop Boss, with the real numbers: how much over market you can charge, rush hours, and unlock levels.",
            intro=[f"How much can you charge before customers walk away? When do the rushes come? When does the warehouse open? "
                   f"These answers use the game's own rules (version {V})."],
            sections=[("What unlocks at which level", {"table": UNLOCKS["en"]}),
                      ("How much can you charge?", {"table": [
                          ("Your price", "Customers who buy"), ("Up to about 3% over market", "All of them"), ("10% over", "About 84%"),
                          ("15% over", "About 76%"), ("20% over", "About 68%"), ("25% or more over", "At least half, but setting such a price costs gems")]}),
                      ("What that means", [
                          "Around the market price nobody minds. About 3% over is the sweet spot. At 10% over you earn slightly less in total, and the customers who walk away are unhappy. "
                          "Go higher only for a product you cannot restock fast enough."]),
                      ("Rush hours", {"list": [
                          "The shop day runs from 9:00 to 21:00 and takes about seven minutes.",
                          "There is a lunch rush around 13:00 and a bigger one after work, a little before 18:00. Fill the shelves before both.",
                          "Customers wait about 14 seconds at an empty section and about 45 seconds in the checkout line before they get upset."]}),
                      ("Staff and buildings", {"list": [
                          "Cashier (level 5): runs the checkout so you can restock.",
                          "Shelf stockers (level 8, up to five): carry boxes to the shelves. The first three cost cash, the last two gems.",
                          "Porters (after the warehouse, up to three): move deliveries into the warehouse. The first two cost cash, the last one gems.",
                          "Staff are paid a daily wage. If the money runs out they rest until you can pay again; your balance never goes below zero.",
                          "Car park (level 18): about 15% more customers, and they wait about 30% longer in line.",
                          "Paint: every colour you buy brings about 2% more customers, up to 40%."]})],
            faq=[("What is the best price in Pet Shop Boss?", "The market price or up to about 3% more: every customer who wants the product buys it. At 10% over market about 84% still buy."),
                 ("When can I hire a cashier?", "At level 5 for the first checkout. The second checkout and its cashier open at level 25."),
                 ("When does the warehouse open?", "At level 13. Porters can be hired once it is built."),
                 ("What is the highest level?", f"Level 50 in version {V}. The escalator and the upper floor open there."),
                 ("How long is a day in the game?", "About seven minutes of play, from 9:00 to 21:00.")]),
        "tr": dict(
            path="/petshopboss/tr/fiyat-eleman-ve-seviye-rehberi/",
            title="Pet Shop Boss Fiyat, Eleman ve Seviye Rehberi: Gerçek Sayılar",
            desc="Pet Shop Boss'ta fiyat, müşteri ve elemanlar gerçek sayılarla nasıl işler: piyasanın ne kadar üstüne çıkılır, yoğun saatler ve seviyeler.",
            intro=[f"Müşteri kaçmadan fiyatı ne kadar artırabilirsin? Yoğunluk ne zaman gelir? Depo ne zaman açılır? "
                   f"Bu cevaplar oyunun kendi kurallarından alındı (sürüm {V})."],
            sections=[("Hangi seviyede ne açılır", {"table": UNLOCKS["tr"]}),
                      ("Fiyatı ne kadar artırabilirsin?", {"table": [
                          ("Fiyatın", "Satın alan müşteri"), ("Piyasanın yaklaşık %3 üstüne kadar", "Hepsi"), ("%10 üstü", "Yaklaşık %84"),
                          ("%15 üstü", "Yaklaşık %76"), ("%20 üstü", "Yaklaşık %68"), ("%25 ve daha üstü", "En az yarısı; ama bu fiyatı koymak elmas ister")]}),
                      ("Bu ne demek", [
                          "Piyasa fiyatı civarında kimse rahatsız olmaz. En kârlısı yaklaşık %3 üstü. %10 üstünde toplamda biraz daha az kazanırsın, vazgeçen müşteriler de mutsuz ayrılır. "
                          "Daha yükseğe yalnız yetiştiremediğin üründe çık."]),
                      ("Yoğun saatler", {"list": [
                          "Dükkân günü 09.00'dan 21.00'e sürer ve yaklaşık yedi dakikadır.",
                          "13.00 civarında öğle yoğunluğu, 18.00'e doğru iş çıkışında daha büyüğü gelir. İkisinden önce rafları doldur.",
                          "Müşteri boş bölmenin önünde yaklaşık 14 saniye, kasa kuyruğunda yaklaşık 45 saniye bekler; sonra mutsuz olur."]}),
                      ("Elemanlar ve binalar", {"list": [
                          "Kasiyer (5. seviye): kasaya bakar, sen raf doldurursun.",
                          "Raf görevlisi (8. seviye, en çok beş): kolileri raflara taşır. İlk üçü nakitle, son ikisi elmasla tutulur.",
                          "Taşıyıcı (depodan sonra, en çok üç): teslimatı depoya taşır. İlk ikisi nakitle, sonuncusu elmasla tutulur.",
                          "Elemanlar günlük ücret alır. Para biterse yeniden ödeyebilene kadar dinlenirler; kasan sıfırın altına düşmez.",
                          "Otopark (18. seviye): yaklaşık %15 daha çok müşteri; kuyrukta yaklaşık %30 daha uzun beklerler.",
                          "Boya: aldığın her renk yaklaşık %2 daha çok müşteri getirir, en çok %40."]})],
            faq=[("Pet Shop Boss'ta en iyi fiyat nedir?", "Piyasa fiyatı ya da en çok %3 kadar üstü: ürünü isteyen her müşteri alır. %10 üstünde yaklaşık %84'ü yine alır."),
                 ("Kasiyer ne zaman tutulur?", "İlk kasa için 5. seviyede. İkinci kasa ve kasiyeri 25. seviyede açılır."),
                 ("Depo ne zaman açılır?", "13. seviyede. Depo kurulunca taşıyıcı tutabilirsin."),
                 ("En yüksek seviye kaç?", f"Sürüm {V} itibarıyla 50. Yürüyen merdiven ve üst kat o seviyede açılır."),
                 ("Oyunda bir gün ne kadar sürer?", "Yaklaşık yedi dakika; 09.00'dan 21.00'e.")]),
    }),
]
