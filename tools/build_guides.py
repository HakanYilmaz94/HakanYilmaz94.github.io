#!/usr/bin/env python3
"""Builds the SEO guide pages and the sitemap.

Usage: python3 -I tools/build_guides.py   (run from the site repo root)

- Besmele: Esmaül Hüsna hub + 99 name pages (TR /besmele/esma/, EN /besmele/en/names/) from the app's own data
  (Hikmet/Ortak/icerik.json, icerik_en.json), plus two how-to guides per language.
- Birbdoku: Queens rules, strategy, LinkedIn Queens alternative, a playable web daily, cockatiel / bird game / brain teaser pages (EN + TR).
- Crownly (off the App Store since 2026-11-23): old guide URLs are redirect stubs to the Birbdoku pages.
- Quick Wits: one-phone party games, a reaction time test (with a live test on the page) and group games for game night; FAQ and best party games comparison (EN + TR), in EXTRA (QW_NEW).
- Brickhaven: a cozy offline building game page and a beginner's guide.
- Glowfly: a relaxing idle merge game page and a beginner's guide (EN + TR).
- Piecefully: FAQ, shattered-glass jigsaw page, best jigsaw apps comparison and a beginner's guide (EN + TR), in EXTRA (PF_NEW).
Apps whose builder still has LIVE = False get a "coming soon" badge instead of the store button and no Smart App Banner.
- sitemap.xml for the whole site.
Shared look: /assets/app.css (+ /besmele/besmele.css). Analytics snippet and share tags on every page.
"""
import datetime
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


HIKMET = os.path.join(os.path.dirname(ROOT), "Hikmet", "Ortak")
SITE = "https://hyapps.app"
PT = "?pt=129592179&ct=web&mt=8"
ANALYTICS = ("<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' "
             "data-cf-beacon='{\"token\": \"89e9ceae59114244a972f60af4a20851\"}'></script><!-- End Cloudflare Web Analytics -->")
ESC = html.escape
PAGES = []  # (path, {lang: path} alternates) for the sitemap

APPS = {
    "birbdoku": dict(id="6837803599", css=["/birbdoku/guide.css"], theme="#9fd8f5", icon="/birbdoku/img/icon.png",
                     name={"en": "Birbdoku", "tr": "Birbdoku"}, home={"en": "/birbdoku/", "tr": "/birbdoku/tr/"},
                     og={"en": "/assets/og/birbdoku-en.jpg", "tr": "/assets/og/birbdoku-tr.jpg"},
                     cta_h={"en": "Play a new bird puzzle every day", "tr": "Her gün yeni bir kuş bulmacası çöz"},
                     cta_p={"en": "Birbdoku: a cozy Queens logic puzzle with two cockatiels. Daily puzzle, hints that teach, a streak garden and rankings for every player. Free on iPhone and iPad.",
                            "tr": "Birbdoku: iki sultan papağanıyla rahat bir Queens mantık bulmacası. Günlük bulmaca, öğreten ipuçları, seri bahçesi ve herkese açık sıralamalar. iPhone ve iPad'de ücretsiz."}),
    "besmele": dict(id="6821501310", css=["/besmele/besmele.css"], theme="#0f3324", icon="/besmele/img/icon.png",
                    name={"en": "Bismillah", "tr": "Besmele"}, home={"en": "/besmele/en/", "tr": "/besmele/"},
                    og={"en": "/assets/og/besmele-en.jpg", "tr": "/assets/og/besmele-tr.jpg"},
                    cta_h={"en": "Learn one Beautiful Name every day", "tr": "Her gün bir güzel isim öğren"},
                    cta_p={"en": "Bismillah: prayer times, the Qur'an with audio, the Qibla and a daily verse. Free and ad-free on iPhone.",
                           "tr": "Besmele: namaz vakitleri, sesli Kur'an, kıble ve her gün bir ayet. iPhone'da ücretsiz ve reklamsız."}),
    "quickwits": dict(id="6826451513", css=[], theme="#17123a", icon="/quickwits/img/icon.png",
                      name={"en": "Quick Wits", "tr": "Kıvrak Zeka"}, home={"en": "/quickwits/", "tr": "/quickwits/tr/"},
                      og={"en": "/assets/og/quickwits-en.jpg", "tr": "/assets/og/quickwits-tr.jpg"},
                      cta_h={"en": "87 quick games for your next game night", "tr": "Bir sonraki oyun gecen için 87 kısa oyun"},
                      cta_p={"en": "Quick Wits: reflex duels, guessing, memory and group games. Pass one phone or open an online room. Free on iPhone and iPad.",
                             "tr": "Kıvrak Zeka: refleks düelloları, tahmin, hafıza ve grup oyunları. Tek telefonu dolaştır ya da online oda aç. iPhone ve iPad'de ücretsiz."}),
    "brickhaven": dict(id="6826958666", css=["/brickhaven/guide.css"], theme="#2f9fa8", icon="/brickhaven/img/icon.png",
                       name={"en": "Brickhaven", "tr": "Brickhaven"}, home={"en": "/brickhaven/", "tr": "/brickhaven/tr/"},
                       og={"en": "/assets/og/brickhaven-en.jpg", "tr": "/assets/og/brickhaven-tr.jpg"},
                       cta_h={"en": "Rebuild a seaside town, one brick at a time", "tr": "Bir sahil kasabasını tuğla tuğla yeniden kur"},
                       cta_p={"en": "Brickhaven: a cozy building game for iPhone and iPad. Offline, no timers. The first two buildings are free.",
                              "tr": "Brickhaven: iPhone ve iPad için rahat bir inşa oyunu. İnternetsiz, zamanlayıcısız. İlk iki bina ücretsiz."}),
    "pyramidcraft": dict(id="6836529298", css=["/pyramidcraft/guide.css"], theme="#f6dfb4", icon="/pyramidcraft/img/icon.png",
                         name={"en": "Pyramid Craft", "tr": "Pyramid Craft"}, home={"en": "/pyramidcraft/", "tr": "/pyramidcraft/tr/"},
                         og={"en": "/assets/og/pyramidcraft-en.jpg", "tr": "/assets/og/pyramidcraft-tr.jpg"},
                         cta_h={"en": "Raise the pyramids of Egypt, brick by brick", "tr": "Mısır piramitlerini tuğla tuğla yükselt"},
                         cta_p={"en": "Pyramid Craft: an offline pyramid building game for iPhone. Dig Nile mud, dry bricks in the sun and raise three monuments.",
                                "tr": "Pyramid Craft: iPhone için internetsiz bir piramit inşa oyunu. Nil'den çamur çıkar, tuğlaları güneşte kurut, üç anıt yükselt."}),
    "millionlemons": dict(id="6850410668", css=["/millionlemons/guide.css"], theme="#fffbe6", icon="/millionlemons/img/icon.png",
                          name={"en": "Million Lemons", "tr": "Million Lemons"}, home={"en": "/millionlemons/", "tr": "/millionlemons/tr/"},
                          og={"en": "/assets/og/millionlemons-en.jpg", "tr": "/assets/og/millionlemons-tr.jpg"},
                          cta_h={"en": "One stand. A million lemons.", "tr": "Tek tezgâh. Bir milyon limon."},
                          cta_p={"en": "Million Lemons: a first-person lemonade stand game for iPhone and iPad. Squeeze by hand, build machines, clear the beach. Plays offline.",
                                 "tr": "Million Lemons: iPhone ve iPad için birinci şahıs limonata tezgâhı oyunu. Elinle sık, makine kur, kumsalı temizle. İnternetsiz oynanır."}),
    "untanglethecables": dict(id="6852549989", css=["/untanglethecables/guide.css"], theme="#f6efdc", icon="/untanglethecables/img/icon.png",
                              name={"en": "Untangle the Cables", "tr": "Untangle the Cables"}, home={"en": "/untanglethecables/", "tr": "/untanglethecables/tr/"},
                              og={"en": "/assets/og/untanglethecables-en.jpg", "tr": "/assets/og/untanglethecables-tr.jpg"},
                              cta_h={"en": "1,500 cables. One long night.", "tr": "1500 kablo. Uzun bir gece."},
                              cta_p={"en": "Untangle the Cables: a first-person cable game for iPhone and iPad. Pull cables out of the heap, find their sockets and light up a city. Plays offline, no ads.",
                                     "tr": "Untangle the Cables: iPhone ve iPad için birinci şahıs kablo oyunu. Kabloları yığından çek, yuvalarını bul, şehrin ışıklarını yak. İnternetsiz, reklamsız."}),
    "antvale": dict(id="6850902170", css=["/antvale/guide.css"], theme="#f6f4e4", icon="/antvale/img/icon.png",
                    name={"en": "Antvale", "tr": "Antvale"}, home={"en": "/antvale/", "tr": "/antvale/tr/"},
                    og={"en": "/assets/og/antvale-en.jpg", "tr": "/assets/og/antvale-tr.jpg"},
                    cta_h={"en": "Tiny ants. Big plans.", "tr": "Minik karıncalar. Büyük planlar."},
                    cta_p={"en": "Antvale: an ant colony game for iPhone and iPad. Grow a swarm of thousands, dig a kingdom and take the valley back from giants. Plays offline, no ads.",
                           "tr": "Antvale: iPhone ve iPad için bir karınca kolonisi oyunu. Binlerce kişilik bir sürü kur, bir krallık kaz, vadiyi devlerden geri al. İnternetsiz, reklamsız."}),
    "petshopboss": dict(id="6846612245", css=[], theme="#fff3df", icon="/petshopboss/img/icon.png",
                        name={"en": "Pet Shop Boss", "tr": "Pet Shop Boss"}, home={"en": "/petshopboss/", "tr": "/petshopboss/tr/"},
                        og={"en": "/assets/og/petshopboss-en.jpg", "tr": "/assets/og/petshopboss-tr.jpg"},
                        cta_h={"en": "Run your own pet shop, be the boss", "tr": "Kendi evcil hayvan dükkânını yönet, patron sen ol"},
                        cta_p={"en": "Pet Shop Boss: a hands-on 3D pet shop game for iPhone. Stock shelves, set prices, work the checkout, hire staff and expand. Free to play, plays offline.",
                               "tr": "Pet Shop Boss: iPhone için elle oynanan 3D evcil hayvan dükkânı oyunu. Raf diz, fiyat belirle, kasada çalış, eleman al, büyüt. Ücretsiz, internetsiz oynanır."}),
    "piecefully": dict(id="6840491994", css=["/piecefully/guide.css"], theme="#e4f6ee", icon="/piecefully/img/icon.png",
                       name={"en": "Piecefully", "tr": "Piecefully"}, home={"en": "/piecefully/", "tr": "/piecefully/tr/"},
                       og={"en": "/assets/og/piecefully-en.jpg", "tr": "/assets/og/piecefully-tr.jpg"},
                       cta_h={"en": "Piece the world's wonders back together", "tr": "Dünya harikalarını parça parça birleştir"},
                       cta_p={"en": "Piecefully: a relaxing jigsaw puzzle game for iPhone and iPad. 200 realistic pictures break like glass; 8 chapters, plays offline.",
                              "tr": "Piecefully: iPhone ve iPad için rahatlatıcı bir yapboz oyunu. 200 gerçekçi resim cam gibi kırılır; 8 bölüm, internetsiz oynanır."}),
    "glowfly": dict(id="6830895618", css=["/glowfly/guide.css"], theme="#0b1023", icon="/glowfly/img/icon.png",
                    name={"en": "Glowfly", "tr": "Glowfly"}, home={"en": "/glowfly/", "tr": "/glowfly/tr/"},
                    og={"en": "/assets/og/glowfly-en.jpg", "tr": "/assets/og/glowfly-tr.jpg"},
                    cta_h={"en": "Light up the night, one firefly at a time", "tr": "Geceyi ateşböcekleriyle aydınlat"},
                    cta_p={"en": "Glowfly: a relaxing idle merge game for iPhone and iPad. 30 chapters, nights that never end, and it plays while you're away. Free to play.",
                           "tr": "Glowfly: iPhone ve iPad için rahatlatıcı bir idle birleştirme oyunu. 30 bölüm, bitmeyen geceler; sen yokken de oynar. Ücretsiz."}),
}


def is_live(app):
    """Reads LIVE from the app's landing-page builder, so the store button flips with one change there."""
    builder = os.path.join(ROOT, "tools", f"build_{app}.py")
    with open(builder) as f:
        m = re.search(r"^LIVE = (True|False)", f.read(), re.M)
    return m is None or m.group(1) == "True"


for _app in APPS:
    APPS[_app]["live"] = is_live(_app)


def glowfly_store():
    """Reads STORE from build_glowfly.py: 1.0 has no purchases or ads, so the guides leave Plus and ads out."""
    with open(os.path.join(ROOT, "tools", "build_glowfly.py")) as f:
        m = re.search(r"^STORE = (True|False)", f.read(), re.M)
    return m is None or m.group(1) == "True"


GLOWFLY_STORE = glowfly_store()

STORE_LABEL = {"en": "Download on the App Store", "tr": "App Store'dan indir"}
SOON_LABEL = {"en": "Coming soon to the App Store", "tr": "Yakında App Store'da"}
MADE = {"en": "Made with care by an independent developer.", "tr": "Bağımsız bir geliştirici tarafından yapıldı."}
PRIVACY = {"birbdoku": {"en": "/birbdoku/privacy.html", "tr": "/birbdoku/privacy.html#tr"},
           "besmele": {"en": "/besmele/en/gizlilik.html", "tr": "/besmele/gizlilik.html"},
           "quickwits": {"en": "/quickwits/privacy.html", "tr": "/quickwits/privacy.html#tr"},
           "brickhaven": {"en": "/brickhaven/privacy.html", "tr": "/brickhaven/privacy.html#tr"},
           "glowfly": {"en": "/glowfly/privacy.html", "tr": "/glowfly/privacy.html#tr"},
           "pyramidcraft": {"en": "/pyramidcraft/privacy.html", "tr": "/pyramidcraft/privacy.html#tr"},
           "piecefully": {"en": "/piecefully/privacy.html", "tr": "/piecefully/privacy.html#tr"},
           "untanglethecables": {"en": "/untanglethecables/privacy.html", "tr": "/untanglethecables/privacy.html#tr"},
           "antvale": {"en": "/antvale/privacy.html", "tr": "/antvale/privacy.html#tr"},
           "millionlemons": {"en": "/millionlemons/privacy.html", "tr": "/millionlemons/privacy.html#tr"},
           "petshopboss": {"en": "/petshopboss/privacy.html", "tr": "/petshopboss/privacy.html#tr"}}
PRIVACY_LABEL = {"en": "Privacy policy", "tr": "Gizlilik politikası"}


# Pet Shop Boss device wording (IPAD flag) lives in its landing-page builder; run_path does not write its pages.
PSB = __import__("runpy").run_path(os.path.join(ROOT, "tools", "build_petshopboss.py"))


def store_url(app, lang):
    country = "tr/" if lang == "tr" else ""
    return f"https://apps.apple.com/{country}app/apple-store/id{APPS[app]['id']}{PT}"


def slug(text):
    t = text.replace("ı", "i").replace("İ", "I")
    for q in "’‘'`ʼ":
        t = t.replace(q, "")
    t = unicodedata.normalize("NFKD", t)
    t = "".join(c for c in t if not unicodedata.combining(c))
    out, dash = [], False
    for c in t.lower():
        if c.isalnum() and c.isascii():
            out.append(c); dash = False
        elif not dash:
            out.append("-"); dash = True
    return "".join(out).strip("-")


# ---------------------------------------------------------------- dates (Article schema, sitemap lastmod, feeds)
# tools/dates.json keeps, for every page, when it first appeared and when its content last changed (a hash of it), so
# search engines and AI crawlers see honest dates. New pages take their dates from git when they are already committed.
DATES_FILE = os.path.join(ROOT, "tools", "dates.json")
DATES = json.load(open(DATES_FILE)) if os.path.exists(DATES_FILE) else {}
TODAY = datetime.date.today().isoformat()
FEED = []  # (lang, path, title, desc, published)


def git_dates(path):
    rel = path.lstrip("/")
    rel = os.path.join(rel, "index.html") if rel.endswith("/") or rel == "" else rel
    try:
        out = subprocess.run(["git", "log", "--format=%as", "--", rel], cwd=ROOT, capture_output=True, text=True).stdout.split()
    except OSError:
        out = []
    return (out[-1], out[0]) if out else (TODAY, TODAY)


def stamp(path, content):
    """{published, modified} for a page; modified moves to today when its content changes."""
    h = hashlib.sha1(content.encode()).hexdigest()[:16]
    d = DATES.get(path)
    if d is None:
        pub, mod = git_dates(path)
        d = {"published": pub, "modified": mod, "hash": h}
    elif d["hash"] != h:
        d = {**d, "modified": TODAY, "hash": h}
    DATES[path] = d
    return d


def write(path, text):
    full = os.path.join(ROOT, path.lstrip("/"), "index.html") if path.endswith("/") else os.path.join(ROOT, path.lstrip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        f.write(text)


def lang_pill(lang, alts):
    on = lambda l: ' class="on" aria-current="page"' if l == lang else ""
    links = "".join(f'<a href="{alts[l]}" hreflang="{l}" lang="{l}"{on(l)}>{l.upper()}</a>' for l in ("en", "tr") if l in alts)
    return f'<span class="lang">{links}</span>'


# Answer-first summaries for the first Brickhaven guides (2026-11-22): the visible intro states the answer in 2-3 sentences,
# so search snippets and AI assistants can quote it; the meta description stays as it was.
INTRO_OVERRIDE = {
    "/brickhaven/cozy-offline-building-game/":
        "Brickhaven is a cozy first-person building game for iPhone and iPad that plays fully offline, with no timers and no energy. "
        "You rebuild a ruined seaside town by laying every brick by hand, nine buildings in all. The first two "
        "buildings are free; the rest of the town is a one-time purchase.",
    "/brickhaven/tr/internetsiz-rahatlatici-insa-oyunu/":
        "Brickhaven, iPhone ve iPad için tamamen internetsiz oynanan, zamanlayıcısız ve enerjisiz, rahat bir birinci "
        "şahıs inşa oyunu. Yıkık bir sahil kasabasını her tuğlayı elinle koyarak yeniden kurarsın; toplam dokuz bina. İlk iki "
        "bina ücretsiz, kasabanın geri kalanı tek seferlik bir satın alma.",
    "/brickhaven/beginners-guide/":
        "To build faster in Brickhaven, fill your arms before every trip, spend your first skill points on Strong Arms (up to "
        "20 bricks per trip) and unlock the Brick Magnet as soon as you can. Read the blueprint on the construction sign, work "
        "section by section and use the lift for high rows.",
    "/brickhaven/tr/baslangic-rehberi/":
        "Brickhaven'da daha hızlı inşa etmek için her seferde kucağını doldur, ilk yetenek puanlarını Güçlü Kollar'a harca "
        "(seferde 20 tuğlaya kadar) ve Tuğla Mıknatısı'nı açılır açılmaz al. İnşaat tabelasındaki planı oku, bölüm bölüm çalış "
        "ve yüksek sıralar için asansörü kullan.",
    "/brickhaven/buildings/":
        "Brickhaven has nine story buildings, built in this order: Bakery, Red Barn, Flower Shop, Seaside Café, Ice Cream "
        "Parlor, Bookshop, Clock Tower, Fire Station and Train Station. Each one is bigger than the last, from about 500 bricks "
        "to about 1,400, and brings its owner home. The Bakery and the Red Barn are free.",
    "/brickhaven/tr/binalar/":
        "Brickhaven'da dokuz hikâye binası var ve şu sırayla yapılır: Fırın, Kırmızı Ahır, Çiçekçi, Sahil Kafesi, Dondurmacı, "
        "Kitapçı, Saat Kulesi, İtfaiye ve Tren İstasyonu. Her biri öncekinden büyüktür (yaklaşık 500'den 1.400 tuğlaya) ve "
        "sahibini eve getirir. Fırın ve Kırmızı Ahır ücretsiz.",
    "/brickhaven/skill-tree/":
        "In Brickhaven, unlock Strong Arms first, then a few levels of Skilled Hands, then the Brick Magnet as soon as it opens. "
        "Sprint and the Lift help once buildings get tall; the rest are comforts. The story gives enough points for the whole "
        "board and you can reset it, so no choice is final.",
    "/brickhaven/tr/ustalik-agaci/":
        "Brickhaven'da önce Güçlü Kollar'ı, sonra birkaç kademe Usta Eller'i, ardından açılır açılmaz Tuğla Mıknatısı'nı al. "
        "Binalar yükselince Koşma ve Asansör işe yarar; gerisi kolaylıktır. Hikâye bütün ağaca yetecek puan verir ve ağaç "
        "sıfırlanabilir, yani hiçbir seçim kalıcı değil.",
    "/brickhaven/design-your-own-house/":
        "At Brickhaven's Architect's Table you draw your own house, shop, café or farm: size, floors, roof, colors, windows and "
        "doors. Then you build it brick by brick on one of four lots in town. Designing is free; building designs on a lot comes "
        "with the Whole Town.",
    "/brickhaven/tr/ev-tasarlama-oyunu/":
        "Brickhaven'ın Mimar Masası'nda kendi evini, dükkânını, kafeni ya da çiftliğini çizersin: ölçü, kat, çatı, renkler, "
        "pencereler ve kapılar. Sonra onu kasabadaki dört arsadan birine tuğla tuğla kurarsın. Tasarlamak ücretsiz; tasarımı "
        "arsaya kurmak Tüm Kasaba ile gelir.",
}


def meta_desc(text, limit=160):
    """Meta description for search engines (Bing flags > 160 chars): whole sentences that fit, else cut at a word.
    The full text stays in the visible intro, og:description and the Article schema."""
    if len(text) <= limit:
        return text
    out = ""
    for sent in text.replace("! ", "!|").replace(". ", ".|").replace("? ", "?|").split("|"):
        if len(out) + len(sent) + (1 if out else 0) > limit:
            break
        out = f"{out} {sent}".strip()
    return out if len(out) >= 90 else text[:limit - 1].rsplit(" ", 1)[0].rstrip(",;:") + "…"


def page(app, lang, path, alts, title, desc, body, crumbs, schema=None, head=""):
    """Renders one guide page. alts = {lang: path} for hreflang; crumbs = [(label, href)]; head = extra <head> markup."""
    a = APPS[app]
    if path in INTRO_OVERRIDE:
        body = re.sub(r'<p class="intro">.*?</p>', lambda m: f'<p class="intro">{ESC(INTRO_OVERRIDE[path])}</p>', body, count=1, flags=re.S)
    itunes = f'\n  <meta name="apple-itunes-app" content="app-id={a["id"]}">' if a["live"] else ""
    store = (f'<a class="store" href="{ESC(store_url(app, lang))}">{ESC(STORE_LABEL[lang])}</a>' if a["live"]
             else f'<span class="store" aria-disabled="true">{ESC(SOON_LABEL[lang])}</span>')
    PAGES.append((path, alts))
    hreflang = "".join(f'\n  <link rel="alternate" hreflang="{l}" href="{SITE}{p}">' for l, p in alts.items())
    if "en" in alts:
        hreflang += f'\n  <link rel="alternate" hreflang="x-default" href="{SITE}{alts["en"]}">'
    css = "".join(f'\n  <link rel="stylesheet" href="{c}">' for c in a["css"])
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + h} for i, (n, h) in enumerate(crumbs)]}
    art = {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc,
           "inLanguage": lang, "mainEntityOfPage": SITE + path,
           "author": {"@type": "Organization", "name": "HY Apps", "url": SITE + "/"},
           "publisher": {"@type": "Organization", "name": "HY Apps", "url": SITE + "/"},
           "about": {"@type": "MobileApplication" if app == "besmele" else "VideoGame", "name": a["name"][lang],
                     "url": SITE + a["home"][lang], "operatingSystem": "iOS"}}
    d = stamp(path, title + desc + body)
    art["datePublished"] = d["published"]; art["dateModified"] = d["modified"]
    FEED.append((lang, path, title, desc, d["published"]))
    head += f'\n  <link rel="alternate" type="application/rss+xml" title="HY Apps" href="{"/tr/feed.xml" if lang == "tr" else "/feed.xml"}">'
    schemas = [bc, art] + ([schema] if schema else [])
    ld = "\n  ".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    crumb_html = " › ".join(f'<a href="{h}">{ESC(n)}</a>' for n, h in crumbs[:-1])
    return f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{ESC(title)}</title>
  <meta name="description" content="{ESC(meta_desc(desc))}">
  <meta name="theme-color" content="{a["theme"]}">
  <link rel="canonical" href="{SITE}{path}">{hreflang}{itunes}
  <meta property="og:type" content="article">
  <meta property="og:title" content="{ESC(title)}">
  <meta property="og:description" content="{ESC(desc)}">
  <meta property="og:url" content="{SITE}{path}">
  <meta property="og:image" content="{SITE}{a["og"][lang]}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="{a["icon"]}">
  <link rel="apple-touch-icon" href="{a["icon"]}">
  <link rel="stylesheet" href="/assets/app.css">{css}{head}
  {ld}
  {ANALYTICS}
</head>
<body>
<header class="bar">
  <a class="brand" href="{a["home"][lang]}"><img src="{a["icon"]}" alt="" width="28" height="28">{a["name"][lang]}</a>
  <nav>{lang_pill(lang, alts)}</nav>
</header>
<article class="article">
  <p class="crumbs">{crumb_html}</p>
{body}
  <div class="cta-card">
    <img src="{a["icon"]}" alt="" width="72" height="72">
    <h2>{ESC(a["cta_h"][lang])}</h2>
    <p>{ESC(a["cta_p"][lang])}</p>
    {store}
  </div>
</article>
<footer class="foot">
  <a href="{"/tr/" if lang == "tr" else "/"}">HY Apps</a><a href="{a["home"][lang]}">{a["name"][lang]}</a>
  <a href="{PRIVACY[app][lang]}">{PRIVACY_LABEL[lang]}</a><a href="mailto:hyapps@outlook.com">hyapps@outlook.com</a>
  <p>{ESC(MADE[lang])} © 2026 HY Apps</p>
</footer>
</body>
</html>
'''


def paras(*ps):
    return "\n".join(f"  <p>{p}</p>" for p in ps)


def related(title, links):
    items = "".join(f'<a href="{h}">{ESC(t)} →</a>' for t, h in links)
    return f'  <div class="related"><p class="kicker">{ESC(title)}</p>{items}</div>'


# ---------------------------------------------------------------- Besmele: Esmaül Hüsna

def load_names(file):
    with open(os.path.join(HIKMET, file)) as f:
        data = json.load(f)
    return [s for day in data for s in day["sozler"] if s["kategori"] == "esma"]


NAMES = {"tr": load_names("icerik.json"), "en": load_names("icerik_en.json")}
assert len(NAMES["tr"]) == len(NAMES["en"]) == 99
NAME_BASE = {"tr": "/besmele/esma/", "en": "/besmele/en/names/"}


def name_path(lang, i):
    return f"{NAME_BASE[lang]}{i + 1}-{slug(NAMES[lang][i]['baslik'])}/"


T_ESMA = {
    "tr": dict(hub_title="Esmaül Hüsna: Allah'ın 99 İsmi ve Anlamları",
               hub_desc="Esmaül Hüsna, Allah'ın 99 güzel ismi: Arapça yazılışları, okunuşları ve kısa anlamlarıyla tam liste.",
               hub_intro="Esmaül Hüsna, \"en güzel isimler\" demektir ve Allah'ın Kur'an'da ve hadislerde geçen güzel isimlerini ifade eder. "
                         "Aşağıda 99 ismin Arapça yazılışını, Türkçe okunuşunu ve kısa anlamını bulabilirsin. Her isme dokunarak ayrıntısını aç.",
               crumbs_home="Besmele", crumbs_hub="Esmaül Hüsna",
               page_title="{name} ne demek? Anlamı ve Arapçası · Esmaül Hüsna",
               page_desc="{name} ({ar}) Esmaül Hüsna'dan, Allah'ın 99 isminden {n}. isimdir. Anlamı: {meaning}",
               nth="Esmaül Hüsna · {n}. isim", meaning_h="Anlamı",
               about="{name}, Allah'ın güzel isimlerinden biridir ve Esmaül Hüsna listesinde {n}. sırada yer alır. "
                     "Besmele uygulamasında her gün bir isim, anlamıyla birlikte ana sayfada gösterilir; böylece 99 ismi gün gün öğrenebilirsin.",
               prev="‹ Önceki isim", next="Sonraki isim ›", all="Tüm 99 isim",
               note="Okunuş ve anlamlar Besmele uygulamasındaki metinlerden alınmıştır.",
               related="Daha fazla", other_guides=[("Kıble yönü nasıl bulunur?", "/besmele/kible-nasil-bulunur/"),
                                                    ("Namaz vakitleri nasıl hesaplanır?", "/besmele/namaz-vakitleri-nasil-hesaplanir/")]),
    "en": dict(hub_title="The 99 Names of Allah (Asma ul Husna) with Meanings",
               hub_desc="The 99 Beautiful Names of Allah (Asma ul Husna): full list with Arabic script, transliteration and meaning.",
               hub_intro="Al-Asma al-Husna means \"the most beautiful names\": the names of Allah found in the Qur'an and the hadith. "
                         "Below are all 99 names with their Arabic script, transliteration and a short meaning. Tap a name to open it.",
               crumbs_home="Bismillah", crumbs_hub="99 Names of Allah",
               page_title="{name} meaning: {ar} · 99 Names of Allah",
               page_desc="{name} ({ar}) is name {n} of the 99 Names of Allah (Asma ul Husna). Meaning: {meaning}",
               nth="99 Names of Allah · name {n}", meaning_h="Meaning",
               about="{name} is one of the Beautiful Names of Allah and number {n} in the list of the 99 Names. "
                     "The Bismillah app shows one name with its meaning on the home screen every day, so you can learn all 99, one day at a time.",
               prev="‹ Previous name", next="Next name ›", all="All 99 names",
               note="Transliterations and meanings are taken from the Bismillah app.",
               related="More", other_guides=[("How to find the Qibla direction", "/besmele/en/how-to-find-qibla/"),
                                              ("How prayer times are calculated", "/besmele/en/how-prayer-times-are-calculated/")]),
}


def build_esma():
    for lang in ("tr", "en"):
        t, names = T_ESMA[lang], NAMES[lang]
        other = "en" if lang == "tr" else "tr"
        hub = NAME_BASE[lang]
        crumbs = [(t["crumbs_home"], APPS["besmele"]["home"][lang]), (t["crumbs_hub"], hub)]
        items = "".join(
            f'<li><a href="{name_path(lang, i)}"><span class="ar" lang="ar">{ESC(n["arapca"])}</span>'
            f'<strong>{i + 1}. {ESC(n["baslik"])}</strong><span class="m">{ESC(n["metin"])}</span></a></li>'
            for i, n in enumerate(names))
        body = (f'  <h1>{ESC(t["hub_title"])}</h1>\n  <p class="intro">{ESC(t["hub_intro"])}</p>\n'
                f'  <ol class="names">{items}</ol>\n  <p class="note">{ESC(t["note"])}</p>\n' + related(t["related"], t["other_guides"]))
        schema = {"@context": "https://schema.org", "@type": "ItemList", "name": t["hub_title"], "numberOfItems": 99,
                  "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n["baslik"], "url": SITE + name_path(lang, i)}
                                      for i, n in enumerate(names)]}
        write(hub, page("besmele", lang, hub, {lang: hub, other: NAME_BASE[other]}, t["hub_title"], t["hub_desc"], body, crumbs, schema))
        for i, n in enumerate(names):
            p = name_path(lang, i)
            fmt = dict(name=n["baslik"], ar=n["arapca"], n=i + 1, meaning=n["metin"])
            pager = '<div class="pager">'
            pager += f'<a href="{name_path(lang, i - 1)}">{ESC(t["prev"])}</a>' if i > 0 else "<span></span>"
            pager += f'<a href="{hub}">{ESC(t["all"])}</a>'
            pager += f'<a href="{name_path(lang, i + 1)}">{ESC(t["next"])}</a>' if i < 98 else "<span></span>"
            pager += "</div>"
            body = (f'  <div class="name-hero"><span class="name-num">{ESC(t["nth"].format(**fmt))}</span>'
                    f'<div class="ar" lang="ar">{ESC(n["arapca"])}</div><h1 style="margin:0">{ESC(n["baslik"])}</h1></div>\n'
                    f'  <h2>{ESC(t["meaning_h"])}</h2>\n  <p class="intro">{ESC(n["metin"])}</p>\n'
                    f'  <p>{ESC(t["about"].format(**fmt))}</p>\n  {pager}\n')
            write(p, page("besmele", lang, p, {lang: p, other: name_path(other, i)},
                          t["page_title"].format(**fmt), t["page_desc"].format(**fmt), body,
                          crumbs + [(n["baslik"], p)]))


# ---------------------------------------------------------------- Besmele: how-to guides

def build_besmele_guides():
    q = {"tr": "/besmele/kible-nasil-bulunur/", "en": "/besmele/en/how-to-find-qibla/"}
    pt = {"tr": "/besmele/namaz-vakitleri-nasil-hesaplanir/", "en": "/besmele/en/how-prayer-times-are-calculated/"}
    esma = {"tr": ("Esmaül Hüsna: Allah'ın 99 ismi", NAME_BASE["tr"]), "en": ("The 99 Names of Allah", NAME_BASE["en"])}
    home = {"tr": ("Besmele", "/besmele/"), "en": ("Bismillah", "/besmele/en/")}
    G = {
        ("qibla", "tr"): ("Kıble Yönü Nasıl Bulunur? Telefonla Kolay Yöntem",
            "Kıble yönünü telefonun pusulasıyla bulmanın adımları, pusulanın neden şaşabileceği ve nasıl düzeltileceği.",
            "Kıble, namazda yönelinen Mekke'deki Kâbe'nin yönüdür. Bulunduğun yerden Kâbe'ye giden en kısa yol (büyük daire) hesaplanır ve bu yön pusula ile gösterilir.",
            [("Telefonla kıble bulma", ["Besmele'de Kıble ekranını aç; konumun telefonundan dışarı çıkmadan yön hesaplanır.",
                                        "Telefonu yere paralel, düz tut.", "Kâbe simgesi okun ucuna gelene kadar kendi etrafında dön.",
                                        "Simge ok ile hizalanınca kıble yönündesin; telefon hafifçe titreşir."]),
             ("Pusula yanlış gösteriyorsa", ["Metal eşyalardan, hoparlörlerden ve mıknatıslı kılıflardan uzaklaş.",
                                             "Telefonu havada birkaç kez 8 çizer gibi hareket ettir; pusula kendini kalibre eder.",
                                             "Konum izninin açık olduğundan emin ol: yön, bulunduğun yere göre hesaplanır."])],
            "Kıble yönü dünyanın her yerinde farklıdır: Türkiye'den güneydoğuya, Avrupa'nın çoğundan güneydoğuya, Amerika'dan ise kuzeydoğuya doğrudur. Bu yüzden harita üzerinde düz çizgi yerine küresel hesap kullanılır."),
        ("qibla", "en"): ("How to Find the Qibla Direction with Your Phone",
            "Step-by-step: find the Qibla with your phone's compass, why the compass can be off and how to fix it.",
            "The Qibla is the direction of the Kaaba in Mecca, which Muslims face in prayer. The shortest path (great circle) from where you are to the Kaaba is calculated and shown with your compass.",
            [("Finding the Qibla with your phone", ["Open the Qibla screen in Bismillah; the direction is calculated on your phone, your location never leaves it.",
                                                    "Hold your phone flat, parallel to the ground.", "Turn around until the Kaaba icon reaches the arrow.",
                                                    "When the icon lines up with the arrow you are facing the Qibla; the phone gives a gentle tap."]),
             ("If the compass looks wrong", ["Move away from metal objects, speakers and magnetic cases.",
                                             "Move your phone in a figure 8 a few times to recalibrate the compass.",
                                             "Make sure location access is on: the direction depends on where you are."])],
            "The Qibla points a different way in every place: south-east from Turkey and most of Europe, north-east from North America. That is why a spherical calculation is used instead of a straight line on a flat map."),
        ("times", "tr"): ("Namaz Vakitleri Nasıl Hesaplanır?",
            "İmsak, güneş, öğle, ikindi, akşam ve yatsı vakitlerinin güneşin konumuna göre nasıl hesaplandığı ve takvimler arasındaki farkın nedeni.",
            "Namaz vakitleri güneşin gökyüzündeki konumuna göre belirlenir. Bu yüzden her şehirde ve her gün farklıdır; konumun ve tarih bilinirse hesaplanabilir.",
            [("Vakitler ve güneş", ["İmsak (sabah): şafak sökerken, güneş ufkun belli bir derece altındayken başlar.",
                                    "Güneş: güneşin doğduğu an.", "Öğle: güneş en yüksek noktasını geçtikten hemen sonra.",
                                    "İkindi: bir cismin gölgesi belli bir uzunluğa ulaştığında.", "Akşam: güneş battığında.",
                                    "Yatsı: akşam kızıllığı kaybolup gökyüzü karardığında."]),
             ("Takvimler neden farklı?", ["İmsak ve yatsı için güneşin ufkun kaç derece altında sayılacağı yöntemden yönteme değişir (genelde 15–18 derece).",
                                          "Bazı kurumlar güvenlik payı (temkin) olarak birkaç dakika ekler ya da çıkarır.",
                                          "Besmele Türkiye'de Diyanet yöntemini, diğer ülkelerde o ülkede yaygın yöntemi otomatik seçer; Ayarlar → Hesaplama yöntemi bölümünden değiştirebilirsin."])],
            "Camindeki takvimle birkaç dakikalık fark görürsen sebebi genellikle yöntem ya da temkin farkıdır. Hangi yöntemi kullanacağını yerel camine ya da müftülüğe danışabilirsin."),
        ("times", "en"): ("How Are Prayer Times Calculated?",
            "How Fajr, sunrise, Dhuhr, Asr, Maghrib and Isha are calculated from the position of the sun, and why prayer timetables differ.",
            "Prayer times follow the position of the sun in the sky. That is why they change every day and in every city, and why they can be calculated from your location and the date.",
            [("The prayers and the sun", ["Fajr: dawn, when the sun is a certain angle below the horizon.", "Sunrise: the moment the sun rises.",
                                          "Dhuhr: just after the sun passes its highest point.", "Asr: when an object's shadow reaches a certain length.",
                                          "Maghrib: at sunset.", "Isha: when the twilight has gone and the sky is dark."]),
             ("Why timetables differ", ["Methods use different sun angles below the horizon for Fajr and Isha (usually between 15 and 18 degrees).",
                                        "Some authorities add or subtract a few minutes as a safety margin.",
                                        "Bismillah picks the common method for your country automatically; you can change it in Settings → Calculation method."])],
            "If your mosque's timetable differs by a few minutes, the reason is usually a different method or safety margin. Your local mosque can tell you which method they follow."),
    }
    links = {"qibla": q, "times": pt}
    for (key, lang), (title, desc, intro, sections, outro) in G.items():
        path = links[key][lang]
        body = f'  <h1>{ESC(title)}</h1>\n  <p class="intro">{ESC(intro)}</p>\n'
        for h, items in sections:
            body += f'  <h2>{ESC(h)}</h2>\n  <ol>' + "".join(f"<li>{ESC(i)}</li>" for i in items) + "</ol>\n"
        body += paras(ESC(outro)) + "\n"
        others = [(T_ESMA[lang]["other_guides"][0 if key == "times" else 1]), esma[lang]]
        body += related(T_ESMA[lang]["related"], others)
        write(path, page("besmele", lang, path, links[key], title, desc, body, [home[lang], (title, path)]))


# ---------------------------------------------------------------- Birbdoku: Queens guides (from the retired Crownly guides, 2026-11-25)
# Crownly left the App Store on 2026-11-23; Birbdoku is the same kind of puzzle (Queens rules) with two cockatiels.
# The old /crownly/ guide URLs redirect here (build_crownly_redirects).

BOARD = ["AABBB", "ACCBB", "DCCEB", "DDCEE", "DDEEE"]
CROWNS = {(2, 0), (0, 1), (3, 2), (1, 3), (4, 4)}
REGION = {"A": "#F7C6D9", "B": "#BFE3F8", "C": "#FFE08A", "D": "#C9E8B5", "E": "#E2CCF5"}


def bird_img(r, c):
    who = "pika" if (r + c) % 2 == 0 else "chiko"
    return f'<span class="crown"><img src="/birbdoku/img/board-{who}.png" alt="" width="40" height="40"></span>'


def board(label):
    cells = []
    for r, row in enumerate(BOARD):
        for c, reg in enumerate(row):
            e = [n for n, cond in (("et", r == 0 or BOARD[r - 1][c] != reg), ("eb", r == 4 or BOARD[r + 1][c] != reg),
                                   ("el", c == 0 or BOARD[r][c - 1] != reg), ("er", c == 4 or BOARD[r][c + 1] != reg)) if cond]
            cells.append(f'<div class="cell {" ".join(e)}" style="background:{REGION[reg]}">{bird_img(r, c) if (r, c) in CROWNS else ""}</div>')
    return f'  <div class="board" role="img" aria-label="{ESC(label)}">{"".join(cells)}</div>\n'


def shots(lang, names, alt):
    return ('  <div class="shots">' + "".join(
        f'<img src="/birbdoku/img/shots/{lang}-{n}.jpg" alt="{ESC(alt)}" width="540" height="1173" loading="lazy">' for n in names) + "</div>\n")


TECH = {
    "en": [("A bird's reach", "A bird rules out its row, its column, its color and every cell touching it, diagonals included. Mark those cells with an X right away."),
           ("Last cell", "If a color, row or column has only one open cell left, the bird must go there."),
           ("Color in one line", "If all open cells of a color sit in a single row (or column), that color's bird is in that line, so every other cell of the line is out."),
           ("Line inside one color", "If all open cells of a row (or column) belong to one color, the row's bird is that color's bird: the rest of the color is out."),
           ("Group squeeze", "If two colors can only fit in the same two rows, those two rows belong to them, and every other color's cells in those rows are out. The same works for three colors in three rows."),
           ("Blocking cell", "Imagine a bird on a cell. If it would leave some color, row or column with no open cell, that cell can't hold a bird.")],
    "tr": [("Kuşun etki alanı", "Bir kuş; satırını, sütununu, rengini ve çapraz dahil değdiği her kareyi eler. Bu karelere hemen X koy."),
           ("Son kare", "Bir renkte, satırda ya da sütunda tek boş kare kaldıysa kuş oraya gelir."),
           ("Tek hatta sıkışan renk", "Bir rengin tüm boş kareleri tek bir satırdaysa (ya da sütundaysa) o rengin kuşu o hattadır; hattın geri kalanı elenir."),
           ("Tek renge ait hat", "Bir satırın (ya da sütunun) tüm boş kareleri tek bir renkteyse satırın kuşu o rengin kuşudur; rengin geri kalanı elenir."),
           ("Grup sıkışması", "İki renk yalnızca aynı iki satıra sığıyorsa o iki satır onlarındır; başka renklerin o satırlardaki kareleri elenir. Üç renk ve üç satır için de geçerlidir."),
           ("Engelleyen kare", "Bir kareye kuş koyduğunu düşün. Bu kuş bir renkte, satırda ya da sütunda hiç boş kare bırakmıyorsa o kareye kuş gelemez.")],
}

BDG = {
    "en": dict(
        home=("Birbdoku", "/birbdoku/"),
        rules=("/birbdoku/queens-puzzle-rules/", "How to Play Queens: Rules of the Queens Logic Puzzle",
               "The rules of the Queens puzzle (also known as Star Battle) explained simply: one bird per row, column and color, and birds never touch."),
        strategy=("/birbdoku/queens-strategy/", "Queens Puzzle Strategy: 6 Techniques to Solve Any Board",
                  "Six logical techniques that solve every Queens puzzle without guessing, from a bird's reach to group squeezes."),
        alt=("/birbdoku/linkedin-queens-alternative/", "LinkedIn Queens Alternative: Play Queens Every Day on iPhone",
             "Love the LinkedIn Queens game? Birbdoku is a free iPhone and iPad game with the same rules, a new daily puzzle, a long level path and hints that explain the logic, played with two cockatiels."),
        board_label="A solved 5×5 Queens puzzle with birds", related="More guides"),
    "tr": dict(
        home=("Birbdoku", "/birbdoku/tr/"),
        rules=("/birbdoku/tr/queens-nasil-oynanir/", "Queens Nasıl Oynanır? Queens Mantık Bulmacası Kuralları",
               "Queens bulmacasının (Star Battle olarak da bilinir) kuralları sade bir dille: her satıra, sütuna ve renge bir kuş; kuşlar birbirine değmez."),
        strategy=("/birbdoku/tr/queens-stratejileri/", "Queens Bulmacası Taktikleri: Her Tahtayı Çözen 6 Teknik",
                  "Her Queens bulmacasını tahmin etmeden çözen altı mantık tekniği: kuşun etki alanından grup sıkışmasına."),
        alt=("/birbdoku/tr/linkedin-queens-alternatifi/", "LinkedIn Queens Alternatifi: iPhone'da Her Gün Queens Oyna",
             "LinkedIn'deki Queens oyununu seviyor musun? Birbdoku aynı kurallarla, her gün yeni bir bulmaca, uzun bir seviye yolu ve mantığı anlatan ipuçları sunan, iki sultan papağanıyla oynanan ücretsiz bir iPhone ve iPad oyunu."),
        board_label="Kuşlarla çözülmüş 5×5 Queens bulmacası", related="Diğer rehberler"),
}

BIRB_FACTS = {
    "en": ["A new daily puzzle at 07:00 UTC, the same board for everyone (from level 20).",
           "A long level path from a 4×4 starter to 10×10 boards, with hide-and-seek levels and Bird Duo (two birds per line) from level 50.",
           "Hints that name the technique and explain the next step; binoculars find one bird; Auto X marks the obvious cells.",
           "Two cockatiels, Pika and Chiko, with a different face in every cell, and a streak garden that grows each day you play.",
           "This year's and all-time rankings for every player, friends with player codes, Game Center leaderboards and achievements.",
           "iPhone and iPad, 23 languages, puzzles work offline. Free to play with ads; optional purchases remove them or add helpers."],
    "tr": ["Her gün 07:00 UTC'de (TR 10:00) herkese aynı yeni günlük bulmaca (20. seviyeden sonra).",
           "4×4 başlangıç tahtasından 10×10'a uzun bir seviye yolu; saklambaç seviyeleri ve 50. seviyeden sonra Kuş İkilisi (hat başına iki kuş).",
           "Tekniğin adını söyleyip sonraki adımı anlatan ipuçları; bir kuşu bulan dürbün; belli kareleri işaretleyen Otomatik X.",
           "Her karede farklı yüzüyle iki sultan papağanı Pika ve Çiko, oynadığın her gün büyüyen bir seri bahçesi.",
           "Herkese açık bu yıl ve tüm zamanlar sıralaması, oyuncu koduyla arkadaşlar, Game Center sıralamaları ve başarımlar.",
           "iPhone ve iPad, 23 dil, bulmacalar internetsiz. Reklamlı ve ücretsiz; isteğe bağlı satın almalar reklamı kaldırır ya da yardımcı ekler."],
}


def build_birbdoku_guides():
    for lang in ("en", "tr"):
        g = BDG[lang]
        other = BDG["tr" if lang == "en" else "en"]
        alts = lambda key: {lang: g[key][0], ("tr" if lang == "en" else "en"): other[key][0]}
        rel = lambda skip: related(g["related"], [(BIRB_PLAY[lang][1].split(":")[0], BIRB_PLAY[lang][0])]
                                            + [(g[k][1].split(":")[0], g[k][0]) for k in ("rules", "strategy", "alt") if k != skip]
                                            + [(BIRB_LIKE[lang][1].split(":")[0], BIRB_LIKE[lang][0])])
        en = lang == "en"

        # Rules
        path, title, desc = g["rules"]
        body = f'  <h1>{ESC(title)}</h1>\n  <p class="intro">{ESC(desc)}</p>\n'
        body += f'  <h2>{"The rules" if en else "Kurallar"}</h2>\n  <ol>' + "".join(f"<li>{ESC(x)}</li>" for x in (
            ["Place exactly one bird in every row.", "Place exactly one bird in every column.",
             "Place exactly one bird in every colored region.", "Birds may not touch each other, not even diagonally."] if en else
            ["Her satıra tam bir kuş koy.", "Her sütuna tam bir kuş koy.", "Her renkli bölgeye tam bir kuş koy.",
             "Kuşlar birbirine değemez, çapraz olarak da."])) + "</ol>\n"
        body += board(g["board_label"])
        body += paras(*([ESC("On an N×N board there are N rows, N columns and N colored regions, so a solved board always has exactly N "
                             "birds. A good puzzle has exactly one solution and can be solved with logic alone, without guessing."),
                         ESC("Queens is a version of the classic Star Battle puzzle with one star per line. It became popular as a quick daily "
                             "game; some apps draw queens or crowns, Birbdoku uses two cockatiels, Pika and Chiko.")] if en else
                        [ESC("N×N bir tahtada N satır, N sütun ve N renkli bölge vardır; bu yüzden çözülmüş tahtada her zaman tam N kuş "
                             "bulunur. İyi bir bulmacanın tek çözümü vardır ve tahmin etmeden, yalnızca mantıkla çözülür."),
                         ESC("Queens, hat başına bir yıldızlı klasik Star Battle bulmacasının bir türüdür. Kısa bir günlük oyun olarak "
                             "popüler oldu; bazı uygulamalar vezir ya da taç çizer, Birbdoku'da iki sultan papağanı Pika ve Çiko var.")])) + "\n"
        body += f'  <h2>{"How to start" if en else "Nasıl başlanır"}</h2>\n  <ol>' + "".join(f"<li>{ESC(x)}</li>" for x in (
            ["Look for the smallest color or a color squeezed into one row or column.",
             "Mark cells that can't hold a bird with an X (tap once in Birbdoku; drag to mark many). X marks are as important as birds.",
             "Every time you place a bird (double-tap), mark its row, column, color and the eight cells around it.",
             "When you get stuck, look for a color whose open cells all sit in one line."] if en else
            ["En küçük renge ya da tek bir satıra veya sütuna sıkışmış renge bak.",
             "Kuş gelemeyecek karelere X koy (Birbdoku'da bir dokunuş; çok kareye sürükle). X'ler kuşlar kadar önemlidir.",
             "Her kuş koyduğunda (çift dokunuş) satırına, sütununa, rengine ve çevresindeki sekiz kareye X koy.",
             "Takılınca boş karelerinin hepsi tek bir hatta olan bir renk ara."])) + "</ol>\n"
        body += shots(lang, ["play", "hint"], "Birbdoku" if en else "Birbdoku")
        body += rel("rules")
        write(path, page("birbdoku", lang, path, alts("rules"), title, desc, body, [g["home"], (title, path)]))

        # Strategy
        path, title, desc = g["strategy"]
        body = f'  <h1>{ESC(title)}</h1>\n  <p class="intro">{ESC(desc)}</p>\n'
        for i, (h, p) in enumerate(TECH[lang]):
            body += f"  <h2>{i + 1}. {ESC(h)}</h2>\n  <p>{ESC(p)}</p>\n"
        body += paras(ESC("Birbdoku's hints use exactly these techniques: when you are stuck, a hint names the technique, highlights the "
                          "row, column or color it is about and explains the step."
                          if en else
                          "Birbdoku'nun ipuçları tam olarak bu teknikleri kullanır: takıldığında ipucu tekniğin adını söyler, ilgili satırı, sütunu "
                          "ya da rengi vurgular ve adımı açıklar.")) + "\n"
        body += rel("strategy")
        write(path, page("birbdoku", lang, path, alts("strategy"), title, desc, body, [g["home"], (title, path)]))

        # LinkedIn Queens alternative
        path, title, desc = g["alt"]
        body = f'  <h1>{ESC(title)}</h1>\n  <p class="intro">{ESC(desc)}</p>\n'
        body += paras(ESC("LinkedIn's Queens is one puzzle a day, and then it's over until tomorrow. If you want more, Birbdoku gives you the "
                          "same kind of puzzle with the same rules (one in every row, column and color, no touching), with birds instead of "
                          "crowns, designed as a cozy iPhone and iPad game." if en else
                          "LinkedIn'deki Queens günde bir bulmaca sunar, sonra ertesi güne kadar bitti. Daha fazlasını istiyorsan Birbdoku aynı "
                          "kurallarla (her satıra, sütuna ve renge bir tane, birbirine değmeden) taç yerine kuşlarla aynı türde bulmacalar sunan, "
                          "iPhone ve iPad için rahat bir oyun."))
        body += f'\n  <h2>{"What you get in Birbdoku" if en else "Birbdoku’da neler var"}</h2>\n  <ul>' + "".join(
            f"<li>{ESC(x)}</li>" for x in BIRB_FACTS[lang]) + "</ul>\n"
        body += shots(lang, ["play", "big", "garden"], "Birbdoku")
        body += paras(ESC("Birbdoku is an independent game and is not affiliated with or endorsed by LinkedIn. Queens and Star Battle are names of a puzzle type."
                          if en else "Birbdoku bağımsız bir oyundur; LinkedIn ile bir bağlantısı yoktur ve LinkedIn tarafından desteklenmez. "
                          "Queens ve Star Battle bir bulmaca türünün adlarıdır.")).replace("<p>", '<p class="note">') + "\n"
        body += rel("alt")
        write(path, page("birbdoku", lang, path, alts("alt"), title, desc, body, [g["home"], (title, path)]))


# ---------------------------------------------------------------- Birbdoku: playable web daily

BIRB_PLAY = {
    "en": ("/birbdoku/daily-queens-puzzle/", "Daily Queens Puzzle: Play Today's Birbdoku Bird Puzzle Online",
           "Play today's Queens logic puzzle free in your browser: one bird in every row, column and color, and birds never touch. "
           "A new board every day at 07:00 UTC, the same one as the daily puzzle in the Birbdoku app."),
    "tr": ("/birbdoku/tr/gunluk-queens-bulmacasi/", "Günlük Queens Bulmacası: Bugünün Birbdoku Kuş Bulmacasını Online Çöz",
           "Bugünün Queens mantık bulmacasını tarayıcında ücretsiz çöz: her satıra, sütuna ve renge bir kuş, kuşlar birbirine değmez. "
           "Her gün 07:00 UTC'de yeni tahta; Birbdoku uygulamasındaki günlük bulmacayla aynı."),
}
PLAY_TEXT = {
    "en": dict(crown="bird", dot="X", empty="empty", cell="Row {r}, column {c}", left="Birds left: {n}",
               next="Next puzzle in {t}", ready="A new puzzle is ready. Reload the page.", solved="Solved in {t}!",
               share="Share result", copied="Copied", error="Today's puzzle could not be loaded. Check your connection and reload."),
    "tr": dict(crown="kuş", dot="X", empty="boş", cell="{r}. satır, {c}. sütun", left="Kalan kuş: {n}",
               next="Yeni bulmacaya {t}", ready="Yeni bulmaca hazır. Sayfayı yenile.", solved="{t} sürede çözdün!",
               share="Sonucu paylaş", copied="Kopyalandı", error="Bugünün bulmacası yüklenemedi. Bağlantını kontrol edip sayfayı yenile."),
}


def asset_version(rel):
    """Short content hash for cache busting (?v=…), so browsers fetch play.js/play.css again after a change."""
    import hashlib
    with open(os.path.join(ROOT, rel.lstrip("/")), "rb") as f:
        return hashlib.md5(f.read()).hexdigest()[:8]


def build_birbdoku_play():
    js_v, css_v = asset_version("/birbdoku/play.js"), asset_version("/birbdoku/play.css")
    for lang in ("en", "tr"):
        en = lang == "en"
        path, title, desc = BIRB_PLAY[lang]
        other = BIRB_PLAY["tr" if en else "en"][0]
        g = BDG[lang]
        t = dict(PLAY_TEXT[lang])
        cfg = json.dumps({"lang": lang, "url": SITE + path, "t": t}, ensure_ascii=False)
        store = f"https://apps.apple.com/{'tr/' if lang == 'tr' else ''}app/apple-store/id{APPS['birbdoku']['id']}?pt=129592179&ct=webdaily&mt=8"
        h1 = "Today's Queens Puzzle" if en else "Bugünün Queens Bulmacası"
        intro = ("Place one bird in every row, column and colored region. Birds never touch, not even diagonally. "
                 "Tap a cell once for an X, twice for a bird, or drag to mark many cells." if en else
                 "Her satıra, sütuna ve renkli bölgeye bir kuş koy. Kuşlar birbirine değmez, çapraz da. "
                 "Kareye bir kez dokun X, iki kez kuş; sürükleyerek çok kareyi işaretle.")
        body = f'  <h1>{ESC(h1)}</h1>\n  <p class="intro">{ESC(intro)}</p>\n'
        body += f"""  <section class="cq loading" id="cq" aria-label="{ESC(h1)}">
    <div class="cq-head"><span class="cq-date" id="cq-date"></span><span class="cq-time" id="cq-time" aria-label="{'Time' if en else 'Süre'}">0:00</span></div>
    <div class="cq-board" id="cq-board" role="grid" aria-label="{'Puzzle board' if en else 'Bulmaca tahtası'}"></div>
    <div class="cq-tools"><span class="cq-count" id="cq-count"></span>
      <button type="button" id="cq-undo" disabled>{'Undo' if en else 'Geri al'}</button>
      <button type="button" id="cq-clear" disabled>{'Clear' if en else 'Temizle'}</button></div>
    <p class="cq-status" id="cq-status" aria-live="polite"></p>
    <div class="cq-result" id="cq-result" hidden>
      <p>{'Solved!' if en else 'Çözdün!'}</p>
      <p class="big" id="cq-result-time">0:00</p>
      <button type="button" class="cq-share" id="cq-share">{ESC(t['share'])}</button>
      <p class="next" id="cq-next"></p>
      <p class="more">{ESC('Want more? Birbdoku has a long level path up to 10×10, hide-and-seek levels, Bird Duo, a streak garden and rankings for every player.' if en else 'Daha fazlası mı? Birbdoku’da 10×10’a uzanan bir seviye yolu, saklambaç seviyeleri, Kuş İkilisi, seri bahçesi ve herkese açık sıralamalar var.')}</p>
      <a class="store" href="{ESC(store)}">{ESC(STORE_LABEL[lang])}</a>
    </div>
  </section>
  <script>window.BIRB_PLAY = {cfg};</script>
  <script src="/birbdoku/play.js?v={js_v}" defer></script>
"""
        body += f'  <h2>{"How to play Queens" if en else "Queens nasıl oynanır"}</h2>\n  <ol>' + "".join(f"<li>{ESC(x)}</li>" for x in (
            ["Place exactly one bird in every row and every column.", "Place exactly one bird in every colored region.",
             "Birds may not touch each other, not even diagonally.",
             "Use X marks for cells that can't hold a bird. Every puzzle has exactly one solution, so you never have to guess."] if en else
            ["Her satıra ve her sütuna tam bir kuş koy.", "Her renkli bölgeye tam bir kuş koy.", "Kuşlar birbirine değemez, çapraz da.",
             "Kuş gelemeyecek kareleri X ile işaretle. Her bulmacanın tek çözümü var; tahmin etmen gerekmez."])) + "</ol>\n"
        faq = ([("When does a new puzzle come out?", "Every day at 07:00 UTC, at the same moment for everyone in the world."),
                ("Is it the same puzzle as in the app?", "Yes. The web puzzle is Birbdoku's daily puzzle. In the app the daily opens after level 20, next to the level path, hide-and-seek levels, Bird Duo, a streak garden and rankings for every player."),
                ("Is it free?", "Yes, today's puzzle is free here and in the app. Your progress is saved in this browser until the next puzzle."),
                ("Can I play more than one puzzle a day?", "Yes, in the Birbdoku app for iPhone and iPad: the level path goes from 4×4 to 10×10 boards.")] if en else
               [("Yeni bulmaca ne zaman çıkıyor?", "Her gün 07:00 UTC'de (Türkiye saatiyle 10:00), dünyadaki herkes için aynı anda."),
                ("Uygulamadakiyle aynı bulmaca mı?", "Evet. Web bulmacası Birbdoku'nun günlük bulmacasıdır. Uygulamada günlük bulmaca 20. seviyeden sonra açılır; yanında seviye yolu, saklambaç seviyeleri, Kuş İkilisi, seri bahçesi ve herkese açık sıralamalar var."),
                ("Ücretsiz mi?", "Evet, bugünün bulmacası burada da uygulamada da ücretsiz. İlerlemen yeni bulmacaya kadar bu tarayıcıda saklanır."),
                ("Günde birden fazla bulmaca çözebilir miyim?", "Evet, iPhone ve iPad için Birbdoku uygulamasında: seviye yolu 4×4'ten 10×10 tahtalara uzanır.")])
        body += f'  <h2>{"Questions" if en else "Sorular"}</h2>\n' + "".join(f"  <h3>{ESC(q)}</h3>\n  <p>{ESC(a)}</p>\n" for q, a in faq)
        body += related(g["related"], [(g[k][1].split(":")[0], g[k][0]) for k in ("rules", "strategy", "alt")]) + "\n"
        schema = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
        write(path, page("birbdoku", lang, path, {lang: path, ("tr" if en else "en"): other}, title, desc, body,
                         [g["home"], (title, path)], schema=schema, head=f'\n  <link rel="stylesheet" href="/birbdoku/play.css?v={css_v}">'))


# ---------------------------------------------------------------- Quick Wits: party game guides

def steps(h, items, ordered=True):
    tag = "ol" if ordered else "ul"
    return f'  <h2>{ESC(h)}</h2>\n  <{tag}>' + "".join(f"<li>{ESC(i)}</li>" for i in items) + f"</{tag}>\n"


def defs(h, items):
    """A heading followed by named items: [(name, text)]."""
    return f'  <h2>{ESC(h)}</h2>\n' + "".join(f"  <h3>{ESC(n)}</h3>\n  <p>{ESC(t)}</p>\n" for n, t in items)


QG = {
    "en": dict(
        home=("Quick Wits", "/quickwits/"), related="More guides",
        phone=("/quickwits/games-to-play-with-friends-on-one-phone/", "Games to Play with Friends on One Phone",
               "How pass-and-play party games work on one iPhone, which kinds of games suit them best, and how to run a great game night with up to 8 players."),
        reaction=("/quickwits/reaction-time-test/", "Reaction Time Test: How Fast Are Your Reflexes?",
                  "Test your reaction time right here: tap when the box turns green. What is a normal reaction time, why it changes and how to get faster."),
        group=("/quickwits/group-games-for-game-night/", "Group Games for Game Night: 7 Mind Games for 3 to 12 Players",
               "Seven group games where your score depends on what everyone else picks: majority, minority, two thirds of the average and more. Rules and tactics."),
    ),
    "tr": dict(
        home=("Kıvrak Zeka", "/quickwits/tr/"), related="Diğer rehberler",
        phone=("/quickwits/tr/tek-telefonla-oynanan-oyunlar/", "Tek Telefonla Arkadaşlarla Oynanacak Oyunlar",
               "Tek iPhone'u elden ele dolaştırarak oynanan parti oyunları nasıl işler, hangi oyunlar buna uygun ve 8 kişilik keyifli bir oyun gecesi nasıl kurulur."),
        reaction=("/quickwits/tr/refleks-testi/", "Refleks Testi: Tepki Süren Kaç Milisaniye?",
                  "Tepki süreni hemen burada ölç: kutu yeşile dönünce dokun. Normal tepki süresi kaç ms, neden değişir ve nasıl hızlanırsın?"),
        group=("/quickwits/tr/oyun-gecesi-grup-oyunlari/", "Oyun Gecesi İçin Grup Oyunları: 3–12 Kişilik 7 Akıl Oyunu",
               "Puanının herkesin seçimine bağlı olduğu yedi grup oyunu: çoğunluk, azınlık, ortalamanın üçte ikisi ve daha fazlası. Kurallar ve taktikler."),
    ),
}

RT_TEXT = {
    "en": dict(start="Tap to start", start_sub="Wait for green, then tap as fast as you can.", wait="Wait for green…", wait_sub="",
               go="Tap!", early="Too soon!", again="Tap to try again.", next="Try {n} of 5. Tap for the next one.",
               avg="Your average: {ms} ms. Tap to start over.", label="Reaction time test"),
    "tr": dict(start="Başlamak için dokun", start_sub="Yeşili bekle, sonra olabildiğince hızlı dokun.", wait="Yeşili bekle…", wait_sub="",
               go="Dokun!", early="Çok erken!", again="Tekrar denemek için dokun.", next="5 denemeden {n}. Sıradaki için dokun.",
               avg="Ortalaman: {ms} ms. Baştan başlamak için dokun.", label="Refleks testi"),
}

RT_STYLE = """
  <style>
    .rt { display: flex; flex-direction: column; justify-content: center; align-items: center; gap: 6px; width: 100%; min-height: 240px;
          margin: 8px 0 28px; padding: 24px 16px; border: 0; border-radius: 24px; cursor: pointer; font: inherit; color: #fff;
          background: #3d2660; touch-action: manipulation; user-select: none; -webkit-user-select: none; transition: background .08s; }
    .rt strong { font-family: var(--serif); font-size: clamp(34px, 7vw, 54px); line-height: 1.1; }
    .rt span { font-size: 17px; opacity: .9; min-height: 1.6em; }
    .rt.wait { background: #b8402f; } .rt.go { background: #23935a; } .rt.early { background: #8a5a00; }
    .rt:focus-visible { outline: 3px solid var(--gold); outline-offset: 3px; }
  </style>"""


def reaction_widget(lang):
    t = RT_TEXT[lang]
    js = """
  <script>
  (function () {
    var T = %s, b = document.getElementById("rt"), big = b.querySelector("strong"), small = b.querySelector("span");
    var state = "idle", start = 0, timer = 0, results = [];
    function show(cls, a, c) { b.className = "rt " + cls; big.textContent = a; small.textContent = c; }
    function press(e) {
      if (e) e.preventDefault();
      if (state === "wait") { clearTimeout(timer); state = "early"; show("early", T.early, T.again); return; }
      if (state === "go") {
        var ms = Math.round(performance.now() - start);
        results.push(ms); state = "done";
        if (results.length < 5) { show("", ms + " ms", T.next.replace("{n}", results.length)); }
        else {
          var avg = Math.round(results.reduce(function (s, x) { return s + x; }, 0) / results.length);
          show("", ms + " ms", T.avg.replace("{ms}", avg)); results = [];
        }
        return;
      }
      state = "wait"; show("wait", T.wait, T.wait_sub);
      timer = setTimeout(function () { state = "go"; start = performance.now(); show("go", T.go, ""); }, 1500 + Math.random() * 2500);
    }
    b.addEventListener("pointerdown", press);
    b.addEventListener("keydown", function (e) { if ((e.key === " " || e.key === "Enter") && !e.repeat) press(e); });
  })();
  </script>
""" % json.dumps(t, ensure_ascii=False)
    return (f'  <button type="button" class="rt" id="rt" aria-label="{ESC(t["label"])}" aria-live="polite">'
            f'<strong>{ESC(t["start"])}</strong><span>{ESC(t["start_sub"])}</span></button>\n' + js)


def build_quickwits_guides():
    for lang in ("en", "tr"):
        g = QG[lang]
        other = QG["tr" if lang == "en" else "en"]
        alts = lambda key: {lang: g[key][0], ("tr" if lang == "en" else "en"): other[key][0]}
        rel = lambda skip: related(g["related"], [(g[k][1].split(":")[0], g[k][0]) for k in ("phone", "reaction", "group") if k != skip])
        en = lang == "en"

        # One phone, pass and play
        path, title, desc = g["phone"]
        body = f'  <h1>{ESC(title)}</h1>\n  <p class="intro">{ESC(desc)}</p>\n'
        body += paras(ESC("You don't need a deck of cards or a board game box for a good game night. One phone on the table is enough: "
                          "everyone plays the same round in turn, the phone goes to the next person, and the scores come out together at the end."
                          if en else
                          "İyi bir oyun gecesi için deste ya da kutu oyunu gerekmez. Masada tek telefon yeter: herkes aynı turu sırayla oynar, "
                          "telefon sıradakine geçer ve puanlar sonunda birlikte açıklanır.")) + "\n"
        body += steps("How pass-the-phone works" if en else "Telefonu pasla nasıl oynanır",
                      ["Write everyone's name once, up to 8 players.",
                       "Pick a few games and how many rounds each.",
                       "The first player plays a short round, a few seconds long, then hands the phone on.",
                       "Each player gets exactly the same round, so nobody gets an easier question.",
                       "When everyone has played, the results of the round are revealed together."] if en else
                      ["Herkesin adını bir kez yaz, 8 kişiye kadar.",
                       "Birkaç oyun ve her biri için tur sayısını seç.",
                       "İlk oyuncu birkaç saniyelik kısa turunu oynar, telefonu sıradakine verir.",
                       "Her oyuncuya birebir aynı tur gelir; kimseye daha kolay soru düşmez.",
                       "Herkes oynayınca turun sonuçları birlikte açıklanır."])
        body += defs("Games that work best on one phone" if en else "Tek telefonda en iyi giden oyunlar",
                     [("Reflex", "Quick Draw, Balloon Pop, Star or Bomb and Colour Trap: the whole table watches while one person taps."),
                      ("Visual and memory", "Dot Flash, Odd Shade, Chimp Test and Where Was It?: short, quiet rounds that everybody understands at a glance."),
                      ("Prediction", "Will It Fall?, Billiards, Ballpark, What Year? and Map Pin: guesses spark the most arguments when the answer comes out."),
                      ("The phone itself", "Tilt it, blow into the microphone or count the buzzes: games that only a phone can do.")] if en else
                     [("Refleks", "Silahşor, Balon Patlat, Bombaya Basma ve Renk Tuzağı: biri dokunurken bütün masa izler."),
                      ("Görsel ve hafıza", "Nokta Şimşeği, Farklı Ton, Şempanze Testi ve Neredeydi?: herkesin bir bakışta anladığı kısa, sessiz turlar."),
                      ("Tahmin", "Devrilir mi?, Bilardo, Tahmin Et, Hangi Yıl? ve Haritada Bul: cevap açıklanınca en çok tartışma bunlarda çıkar."),
                      ("Telefonun kendisi", "Eğ, mikrofona üfle ya da titreşimleri say: yalnız bir telefonla oynanabilecek oyunlar.")])
        body += steps("Tips for a great game night" if en else "Keyifli bir oyun gecesi için ipuçları",
                      ["Start with 5 games and 3 rounds each: about 15 minutes for 4 players.",
                       "Mix kinds: a reflex game, a guessing game, a memory game, then a group game.",
                       "With 3 or more players, add a group game; scores depend on what the others pick, which starts the best debates.",
                       "If everyone has their phone, open an online room instead: everyone plays at the same moment, up to 12 players.",
                       "Pass-the-phone works offline, so it's handy on a trip, in a cabin or at a family dinner."] if en else
                      ["5 oyun ve her birinde 3 turla başla: 4 kişi için yaklaşık 15 dakika.",
                       "Türleri karıştır: bir refleks, bir tahmin, bir hafıza, ardından bir grup oyunu.",
                       "3 ve daha fazla kişiyseniz bir grup oyunu ekle; puan diğerlerinin seçimine bağlı olduğu için en güzel tartışmalar orada çıkar.",
                       "Herkesin telefonu yanındaysa online oda aç: herkes aynı anda oynar, 12 kişiye kadar.",
                       "Telefonu pasla internetsiz çalışır; yolculukta, yazlıkta ya da aile yemeğinde işe yarar."], ordered=False)
        body += rel("phone")
        write(path, page("quickwits", lang, path, alts("phone"), title, desc, body, [g["home"], (title, path)]))

        # Reaction time test
        path, title, desc = g["reaction"]
        body = f'  <h1>{ESC(title)}</h1>\n  <p class="intro">{ESC(desc)}</p>\n'
        body += reaction_widget(lang)
        body += f'  <h2>{"What is a normal reaction time?" if en else "Normal tepki süresi kaç ms?"}</h2>\n'
        body += paras(*([ESC("For a simple test like this one, where you react to one signal you are already waiting for, most adults land "
                             "somewhere between 200 and 300 milliseconds. Around 250 ms is typical; under 200 ms is very quick."),
                         ESC("A screen adds its own delay: the display, the touch sensor and the browser all take a few milliseconds, so "
                             "the same person can score differently on different devices. Compare yourself on the same phone, not with a friend's laptop.")] if en else
                        [ESC("Bunun gibi basit bir testte, yani beklediğin tek bir işarete tepki verdiğinde yetişkinlerin çoğu 200 ile 300 "
                             "milisaniye arasında kalır. 250 ms civarı olağandır; 200 ms'nin altı çok hızlıdır."),
                         ESC("Ekranın da kendi gecikmesi var: ekran, dokunmatik algılayıcı ve tarayıcı birkaç milisaniye ekler; aynı kişi farklı "
                             "cihazlarda farklı sonuç alabilir. Kendini arkadaşının bilgisayarıyla değil, aynı telefonla karşılaştır.")])) + "\n"
        body += steps("What changes your reaction time" if en else "Tepki süreni neler değiştirir", (
            ["Sleep and tiredness: a short night slows you down more than almost anything else.",
             "Warming up: the first few tries are usually the slowest.",
             "Attention: looking straight at the spot where the signal comes is faster than looking around it.",
             "Choices: when you must decide what to do (tap the green, not the yellow), reaction time grows."] if en else
            ["Uyku ve yorgunluk: kısa bir gece seni neredeyse her şeyden çok yavaşlatır.",
             "Isınma: ilk birkaç deneme genelde en yavaşıdır.",
             "Dikkat: işaretin geleceği noktaya doğrudan bakmak, çevresine bakmaktan hızlıdır.",
             "Seçim: ne yapacağına karar vermen gerekince (sarıya değil yeşile dokun) tepki süresi uzar."]), ordered=False)
        body += steps("How to get faster" if en else "Nasıl hızlanırsın", (
            ["Rest your finger just above the screen instead of lifting it from far away.",
             "Don't guess the moment: anticipating leads to false starts, which cost more than a slow tap.",
             "Practise little and often; short daily sessions beat one long one.",
             "Play against friends: a little rivalry makes almost everyone faster."] if en else
            ["Parmağını uzaktan kaldırmak yerine ekranın hemen üstünde beklet.",
             "Anı tahmin etmeye çalışma: önceden basmak erken başlamaya yol açar, bu da yavaş dokunuştan pahalıya patlar.",
             "Az ama sık çalış; her gün kısa denemeler tek bir uzun denemeden iyidir.",
             "Arkadaşlarınla yarış: biraz rekabet neredeyse herkesi hızlandırır."]))
        body += paras(ESC("Quick Wits turns this into a party game: in Quick Draw two or more players wait for green and the first to tap wins, "
                          "with a yellow bait to catch the jumpy ones. Balloon Pop, Star or Bomb and Colour Trap test reflexes with a decision on top. "
                          "Timing is measured on each player's own phone, so a slow connection never costs points."
                          if en else
                          "Kıvrak Zeka bunu bir parti oyununa çevirir: Silahşor'da iki ya da daha fazla oyuncu yeşili bekler, ilk dokunan kazanır; "
                          "aceleci olanları yakalamak için bir de sarı tuzak var. Balon Patlat, Bombaya Basma ve Renk Tuzağı refleksin üstüne bir karar ekler. "
                          "Süre her oyuncunun kendi telefonunda ölçülür; yavaş bağlantı puan kaybettirmez.")) + "\n"
        body += rel("reaction")
        write(path, page("quickwits", lang, path, alts("reaction"), title, desc, body, [g["home"], (title, path)], head=RT_STYLE))

        # Group games
        path, title, desc = g["group"]
        body = f'  <h1>{ESC(title)}</h1>\n  <p class="intro">{ESC(desc)}</p>\n'
        body += paras(ESC("In most quiz games there is one right answer. In these there isn't: the answer that scores is the one that fits "
                          "the group. You have to guess how your friends think, which is why they work best with 3 to 12 people who know each other."
                          if en else
                          "Çoğu bilgi yarışmasında tek bir doğru cevap vardır. Bunlarda yok: puan getiren cevap, gruba uyan cevaptır. "
                          "Arkadaşlarının nasıl düşündüğünü tahmin etmen gerekir; bu yüzden birbirini tanıyan 3 ila 12 kişiyle en iyi gider.")) + "\n"
        games = ([("Crowd Mind", "There is no right answer, only the majority. Everyone answers the same question in secret; the most popular answer scores best. Tactic: pick the obvious answer, not your favourite."),
                  ("Minority Wins", "Two options, one secret pick. Everyone on the side fewer people chose wins. Tactic: if the table looks predictable, go against it, but so will the others."),
                  ("Two Thirds", "Everyone picks a number from 0 to 100. The target is two thirds of the average of all picks. A classic of game theory: in theory everyone should say 0, in real groups the winning number is usually much higher."),
                  ("Lowest Unique", "Pick a number from 1 to 20. The smallest number that only one person picked wins. Tactic: 1 and 2 are crowded; the sweet spot is often a little higher."),
                  ("Same Wavelength", "A clue sits between two extremes, like 'cold' and 'hot'. Place the marker where you think it belongs; the closer to the group's middle, the more points."),
                  ("Dilemma", "A would-you-rather question. Make your own pick, then guess what share of the table picked the first option."),
                  ("Place Your Bets", "An estimation question. Type your guess, then bet on who will be closest, which can be you.")] if en else
                 [("Çoğunluk", "Doğru cevap yok, yalnız çoğunluk var. Herkes aynı soruyu gizlice cevaplar; en çok seçilen cevap en çok puanı alır. Taktik: en sevdiğini değil, en akla geleni seç."),
                  ("Azınlık Kazanır", "İki seçenek, gizli bir seçim. Daha az kişinin seçtiği taraftaki herkes kazanır. Taktik: masa tahmin edilebilir görünüyorsa tersine git; ama diğerleri de öyle düşünebilir."),
                  ("Üçte İki", "Herkes 0 ile 100 arasında bir sayı seçer. Hedef, tüm seçimlerin ortalamasının üçte ikisidir. Oyun kuramının bir klasiği: kâğıt üstünde herkes 0 demeli, gerçek gruplarda kazanan sayı çoğu zaman çok daha yüksektir."),
                  ("En Küçük Tek", "1 ile 20 arasında bir sayı seç. Yalnız bir kişinin seçtiği en küçük sayı kazanır. Taktik: 1 ve 2 kalabalıktır; doğru yer çoğu zaman biraz daha yukarıdadır."),
                  ("Aynı Frekans", "Bir ipucu iki uç arasında durur, örneğin 'soğuk' ve 'sıcak'. İşareti ait olduğunu düşündüğün yere koy; grubun ortasına ne kadar yakınsan o kadar puan."),
                  ("İkilem", "Bir 'hangisini seçerdin' sorusu. Kendi seçimini yap, sonra masanın yüzde kaçının ilk seçeneği seçtiğini tahmin et."),
                  ("Bahisler Açıldı", "Bir tahmin sorusu. Tahminini yaz, sonra en yakın kimin olacağına bahis koy; bu sen de olabilirsin.")])
        body += defs("The games" if en else "Oyunlar", games)
        body += paras(ESC("In Quick Wits these games run in a pass-the-phone match or in an online room where everyone answers at the same "
                          "moment on their own phone; results appear together so nobody can copy. Mix them with a few reflex rounds for a full evening."
                          if en else
                          "Kıvrak Zeka'da bu oyunlar telefonu pasla maçında ya da herkesin aynı anda kendi telefonundan cevap verdiği online odada "
                          "oynanır; sonuçlar birlikte açıklanır, kimse kopya çekemez. Dolu bir akşam için araya birkaç refleks turu ekle.")) + "\n"
        body += rel("group")
        write(path, page("quickwits", lang, path, alts("group"), title, desc, body, [g["home"], (title, path)]))


# ---------------------------------------------------------------- Brickhaven: cozy building guides

BG = {
    "en": dict(
        home=("Brickhaven", "/brickhaven/"), related="More guides",
        cozy=("/brickhaven/cozy-offline-building-game/", "A Cozy Offline Building Game for iPhone and iPad",
              "Looking for a relaxing game with no timers and no internet needed? Brickhaven lets you rebuild a seaside town one brick at a time."),
        tips=("/brickhaven/beginners-guide/", "Brickhaven Beginner's Guide: 8 Tips to Build Faster",
              "Eight tips for new builders: reading the blueprint, carrying more bricks, which skills to pick first and designing your own house."),
        buildings=("/brickhaven/buildings/", "All 9 Buildings in Brickhaven: Owners, Order and What Makes Each One Special",
                   "The nine story buildings of Brickhaven in order, from Martha's Bakery to the Train Station: who lives there, what is new in each and which ones are free."),
        skills=("/brickhaven/skill-tree/", "Brickhaven Skill Tree: Which Skills to Unlock First",
                "Every skill in Brickhaven explained: Strong Arms, Skilled Hands, the Brick Magnet, the lift and the rest, with a sensible order to spend your points."),
        design=("/brickhaven/design-your-own-house/", "Design Your Own House: The Architect's Table in Brickhaven",
                "Draw your own house, shop, café or farm on iPhone and iPad, pick the colors and windows, then build it by hand on your own lot."),
    ),
    "tr": dict(
        home=("Brickhaven", "/brickhaven/tr/"), related="Diğer rehberler",
        cozy=("/brickhaven/tr/internetsiz-rahatlatici-insa-oyunu/", "İnternetsiz, Rahatlatıcı Bir İnşa Oyunu: iPhone ve iPad",
              "Zamanlayıcısız, internet gerektirmeyen sakin bir oyun mu arıyorsun? Brickhaven'da bir sahil kasabasını tuğla tuğla yeniden kurarsın."),
        tips=("/brickhaven/tr/baslangic-rehberi/", "Brickhaven Başlangıç Rehberi: Daha Hızlı İnşa İçin 8 İpucu",
              "Yeni ustalar için sekiz ipucu: planı okumak, daha çok tuğla taşımak, önce hangi yetenekleri almak ve kendi evini tasarlamak."),
        buildings=("/brickhaven/tr/binalar/", "Brickhaven'daki 9 Bina: Sahipleri, Sırası ve Özellikleri",
                   "Brickhaven'ın dokuz hikâye binası sırasıyla, Martha'nın Fırını'ndan Tren İstasyonu'na: kim yaşıyor, her binada ne yeni ve hangileri ücretsiz."),
        skills=("/brickhaven/tr/ustalik-agaci/", "Brickhaven Ustalık Ağacı: Önce Hangi Beceriler Alınmalı?",
                "Brickhaven'daki bütün beceriler: Güçlü Kollar, Usta Eller, Tuğla Mıknatısı, asansör ve diğerleri; puanları harcamak için mantıklı bir sıra."),
        design=("/brickhaven/tr/ev-tasarlama-oyunu/", "Ev Tasarlama Oyunu: Kendi Evini Çiz, Tuğla Tuğla Kur",
                "iPhone ve iPad'de kendi evini, dükkânını, kafeni ya da çiftliğini çiz; renkleri ve pencereleri seç, sonra kendi arsana tuğla tuğla kur."),
    ),
}


def brickhaven_more(lang, g, alts, rel, shot):
    """Buildings list, skill tree and Architect's Table guides."""
    en = lang == "en"
    crumbs = lambda title, path: [g["home"], (title, path)]

    # All nine buildings
    path, title, desc = g["buildings"]
    body = f'  <h1>{ESC(title)}</h1>\n  <p class="intro">{ESC(desc)}</p>\n'
    body += paras(ESC("Brickhaven's story has nine buildings. You build them in order, every brick by hand, and each one is bigger "
                      "or taller than the last: the Bakery takes about 500 bricks, the Fire Station about 1,400. The first two are "
                      "free; the Whole Town, a one-time purchase, opens the other seven."
                      if en else
                      "Brickhaven'ın hikâyesinde dokuz bina var. Sırayla, her tuğlayı kendi elinle koyarak kurarsın; her biri bir "
                      "öncekinden daha büyük ya da daha yüksektir: Fırın yaklaşık 500, İtfaiye yaklaşık 1.400 tuğla tutar. İlk ikisi "
                      "ücretsiz; tek seferlik satın alma olan Tüm Kasaba diğer yedisini açar.")) + "\n"
    rows = ([("firin", "Bakery", "Martha the baker", "The first building and the tutorial: pink walls, a tiled roof and a chimney. You learn to read the blueprint, carry bricks and ride the lift. Free."),
             ("ahir", "Red Barn", "Farmer Joe", "Almost twice the bricks, with double doors and barn windows. When it is done the cows, chickens and hay bales come back. Free."),
             ("ev", "Flower Shop", "Daisy", "A two-tone shop with a fenced front garden, where Grandma Rose's roses used to come from."),
             ("kafe", "Seaside Café", "Lucy", "A mint-green shop floor, a glass conservatory and a terrace you pave yourself, stone by stone."),
             ("dondurmaci", "Ice Cream Parlor", "Mia", "A flat-roofed parlor in pink and mint with a giant cone on the roof and tables outside."),
             ("kitapci", "Bookshop", "Mr. Oliver", "Three floors, a corner tower and a covered porch. The first building where the lift really matters."),
             ("saat", "Clock Tower", "Arthur the clockmaker", "An eleven-meter tower on the town square with a clock face on all four sides and a pointed spire. When it is finished the clock shows the real time and the bell rings."),
             ("itfaiye", "Fire Station", "Sam and his crew", "The biggest build: two garage doors, a flat roof and a tall lookout tower, with the red truck waiting outside."),
             ("istasyon", "Train Station", "Henry the station master", "A long hall with a clock tower and a platform canopy. Finish it and the train calls at Brickhaven again.")] if en else
            [("firin", "Fırın", "Fırıncı Martha", "İlk bina ve öğretici: pembe duvarlar, kiremit çatı ve baca. Planı okumayı, tuğla taşımayı ve asansöre binmeyi burada öğrenirsin. Ücretsiz."),
             ("ahir", "Kırmızı Ahır", "Çiftçi Joe", "Neredeyse iki katı tuğla, çift kanatlı kapı ve ahır pencereleri. Bitince inekler, tavuklar ve saman balyaları geri gelir. Ücretsiz."),
             ("ev", "Çiçekçi", "Daisy", "Çitli ön bahçesi olan iki renkli bir dükkân; Büyükanne Rose'un gülleri hep buradan gelirdi."),
             ("kafe", "Sahil Kafesi", "Lucy", "Nane yeşili dükkân katı, cam kış bahçesi ve taş taş kendin döşediğin bir teras."),
             ("dondurmaci", "Dondurmacı", "Mia", "Pembe ve nane renkli, düz çatılı bir dükkân; çatıda dev bir külah, önünde masalar."),
             ("kitapci", "Kitapçı", "Bay Oliver", "Üç kat, köşe kulesi ve kapalı veranda. Asansörün gerçekten işe yaradığı ilk bina."),
             ("saat", "Saat Kulesi", "Saatçi Arthur", "Kasaba meydanında on bir metrelik bir kule: dört yüzünde saat kadranı, tepesinde sivri külah. Bitince saat gerçek zamanı gösterir, çan çalar."),
             ("itfaiye", "İtfaiye", "Sam ve ekibi", "En büyük yapı: iki garaj kapısı, düz çatı ve yüksek bir gözetleme kulesi; kırmızı araç kapıda bekler."),
             ("istasyon", "Tren İstasyonu", "İstasyon şefi Henry", "Saat kuleli, peron saçaklı uzun bir salon. Bitirince tren yeniden Brickhaven'a uğrar.")])
    for i, (b, name, owner, text) in enumerate(rows):
        body += f"  <h2>{i + 1}. {ESC(name)}</h2>\n"
        body += shot(b, f"{name} in Brickhaven" if en else f"Brickhaven'da {name}")
        body += f"  <p><strong>{ESC(owner)}.</strong> {ESC(text)}</p>\n"
    body += f"  <h2>{ESC('After the ninth building' if en else 'Dokuzuncu binadan sonra')}</h2>\n"
    body += paras(ESC("When the station is finished the whole town gathers on the square to celebrate. After that Brickhaven is yours "
                      "to walk around, decorate, and add to with buildings you design yourself at the Architect's Table."
                      if en else
                      "İstasyon bitince bütün kasaba kutlama için meydanda toplanır. Sonrasında Brickhaven senindir: gezersin, "
                      "süslersin ve Mimar Masası'nda kendi tasarladığın binaları eklersin.")) + "\n"
    body += rel("buildings")
    write(path, page("brickhaven", lang, path, alts("buildings"), title, desc, body, crumbs(title, path)))

    # Skill tree
    path, title, desc = g["skills"]
    body = f'  <h1>{ESC(title)}</h1>\n  <p class="intro">{ESC(desc)}</p>\n'
    body += paras(ESC("You earn skill points by laying bricks correctly and by finishing sections and buildings. Open Skills from "
                      "the top of the screen to spend them. The board has three columns, and you can reset it and spend the points again."
                      if en else
                      "Yetenek puanını tuğlaları doğru koyarak, bölümleri ve binaları bitirerek kazanırsın. Harcamak için ekranın "
                      "üstündeki Ustalık'ı aç. Panoda üç sütun var; istersen sıfırlayıp puanları yeniden dağıtabilirsin.")) + "\n"
    cols = ([("Carrying", [("Strong Arms", "Carry more bricks per trip: from 6 at the start up to 20 at the last level."),
                           ("Brick Magnet", "A button that pulls bricks of the kind you are looking at straight into your arms: 2 bricks at first, 11 at the last level, with a shorter wait each level. It opens after one level each of Strong Arms and Skilled Hands, so you can have it in the Bakery. In the free part it goes up to level III in the Bakery and VI after, and works in 10-minute windows of play (the first each day is free, more come from an optional video); the Whole Town removes both limits."),
                           ("Drop All", "Hold Drop to put your whole load down at once.")]),
             ("Laying", [("Skilled Hands", "Each brick goes into the wall faster."),
                         ("Nonstop Laying", "Hold the button and keep laying brick after brick."),
                         ("Long Arms", "Reach farther: place bricks up to 3 meters away instead of 2.1.")]),
             ("Moving", [("Sprint", "Walk faster between the pile and the wall."),
                         ("Lift", "The lift is free and always reaches the roof; this skill makes it rise and travel faster."),
                         ("High Jump", "Jump higher, up to almost a meter.")])] if en else
            [("Taşıma", [("Güçlü Kollar", "Bir seferde daha çok tuğla taşırsın: başta 6, son kademede 20."),
                         ("Tuğla Mıknatısı", "Baktığın türden tuğlaları doğrudan eline çeken bir düğme: başta 2, son kademede 11 tuğla; bekleme süresi her kademede kısalır. Birer kademe Güçlü Kollar ve Usta Eller'den sonra açılır, yani Fırın'da alınabilir. Ücretsiz kısımda Fırın'da III., sonra VI. kademeye kadar yükselir ve 10 dakikalık oyun süreleriyle çalışır (her gün ilki ücretsiz, fazlası isteğe bağlı videoyla); Tüm Kasaba iki sınırı da kaldırır."),
                         ("Toplu Bırak", "Bırak'ı basılı tutunca elindekilerin hepsini birden yere koyarsın.")]),
             ("Örme", [("Usta Eller", "Her tuğla duvara daha çabuk yerleşir."),
                       ("Kesintisiz Örme", "Düğmeyi basılı tut, tuğlaları art arda koy."),
                       ("Uzun Kollar", "Daha uzağa uzanırsın: tuğlayı 2,1 yerine 3 metreye kadar koyabilirsin.")]),
             ("Hareket", [("Koşma", "Yığınla duvar arasında daha hızlı yürürsün."),
                          ("Asansör", "Asansör ücretsizdir ve her zaman çatıya yetişir; bu beceri onu daha hızlı çıkarır ve yürütür."),
                          ("Yüksek Zıplama", "Daha yükseğe, neredeyse bir metreye kadar zıplarsın.")])])
    for h, items in cols:
        body += defs(h, items)
    body += steps("A good order" if en else "İyi bir sıra", (
        ["Strong Arms first. Every trip to the pile carries more, on every building.",
         "A few levels of Skilled Hands, so a full load goes into the wall quickly.",
         "The Brick Magnet as soon as it opens (one level each of Strong Arms and Skilled Hands). Searching the pile is the slowest part on a phone.",
         "Sprint and Lift once the buildings get tall, from the Bookshop on.",
         "Nonstop Laying, Long Arms, Drop All and High Jump are comforts: take them when points are left over."] if en else
        ["Önce Güçlü Kollar. Yığına her gidişte daha çok taşırsın, her binada işe yarar.",
         "Birkaç kademe Usta Eller; dolu bir yük duvara çabucak girer.",
         "Açılır açılmaz Tuğla Mıknatısı (birer kademe Güçlü Kollar ve Usta Eller yeter). Telefonda en yavaş iş yığında tuğla aramaktır.",
         "Binalar yükselince, Kitapçı'dan itibaren, Koşma ve Asansör.",
         "Kesintisiz Örme, Uzun Kollar, Toplu Bırak ve Yüksek Zıplama rahatlıktır: puan artınca al."]))
    body += paras(ESC("The story gives enough points for the whole board, so no choice is final." if en else
                      "Hikâye bütün panoya yetecek kadar puan verir; hiçbir seçim kalıcı değildir.")) + "\n"
    body += rel("skills")
    write(path, page("brickhaven", lang, path, alts("skills"), title, desc, body, crumbs(title, path)))

    # Architect's Table
    path, title, desc = g["design"]
    body = f'  <h1>{ESC(title)}</h1>\n  <p class="intro">{ESC(desc)}</p>\n'
    body += paras(ESC("Most house design games stop at the drawing. In Brickhaven the drawing is only the plan: once it is ready, the "
                      "bricks are delivered to your lot and you build the house yourself, row by row, like every other building in town."
                      if en else
                      "Ev tasarlama oyunlarının çoğu çizimde biter. Brickhaven'da çizim yalnızca plandır: hazır olunca tuğlalar arsana "
                      "gelir ve evi, kasabadaki diğer binalar gibi sıra sıra kendin kurarsın.")) + "\n"
    body += shot("kitapci", "The Bookshop, one of the story buildings in Brickhaven" if en else "Brickhaven'ın hikâye binalarından Kitapçı")
    body += steps("How to design a building" if en else "Bir bina nasıl tasarlanır", (
        ["Open the Architect's Table from the menu and start a new design, or pick one of the ready-made sketches.",
         "Body: choose the width and depth, one to three floors, and a pitched or a flat roof.",
         "Colors: walls, upper floor, corner stones, trim, roof, door and windows each get their own color.",
         "Facade: tap any spot on a wall to switch it between wall, window, wide window and door.",
         "Extras: add a side wing or a corner tower.",
         "Identity: make it a home, a shop, a café or a farm and write the name on its sign.",
         "Tap Build and choose one of your four lots."] if en else
        ["Menüden Mimar Masası'nı aç ve yeni bir tasarıma başla ya da hazır taslaklardan birini seç.",
         "Gövde: genişliği ve derinliği, bir ile üç arasında kat sayısını, beşik ya da düz çatıyı seç.",
         "Renkler: duvar, üst kat, köşe taşları, silme, çatı, kapı ve pencerelerin her birine ayrı renk ver.",
         "Cephe: duvarda bir yere dokunarak duvar, pencere, geniş pencere ve kapı arasında değiştir.",
         "Ekler: yan kanat ya da köşe kulesi ekle.",
         "Kimlik: ev, dükkân, kafe ya da çiftlik yap; tabelasına adını yaz.",
         "İnşa et'e dokun ve dört arsandan birini seç."]))
    body += defs("Good to know" if en else "Bilmekte fayda var", (
        [("You see it before you build it", "A 3D preview turns next to the controls and shows the brick count, so you know how long the build will take."),
         ("The theme decides who moves in", "A finished café gets tables and a barista, a farm gets hay, a cow and chickens, a home gets a bench and flowers."),
         ("Designing is free", "Anyone can draw and save designs. Building them on a lot is part of the Whole Town purchase."),
         ("Then decorate", "After a building is finished you can place benches, lamps, trees, flower beds and animals around it.")] if en else
        [("Kurmadan önce görürsün", "Ayarların yanında dönen 3B önizleme tuğla sayısını da gösterir; inşaatın ne kadar süreceğini bilirsin."),
         ("Tema, kimin taşınacağını belirler", "Biten kafeye masalar ve barista, çiftliğe saman, inek ve tavuklar, eve bank ve çiçekler gelir."),
         ("Tasarlamak ücretsiz", "Herkes tasarım çizip kaydedebilir. Arsaya kurmak Tüm Kasaba satın almasına dahildir."),
         ("Sonra süsle", "Bina bitince çevresine bank, fener, ağaç, çiçek tarhı ve hayvanlar koyabilirsin.")]))
    body += rel("design")
    write(path, page("brickhaven", lang, path, alts("design"), title, desc, body, crumbs(title, path)))


def build_brickhaven_guides():
    for lang in ("en", "tr"):
        g = BG[lang]
        other = BG["tr" if lang == "en" else "en"]
        alts = lambda key: {lang: g[key][0], ("tr" if lang == "en" else "en"): other[key][0]}
        rel = lambda skip: related(g["related"], [(g[k][1].split(":")[0], g[k][0]) for k in ("cozy", "tips", "buildings", "skills", "design") if k != skip])
        en = lang == "en"
        shot = lambda b, alt: f'  <img class="shot" src="/brickhaven/img/{lang}-{b}.jpg" alt="{ESC(alt)}" width="720" height="480" loading="lazy">\n'
        brickhaven_more(lang, g, alts, rel, shot)

        # Cozy offline building game
        path, title, desc = g["cozy"]
        body = f'  <h1>{ESC(title)}</h1>\n  <p class="intro">{ESC(desc)}</p>\n'
        body += shot("kafe", "The Seaside Café in Brickhaven" if en else "Brickhaven'da Sahil Kafesi")
        body += paras(ESC("A cozy game is one you can open after a long day without any pressure: nothing chases you, nothing runs out, and "
                          "every minute you play leaves something nice behind. Brickhaven is built around that idea."
                          if en else
                          "Rahat (cozy) oyun, uzun bir günün sonunda hiçbir baskı hissetmeden açabileceğin oyundur: seni kovalayan bir şey yoktur, "
                          "hiçbir şey tükenmez ve oynadığın her dakika geride güzel bir şey bırakır. Brickhaven bu fikir üzerine kuruldu.")) + "\n"
        body += defs("What you do in Brickhaven" if en else "Brickhaven'da ne yaparsın", (
            [("Build with your own hands", "Walk to the brick pile, find the right shape and color, carry it to the wall and lay it. Row by row, a bakery, a barn or a clock tower rises in front of you."),
             ("Bring the town back to life", "Grandma Rose left you a seaside town that has fallen to ruin. Each finished building brings its owner home, from Martha's bakery to the train station."),
             ("Design and decorate", "Draw your own house, café or shop at the Architect's Table, build it on your lot, then add benches, lamps, flower beds, trees, cats and chickens.")] if en else
            [("Kendi ellerinle inşa et", "Tuğla yığınına yürü, doğru şekli ve rengi bul, duvara taşı ve yerine koy. Sıra sıra bir fırın, bir ahır ya da bir saat kulesi gözünün önünde yükselir."),
             ("Kasabayı yeniden canlandır", "Büyükannen Rose sana yıkılıp gitmiş bir sahil kasabası bıraktı. Biten her bina sahibini eve getirir: Martha'nın fırınından tren istasyonuna kadar."),
             ("Tasarla ve süsle", "Mimar Masası'nda kendi evini, kafeni ya da dükkânını çiz, arsana kur; sonra bank, fener, çiçek tarhı, ağaç, kedi ve tavuk ekle.")]))
        body += steps("Why it stays calm" if en else "Neden sakin kalır", (
            ["Fully offline: play on a plane, on the train or anywhere without Wi-Fi.",
             "No timers, no energy bars, no lives: play five minutes or an hour, at your own pace.",
             "No subscription: the first two buildings are free, the rest of the town is one purchase that also removes the ads.",
             "Your town lives in your own iCloud, so it follows you from iPhone to iPad.",
             "A color-blind mode prints a symbol on every brick color."] if en else
            ["Tamamen internetsiz: uçakta, trende ya da Wi-Fi olmayan her yerde oyna.",
             "Zamanlayıcı, enerji çubuğu ya da can yok: beş dakika ya da bir saat, kendi hızında oyna.",
             "Abonelik yok: ilk iki bina ücretsiz, kasabanın geri kalanı reklamları da kaldıran tek bir satın alma.",
             "Kasaban kendi iCloud'unda durur; iPhone'dan iPad'e seninle gelir.",
             "Renk körü modu her tuğla rengine bir simge basar."]), ordered=False)
        body += paras(ESC("It suits all ages: there is no violence, no chat with strangers and nothing to buy by accident."
                          if en else "Her yaşa uygundur: şiddet yok, yabancılarla sohbet yok ve yanlışlıkla satın alınacak bir şey yok.")) + "\n"
        body += rel("cozy")
        write(path, page("brickhaven", lang, path, alts("cozy"), title, desc, body, [g["home"], (title, path)]))

        # Beginner's guide
        path, title, desc = g["tips"]
        body = f'  <h1>{ESC(title)}</h1>\n  <p class="intro">{ESC(desc)}</p>\n'
        tips = ([("Read the blueprint first", "Open the blueprint at the easel next to each building. It shows the finished building and how many bricks of each shape and color the next section needs."),
                 ("Pick shape and color together", "Two bricks can share a shape but not a color. If a brick doesn't match the plan, the game tells you before you lay it."),
                 ("Carry a full load", "Fill your arms before you walk to the wall. Every trip to the pile costs time; a full load saves many of them."),
                 ("Build section by section", "Each building is split into sections, like a wall or a roof. Finishing a section gives you skill points."),
                 ("Spend skill points on Strong Arms early", "Strong Arms lets you carry more bricks at once, up to twenty. It pays back on every single trip."),
                 ("Then get the Brick Magnet", "The magnet pulls matching bricks of the type you have selected straight to you. Searching the pile is the slowest part on a phone, and this skips it."),
                 ("Use the lift and jump for high rows", "Upper walls and roofs are reached with the lift; skills make it faster and let you jump higher."),
                 ("Make it yours", "Once the town is open, draw your own building at the Architect's Table and decorate the streets. There is no wrong answer.")] if en else
                [("Önce planı oku", "Her binanın yanındaki şövaledeki planı aç. Binanın bitmiş hâlini ve sıradaki bölüm için her şekil ve renkten kaç tuğla gerektiğini gösterir."),
                 ("Şekli ve rengi birlikte seç", "İki tuğlanın şekli aynı, rengi farklı olabilir. Tuğla plana uymuyorsa oyun koymadan önce söyler."),
                 ("Kucağını doldur", "Duvara yürümeden önce kucağını doldur. Yığına her gidiş zaman alır; dolu bir yük birçok gidişi kurtarır."),
                 ("Bölüm bölüm ilerle", "Her bina duvar, çatı gibi bölümlere ayrılır. Bir bölümü bitirmek yetenek puanı kazandırır."),
                 ("Puanları önce Güçlü Kollar'a ver", "Güçlü Kollar bir seferde daha çok, yirmiye kadar tuğla taşımanı sağlar. Her gidişte kendini geri öder."),
                 ("Sonra Tuğla Mıknatısı'nı al", "Mıknatıs seçtiğin türden eşleşen tuğlaları doğrudan sana çeker. Telefonda en yavaş iş yığında aramaktır; mıknatıs bunu atlar."),
                 ("Yüksek sıralar için asansör ve zıplama", "Üst duvarlara ve çatıya asansörle çıkılır; yetenekler asansörü hızlandırır ve daha yükseğe zıplatır."),
                 ("Kendine göre yap", "Kasaba açılınca Mimar Masası'nda kendi binanı çiz ve sokakları süsle. Yanlış cevap yok.")])
        for i, (h, p) in enumerate(tips):
            body += f"  <h2>{i + 1}. {ESC(h)}</h2>\n  <p>{ESC(p)}</p>\n"
            if i == 3:
                body += shot("firin", "The Bakery in Brickhaven" if en else "Brickhaven'da Fırın")
        body += paras(ESC("Stuck or found a bug? Write to hyapps@outlook.com; every message is read."
                          if en else "Takıldın ya da bir hata mı buldun? hyapps@outlook.com adresine yaz; her mesaj okunur.")) + "\n"
        body += rel("tips")
        write(path, page("brickhaven", lang, path, alts("tips"), title, desc, body, [g["home"], (title, path)]))


# ---------------------------------------------------------------- Glowfly: idle merge guides

GG = {
    "en": dict(
        home=("Glowfly", "/glowfly/"), related="More guides",
        idle=("/glowfly/relaxing-idle-merge-game/", "A Relaxing Idle Merge Game for iPhone That Plays While You're Away",
              "Looking for a calm idle game with no forced ads? In Glowfly, lights bounce through the dark, merge into brighter "
              "ones and reveal a hand-drawn night sky, even while the game is closed."),
        offline=("/glowfly/idle-games-offline-progress/", "How Offline Progress Works in Idle Games (and How to Get the Most From It)",
                 "Idle games keep earning while they're closed. Here is how offline progress is usually calculated, why it has a "
                 "time limit, and simple habits that make every return worth it, with Glowfly as the example."),
        tips=("/glowfly/beginners-guide/", "Glowfly Beginner's Guide: 10 Tips to Light Up More Nights",
              "Ten tips for new players: when to add lights and when to level them, how merging works, which boosts to use "
              "before bed and how to break the big rocks faster."),
    ),
    "tr": dict(
        home=("Glowfly", "/glowfly/tr/"), related="Diğer rehberler",
        idle=("/glowfly/tr/rahatlatici-idle-birlestirme-oyunu/", "Sen Yokken de Oynayan Rahatlatıcı Bir Idle Birleştirme Oyunu: iPhone",
              "Zorla reklam izletmeyen sakin bir idle oyun mu arıyorsun? Glowfly'da ışıklar karanlıkta seker, birleşip daha "
              "parlak olur ve oyun kapalıyken bile elle çizilmiş bir gece gökyüzünü ortaya çıkarır."),
        offline=("/glowfly/tr/idle-oyunlarda-kapaliyken-ilerleme/", "Idle Oyunlarda Kapalıyken İlerleme Nasıl Çalışır (ve En İyi Nasıl Kullanılır)",
                 "Idle oyunlar kapalıyken de kazanmaya devam eder. Kapalıyken ilerlemenin genelde nasıl hesaplandığını, neden bir "
                 "süre sınırı olduğunu ve her dönüşü değerli kılan basit alışkanlıkları Glowfly örneğiyle anlatıyoruz."),
        tips=("/glowfly/tr/baslangic-rehberi/", "Glowfly Başlangıç Rehberi: Daha Çok Gece Aydınlatmak İçin 10 İpucu",
              "Yeni oyuncular için on ipucu: ne zaman ışık ekleyip ne zaman seviye yükseltmeli, birleştirme nasıl işler, "
              "yatmadan önce hangi takviyeler kullanılır ve büyük kayalar nasıl daha hızlı kırılır."),
    ),
}


def build_glowfly_guides():
    for lang in ("en", "tr"):
        g = GG[lang]
        other = GG["tr" if lang == "en" else "en"]
        alts = lambda key: {lang: g[key][0], ("tr" if lang == "en" else "en"): other[key][0]}
        rel = lambda skip: related(g["related"], [(g[k][1].split(":")[0], g[k][0]) for k in ("idle", "tips", "offline") if k != skip])
        en = lang == "en"
        shot = lambda n, alt: f'  <img class="shot" src="/glowfly/img/ch{n}.jpg" alt="{ESC(alt)}" width="600" height="900" loading="lazy">\n'

        # Relaxing idle merge game
        path, title, desc = g["idle"]
        body = f'  <h1>{ESC(title)}</h1>\n  <p class="intro">{ESC(desc)}</p>\n'
        body += paras(ESC("An idle game is one that keeps making progress on its own: you make a few good choices, and the game does the "
                          "rest, even while your phone is in your pocket. A merge game adds one simple rule: combine identical things "
                          "into one better thing. Glowfly puts both ideas under a quiet night sky."
                          if en else
                          "Idle oyun, kendi kendine ilerlemeye devam eden oyundur: birkaç iyi seçim yaparsın, gerisini oyun yapar; telefon "
                          "cebindeyken bile. Birleştirme oyunu buna basit bir kural ekler: aynı şeyleri birleştirip daha iyi tek bir şey "
                          "yap. Glowfly bu iki fikri sakin bir gece gökyüzünün altında buluşturur.")) + "\n"
        body += shot(1, "Forest Night, the first chapter of Glowfly" if en else "Glowfly'ın ilk bölümü Orman Gecesi")
        body += defs("How Glowfly plays" if en else "Glowfly nasıl oynanır", (
            [("Lights that bounce", "Each light flies in a straight line, bounces off the walls and breaks the glass and rock it hits. Every broken piece reveals a little more of the night landscape underneath."),
             ("Ten become one", "Collect ten lights of the same kind and merge them into one brighter, stronger light. There are twelve kinds of light, from a soft spark to the brightest star."),
             ("A night at a time", "When every wall is broken, the whole landscape lights up and the next night begins. Every ten nights a fallen star is found and a postcard joins your story."),
             ("A story, then a journey without end", "Ten story chapters, from a forest cabin to a lighthouse, a desert, a sleeping town, the deep sea, the planets and the Milky Way. Night 1,000 completes the sky; twenty more chapters follow, from cherry gardens to floating islands, and the nights never run out. From night 100, star dust lets you start over and come back faster.")] if en else
            [("Seken ışıklar", "Her ışık düz bir çizgide uçar, duvarlardan seker ve çarptığı camı ve kayayı kırar. Kırılan her parça alttaki gece manzarasından biraz daha gösterir."),
             ("On ışık, bir ışık", "Aynı türden on ışık topla ve onları daha parlak, daha güçlü tek bir ışıkta birleştir. Yumuşak bir kıvılcımdan en parlak yıldıza kadar on iki ayrı ışık var."),
             ("Gece gece", "Bütün duvarlar kırılınca manzaranın tamamı aydınlanır ve sıradaki gece başlar. Her on gecede düşmüş bir yıldız bulunur ve hikâyene bir kartpostal eklenir."),
             ("Bir hikâye, sonra bitmeyen bir yolculuk", "Ormandaki bir kulübeden deniz fenerine, çöle, uyuyan bir kasabaya, derin denize, gezegenlere ve Samanyolu'na on hikâye bölümü. 1.000. gece gökyüzünü tamamlar; ardından kiraz bahçelerinden uçan adalara yirmi bölüm daha gelir ve geceler hiç bitmez. 100. geceden sonra yıldız tozuyla baştan başlayıp daha hızlı dönebilirsin.")]))
        body += steps("Why it stays relaxing" if en else "Neden rahatlatıcı kalır", (
            ["It plays while you're away: your lights keep working for hours after you close the game, and you come back to nights already cleared.",
             "No ad ever plays on its own. Some rewards can be earned by choosing to watch a short video, and that's all.",
             "No timers chasing you, no energy bars and no lives. Open it for a minute or an hour.",
             "Soft lo-fi music and gentle glass sounds, with options for fewer effects and no flashing.",
             "Your progress is backed up in your own iCloud and follows you to a new iPhone or iPad."] if en else
            ["Sen yokken de oynar: oyunu kapattıktan sonra ışıkların saatlerce çalışır, döndüğünde geceler çoktan aydınlanmış olur.",
             "Hiçbir reklam kendiliğinden oynamaz. Bazı ödüller kısa bir video izlemeyi seçerek kazanılır, o kadar.",
             "Seni kovalayan zamanlayıcı, enerji çubuğu ya da can yok. Bir dakika ya da bir saat aç.",
             "Yumuşak lo-fi müzik ve hafif cam sesleri; daha az efekt ve yanıp sönmesiz arayüz seçenekleri.",
             "İlerlemen kendi iCloud'unda yedeklenir, yeni iPhone ya da iPad'ine seninle gelir."]), ordered=False)
        body += shot(5, "The Lighthouse chapter in Glowfly" if en else "Glowfly'da Deniz Feneri bölümü")
        body += defs("Who it is for" if en else "Kimler için", (
            [("Players who like to check in", "If you enjoy opening a game for a few minutes, collecting what built up and making one or two choices, Glowfly is made for that rhythm."),
             ("Players who like to watch", "Hold the speed button and watch a wall of glass shatter under dozens of lights, or tap the rocks yourself. It is satisfying without asking for skill."),
             ("Anyone who wants a calm screen", "Dark, quiet colors, a slow story and no pressure: it is a pleasant thing to leave running.")] if en else
            [("Arada bir uğramayı sevenler", "Bir oyunu birkaç dakikalığına açıp biriken kazancı toplamayı ve bir iki seçim yapmayı seviyorsan Glowfly tam bu ritim için yapıldı."),
             ("İzlemeyi sevenler", "Hızlandır düğmesine basılı tut ve onlarca ışığın altında bir cam duvarın parçalanışını izle ya da kayalara kendin dokun. Beceri istemeden tatmin edici."),
             ("Sakin bir ekran isteyen herkes", "Koyu, sessiz renkler, yavaş akan bir hikâye ve baskı yok: açık bırakmak bile hoş.")]))
        if GLOWFLY_STORE:
            free = ("Glowfly is free to play from the first night to the last. Glowfly Plus, an optional subscription, makes the "
                    "lights work longer while you're away and gives ad-free rewards; there is also a one-time ad-free option."
                    if en else
                    "Glowfly ilk geceden son geceye kadar ücretsiz oynanır. İsteğe bağlı abonelik Glowfly Plus, sen yokken "
                    "ışıkların daha uzun çalışmasını ve ödülleri reklamsız almanı sağlar; tek seferlik bir reklamsız seçenek de var.")
        else:
            free = ("Glowfly is free to play from the first night to the last, with no ads and no in-app purchases." if en else
                    "Glowfly ilk geceden son geceye kadar ücretsiz oynanır; reklam ve uygulama içi satın alma yoktur.")
        body += paras(ESC(free)) + "\n"
        body += rel("idle")
        faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in (
                [("Is Glowfly an idle game?", "Yes. Glowfly is an idle merge game: your lights keep breaking walls and earning light for hours after you close it."),
                 ("Does Glowfly force you to watch ads?", "No. Ads only play when you choose to watch one for a reward, and Glowfly Plus or the ad-free option gives those rewards without ads." if GLOWFLY_STORE else "No. Glowfly has no ads."),
                 ("Is Glowfly free?", "Yes, it is free to play. Glowfly Plus, an ad-free option and gem packs are optional in-app purchases." if GLOWFLY_STORE else "Yes, it is free to play, with no in-app purchases.")] if en else
                [("Glowfly bir idle oyun mu?", "Evet. Glowfly bir idle birleştirme oyunudur: oyunu kapattıktan sonra ışıkların saatlerce duvar kırmaya ve ışıltı kazanmaya devam eder."),
                 ("Glowfly zorla reklam izletiyor mu?", "Hayır. Reklam yalnız bir ödül için izlemeyi seçtiğinde oynar; Glowfly Plus ya da reklamsız seçenek bu ödülleri reklamsız verir." if GLOWFLY_STORE else "Hayır. Glowfly'da reklam yok."),
                 ("Glowfly ücretsiz mi?", "Evet, ücretsiz oynanır. Glowfly Plus, reklamsız seçenek ve elmas paketleri isteğe bağlı uygulama içi satın almalardır." if GLOWFLY_STORE else "Evet, ücretsiz oynanır; uygulama içi satın alma yoktur.")])]}
        write(path, page("glowfly", lang, path, alts("idle"), title, desc, body, [g["home"], (title, path)], schema=faq))


        # Offline progress explainer
        path, title, desc = g["offline"]
        body = f'  <h1>{ESC(title)}</h1>\n  <p class="intro">{ESC(desc)}</p>\n'
        body += defs("How it is usually calculated" if en else "Genelde nasıl hesaplanır", (
            [("Measured, not guessed", "While you play, the game measures how much damage or income you make per second. When you come back, it multiplies that rate by the time you were away. Glowfly measures your lights' real damage per second while the game is open."),
             ("Usually at a reduced rate", "Most idle games pay offline time at a share of the live rate, so playing actively still matters. In Glowfly, walls keep breaking at a share of your measured power and nights are cleared one by one."),
             ("Capped in time", "Offline progress stops after a few hours. The cap keeps the game fair and gives a reason to check in: in Glowfly the lights work for 4 hours after you leave, longer with Deep Sleep" + (" or Glowfly Plus" if GLOWFLY_STORE else "") + "."),
             ("Shown when you return", "A welcome-back screen sums up what happened: how long you were away, how many nights were cleared and what you earned, with the postcards you found on the way.")] if en else
            [("Tahmin değil, ölçüm", "Sen oynarken oyun saniyede ne kadar hasar ya da gelir ürettiğini ölçer. Döndüğünde bu hızı uzak kaldığın süreyle çarpar. Glowfly, oyun açıkken ışıklarının gerçek saniyelik hasarını ölçer."),
             ("Genelde düşük oranla", "Çoğu idle oyun kapalı süreyi canlı hızın bir payıyla öder; böylece aktif oynamak yine önemlidir. Glowfly'da duvarlar ölçülen gücünün bir payıyla kırılmaya devam eder, geceler tek tek aydınlanır."),
             ("Süre sınırlı", "Kapalıyken ilerleme birkaç saat sonra durur. Sınır oyunu adil tutar ve uğramak için bir sebep verir: Glowfly'da ışıklar ayrıldıktan sonra 4 saat çalışır; Derin uyku" + (" ya da Glowfly Plus" if GLOWFLY_STORE else "") + " ile daha uzun."),
             ("Döndüğünde gösterilir", "Tekrar hoş geldin ekranı olanları özetler: ne kadar uzak kaldığın, kaç gecenin aydınlandığı, ne kazandığın ve yolda bulunan kartpostallar.")]))
        body += shot(7, "The Sleeping Town chapter in Glowfly" if en else "Glowfly'da Uyuyan Kasaba bölümü")
        body += steps("Habits that make every return worth it" if en else "Her dönüşü değerli kılan alışkanlıklar", (
            ["Spend before you leave: upgrades bought now work for the whole time you're away.",
             "Start a boost that lasts through your break, like Deep Sleep before bed.",
             "Come back about when the cap runs out; after that, nothing more is earned.",
             "Collect first when you return, then merge and level up with what you earned.",
             "Don't worry about missing a day: an idle game is meant to wait for you."] if en else
            ["Ayrılmadan önce harca: şimdi aldığın güçlendirmeler uzak kaldığın sürenin tamamında çalışır.",
             "Arana yetecek bir takviye başlat; örneğin yatmadan önce Derin uyku.",
             "Sınır dolmaya yakın dön; sonrasında artık bir şey kazanılmaz.",
             "Döndüğünde önce topla, sonra kazancınla birleştir ve seviye yükselt.",
             "Bir gün kaçırmayı dert etme: idle oyun seni beklemek için yapılmıştır."]), ordered=False)
        body += paras(ESC("Good offline progress is generous but honest: it never asks you to set alarms, and it never punishes you for living your life."
                          if en else "İyi bir kapalıyken ilerleme cömert ama dürüsttür: sana alarm kurdurmaz ve hayatını yaşadığın için seni cezalandırmaz.")) + "\n"
        body += rel("offline")
        faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in (
                [("Do idle games keep progressing when closed?", "Most do. They measure your rate while you play and pay out the time you were away, usually at a reduced rate and up to a time limit."),
                 ("How long does Glowfly keep playing while closed?", "4 hours after you leave, longer with the Deep Sleep boost" + (" or Glowfly Plus" if GLOWFLY_STORE else "") + ".")] if en else
                [("Idle oyunlar kapalıyken ilerler mi?", "Çoğu ilerler. Oynarken hızını ölçer ve uzak kaldığın süreyi genelde düşük bir oranla ve bir süre sınırına kadar öder."),
                 ("Glowfly kapalıyken ne kadar oynar?", "Ayrıldıktan sonra 4 saat; Derin uyku takviyesi" + (" ya da Glowfly Plus" if GLOWFLY_STORE else "") + " ile daha uzun.")])]}
        write(path, page("glowfly", lang, path, alts("offline"), title, desc, body, [g["home"], (title, path)], schema=faq))
        # Beginner's guide
        path, title, desc = g["tips"]
        body = f'  <h1>{ESC(title)}</h1>\n  <p class="intro">{ESC(desc)}</p>\n'
        tips = ([("Collect often", "Light you earn waits on the Collect button at the top. Nothing is lost, but light you haven't collected can't be spent, so collect before you shop."),
                 ("Add lights to the lowest card", "The + is always on your lowest light. Once three kinds of light are open, each press adds five at once."),
                 ("Merge at ten", "When a card shows 10/10, merge: ten lights become one of the next kind, which is far stronger. Three kinds of light are in play at a time."),
                 ("Level up, too", "The ▲ button raises a light's level and every copy of it gets stronger. When adding lights gets expensive, levels are often the better deal."),
                 ("Pick skills at levels 5, 10, 20, 30 and 45", "Each light has five skill slots, and each pick offers three skills: more power, more light earned, splash hits, golden hits, a tailwind after every break and more. A glowing slot is waiting for you to choose."),
                 ("Nothing is wasted", "When a fourth kind of light opens, the lowest one fades away, but a quarter of its levels passes on to the light above it."),
                 ("Tap and hold", "Tap a wall to hit it yourself, or hold the speed button to make everything faster. Glass breaks in one hit; big rocks take many."),
                 ("Start over for star dust", "From night 100 you can start over for star dust. Dust is never spent: every bit makes your lights faster for good, and milestones unlock lasting rewards like auto merge. Start over when progress feels slow."),
                 ("Before bed, Deep Sleep", "The lights keep working for 4 hours after you leave. Deep Sleep adds more, so start it before a long break."),
                 ("Open boxes and daily gifts", "Star Boxes drop now and then and at every chapter end; the game shows exactly what each can contain. Claim the daily gift every day for boosts and gems.")] if en else
                [("Sık sık topla", "Kazandığın ışıltı üstteki Topla düğmesinde bekler. Hiçbir şey kaybolmaz ama toplanmamış ışıltı harcanamaz; alışverişten önce topla."),
                 ("Işığı en alttaki karta ekle", "+ her zaman en alttaki ışığındadır. Üç ışık açıldıktan sonra her basış beş ışığı birden ekler."),
                 ("10'da birleştir", "Bir kart 10/10 olunca birleştir: on ışık, çok daha güçlü bir sonraki ışık olur. Aynı anda üç ışık oyundadır."),
                 ("Seviye de yükselt", "▲ düğmesi ışığın seviyesini yükseltir, o ışığın bütün kopyaları güçlenir. Işık eklemek pahalılaşınca seviye çoğu zaman daha kârlıdır."),
                 ("5, 10, 20, 30 ve 45. seviyede beceri seç", "Her ışığın beş beceri yuvası var ve her seçimde üç beceri sunulur: daha çok güç, daha çok ışıltı, sıçrayan vuruş, altın vuruş, her kırılıştan sonra rüzgâr payı ve dahası. Parlayan yuva seçim bekliyor."),
                 ("Hiçbir şey boşa gitmez", "Dördüncü ışık açılınca en alttaki ışık solar, ama seviyelerinin dörtte biri bir üstteki ışığa geçer."),
                 ("Dokun ve basılı tut", "Bir duvara dokunarak kendin vur ya da her şeyi hızlandırmak için Hızlandır'a basılı tut. Cam tek vuruşta kırılır, iri kayalar çok vuruş ister."),
                 ("Yıldız tozu için baştan başla", "100. geceden sonra yıldız tozu için baştan başlayabilirsin. Toz harcanmaz: her parçası ışıklarını kalıcı olarak hızlandırır, eşikler oto birleştirme gibi kalıcı ödüller açar. İlerleme yavaşladığında baştan başla."),
                 ("Yatmadan önce Derin uyku", "Ayrıldıktan sonra ışıklar 4 saat çalışır. Derin uyku bu süreyi uzatır; uzun bir aradan önce başlat."),
                 ("Kutuları ve günlük hediyeyi aç", "Yıldız kutuları ara sıra ve her bölüm sonunda düşer; oyun her birinden neler çıkabileceğini açıkça gösterir. Takviye ve elmas için günlük hediyeyi her gün al.")])
        for i, (h, p) in enumerate(tips):
            body += f"  <h2>{i + 1}. {ESC(h)}</h2>\n  <p>{ESC(p)}</p>\n"
            if i == 4:
                body += shot(8, "The Deep Sea chapter in Glowfly" if en else "Glowfly'da Derin Deniz bölümü")
        body += paras(ESC("Stuck or found a bug? Write to hyapps@outlook.com; every message is read."
                          if en else "Takıldın ya da bir hata mı buldun? hyapps@outlook.com adresine yaz; her mesaj okunur.")) + "\n"
        body += rel("tips")
        write(path, page("glowfly", lang, path, alts("tips"), title, desc, body, [g["home"], (title, path)]))


# ---------------------------------------------------------------- Besmele: verses, hadiths and duas from the app

def load_kind(file, kind):
    with open(os.path.join(HIKMET, file)) as f:
        return [s for day in json.load(f) for s in day["sozler"] if s["kategori"] == kind]


COLLECTIONS = {
    "dua": {"tr": ("/besmele/kisa-dualar/", "Kısa Dualar: Arapçası ve Türkçe Anlamıyla 99 Dua",
                   "Kur'an'dan ve sünnetten 99 kısa dua: Arapça yazılışı, Türkçe anlamı ve kaynağıyla. Ezberlemesi kolay, günlük okunabilecek dualar.",
                   "Aşağıda Arapça yazılışı, Türkçe anlamı ve kaynağıyla 99 kısa dua bulacaksın. Hepsi Besmele uygulamasında her gün bir tane olmak üzere gösterilen dualardır."),
            "en": ("/besmele/en/short-duas/", "99 Short Duas in Arabic with English Meaning",
                   "99 short duas (supplications) from the Qur'an and the Sunnah, each with its Arabic text, English meaning and source. Easy to memorize and read every day.",
                   "Below are 99 short duas, each with its Arabic text, English meaning and source. They are the duas the Bismillah app shows one day at a time.")},
    "hadis": {"tr": ("/besmele/kisa-hadisler/", "Kısa Hadisler: Anlamı ve Kaynağıyla 99 Hadis-i Şerif",
                     "Anlamı ve kaynağıyla 99 kısa hadis-i şerif: güzel ahlak, niyet, merhamet, sabır ve iyilik üzerine; ezberlemesi ve paylaşması kolay.",
                     "Aşağıda Türkçe anlamı ve kaynağıyla 99 kısa hadis bulacaksın; bir kısmının Arapça metni de var. Hepsi Besmele uygulamasında her gün bir tane olmak üzere gösterilen hadislerdir."),
              "en": ("/besmele/en/short-hadiths/", "99 Short Hadiths with English Meaning and Source",
                     "99 short hadiths with their English meaning and source, on good character, intention, mercy, patience and kindness. Easy to memorize and share.",
                     "Below are 99 short hadiths with their English meaning and source; some include the Arabic text. They are the hadiths the Bismillah app shows one day at a time.")},
    "ayet": {"tr": ("/besmele/kisa-ayetler/", "Kısa Ayetler: Arapçası ve Mealiyle 99 Kur'an Ayeti",
                    "Arapça yazılışı, Türkçe meali ve sûre adıyla 99 kısa Kur'an ayeti: sabır, şükür, umut ve huzur veren ayetler.",
                    "Aşağıda Arapça yazılışı, Türkçe meali ve sûresiyle 99 kısa ayet bulacaksın. Hepsi Besmele uygulamasında her gün bir tane olmak üzere gösterilen ayetlerdir."),
             "en": ("/besmele/en/short-quran-verses/", "99 Short Qur'an Verses in Arabic with English Meaning",
                    "99 short verses of the Qur'an with their Arabic text, English meaning and surah reference: verses on patience, gratitude, hope and peace of heart.",
                    "Below are 99 short verses with their Arabic text, English meaning and surah reference. They are the verses the Bismillah app shows one day at a time.")},
}
COLLECTION_SHORT = {"dua": {"tr": "Kısa dualar", "en": "Short duas"}, "hadis": {"tr": "Kısa hadisler", "en": "Short hadiths"},
                    "ayet": {"tr": "Kısa ayetler", "en": "Short Qur'an verses"}}


def build_besmele_collections():
    files = {"tr": "icerik.json", "en": "icerik_en.json"}
    for kind, langs in COLLECTIONS.items():
        for lang in ("tr", "en"):
            path, title, desc, intro = langs[lang]
            other = "en" if lang == "tr" else "tr"
            items = load_kind(files[lang], kind)
            assert len(items) == 99
            rows = ""
            for s in items:
                ar = f'<p class="ar" lang="ar">{ESC(s["arapca"])}</p>' if s.get("arapca") else ""
                text = ESC(s["metin"]).replace("\n", "<br>")
                rows += f'<li>{ar}<p class="t">{text}</p><p class="src">{ESC(s.get("kaynak", ""))}</p></li>'
            body = (f'  <h1>{ESC(title)}</h1>\n  <p class="intro">{ESC(intro)}</p>\n  <ol class="quotes">{rows}</ol>\n'
                    f'  <p class="note">{ESC(T_ESMA[lang]["note"])}</p>\n')
            links = [(COLLECTION_SHORT[k][lang], COLLECTIONS[k][lang][0]) for k in COLLECTIONS if k != kind]
            links.append((T_ESMA[lang]["hub_title"], NAME_BASE[lang]))
            body += related(T_ESMA[lang]["related"], links)
            crumbs = [(T_ESMA[lang]["crumbs_home"], APPS["besmele"]["home"][lang]), (title, path)]
            write(path, page("besmele", lang, path, {lang: path, other: langs[other][0]}, title, desc, body, crumbs))


# ---------------------------------------------------------------- Birbdoku: logic puzzles like sudoku

BIRB_LIKE = {
    "en": ("/birbdoku/games-like-sudoku/", "Games Like Sudoku: Queens and 5 Other Logic Puzzles Worth Trying",
           "Finished your sudoku? Six logic puzzles with the same pure-deduction feel: Queens, nonograms, kakuro, killer sudoku, futoshiki and tents, with the rules of each."),
    "tr": ("/birbdoku/tr/sudoku-benzeri-oyunlar/", "Sudoku Benzeri Oyunlar: Queens ve Denemeye Değer 5 Mantık Bulmacası",
           "Sudoku'yu bitirdin mi? Aynı saf mantık tadını veren altı bulmaca: Queens, nonogram, kakuro, killer sudoku, futoshiki ve çadırlar; her birinin kurallarıyla."),
}


def build_birbdoku_like():
    for lang in ("en", "tr"):
        en = lang == "en"
        g = BDG[lang]
        path, title, desc = BIRB_LIKE[lang]
        other = BIRB_LIKE["tr" if en else "en"][0]
        body = f'  <h1>{ESC(title)}</h1>\n  <p class="intro">{ESC(desc)}</p>\n'
        body += paras(ESC("What makes sudoku satisfying is not the numbers. It is that every puzzle has exactly one solution and you can "
                          "reach it by reasoning alone, never by guessing. These six puzzles share that quality." if en else
                          "Sudoku'yu keyifli yapan sayılar değildir. Her bulmacanın tek bir çözümü olması ve o çözüme tahminle değil, "
                          "yalnızca akıl yürüterek ulaşılmasıdır. Bu altı bulmaca da aynı özelliği taşır.")) + "\n"
        items = ([("1. Queens", "The board is split into colored regions. Place one piece (a crown, a queen or, in Birbdoku, a bird) in every row, every column and every region, and no two may touch, not even diagonally. There are no numbers at all, so a board reads at a glance, and a small one takes a minute or two. It is the same family as Star Battle."),
                  ("2. Nonogram", "Numbers beside each row and above each column give the lengths of the filled blocks in that line, in order. Fill the right cells and a small picture appears."),
                  ("3. Kakuro", "A crossword made of sums. Each run of white cells must add up to the clue next to it, using the digits 1 to 9 without repeating a digit inside a run."),
                  ("4. Killer sudoku", "Ordinary sudoku rules, but instead of given digits the grid is divided into cages. The digits in a cage add up to its small number, and a digit cannot repeat inside a cage."),
                  ("5. Futoshiki", "Fill the grid so every row and column holds each number once, like a small sudoku without boxes, while obeying the greater-than and less-than signs between cells."),
                  ("6. Tents", "Every tree on the grid needs one tent in a cell next to it. Tents may not touch each other, not even diagonally, and the numbers at the edges say how many tents each row and column holds.")] if en else
                 [("1. Queens", "Tahta renkli bölgelere ayrılmıştır. Her satıra, her sütuna ve her bölgeye bir parça (taç, vezir ya da Birbdoku'da kuş) koyarsın; ikisi çaprazdan bile birbirine değemez. Hiç sayı yoktur, tahta bir bakışta okunur; küçük bir tahta bir iki dakika sürer. Star Battle ile aynı ailedendir."),
                  ("2. Nonogram", "Her satırın yanındaki ve her sütunun üstündeki sayılar, o çizgideki dolu blokların uzunluklarını sırasıyla verir. Doğru kareleri doldurunca küçük bir resim ortaya çıkar."),
                  ("3. Kakuro", "Toplamlardan oluşan bir çapraz bulmaca. Her beyaz kare dizisi, yanındaki ipucu sayısını vermelidir; 1'den 9'a rakamlar kullanılır ve bir dizide aynı rakam tekrarlanmaz."),
                  ("4. Killer sudoku", "Kurallar bildiğin sudoku, ama verilmiş rakamlar yerine ızgara kafeslere bölünmüştür. Bir kafesteki rakamların toplamı köşedeki küçük sayıyı verir ve kafes içinde rakam tekrarlanmaz."),
                  ("5. Futoshiki", "Her satır ve sütunda her sayı bir kez bulunacak şekilde ızgarayı doldurursun (kutusuz küçük bir sudoku gibi); kareler arasındaki büyüktür ve küçüktür işaretlerine de uyarsın."),
                  ("6. Çadırlar (Tents)", "Izgaradaki her ağacın yanındaki bir kareye bir çadır gerekir. Çadırlar birbirine çaprazdan bile dokunamaz; kenardaki sayılar her satır ve sütunda kaç çadır olduğunu söyler.")])
        for h, p in items:
            body += f"  <h2>{ESC(h)}</h2>\n  <p>{ESC(p)}</p>\n"
        body += f"  <h2>{ESC('Where to start' if en else 'Nereden başlamalı')}</h2>\n"
        body += paras(ESC("If you want something quicker than sudoku, start with Queens: the rules fit in one sentence and the first boards "
                          "are solved in a minute. Birbdoku has a new Queens puzzle every day with two cockatiels, a level path from 4×4 to 10×10, "
                          "and when you are stuck its hints explain the reasoning instead of just showing the answer." if en else
                          "Sudoku'dan daha kısa süren bir şey istiyorsan Queens ile başla: kuralları tek cümleye sığar, ilk tahtalar bir dakikada "
                          "çözülür. Birbdoku'da iki sultan papağanıyla her gün yeni bir Queens bulmacası ve 4×4'ten 10×10'a bir seviye yolu var; "
                          "takıldığında ipuçları yalnızca cevabı göstermez, mantığını anlatır.")) + "\n"
        body += related(g["related"], [(g[k][1].split(":")[0], g[k][0]) for k in ("rules", "strategy", "alt")])
        write(path, page("birbdoku", lang, path, {lang: path, ("tr" if en else "en"): other}, title, desc, body, [g["home"], (title, path)]))


# ---------------------------------------------------------------- Comparison and how-to guides (2026-11-20)
# Pages written for the questions people ask search engines and AI assistants ("best cozy building games for iPhone",
# "games like Wordle", "how to play Shikaku"). Lists name other games honestly and only with well-known facts; our app is
# one entry, described the same way. Each topic: app, img (optional), and per language path/title/desc/intro/sections/faq.
# sections: (heading, [paragraphs]) or (heading, {"list": [...]}) ; items: names for the ItemList schema of a list page.

EXTRA = [
    dict(app="brickhaven", key="best", img="kitapci", langs={
        "en": dict(path="/brickhaven/best-cozy-building-games-iphone/",
                   title="Best Cozy Building Games for iPhone and iPad (No Timers, Little Stress)",
                   desc="Five relaxing building games for iPhone and iPad compared: what you build, how you play, whether it works offline and how you pay.",
                   intro=["A cozy building game lets you make something beautiful without a clock or an enemy pushing you. These five are all "
                          "on the App Store and all calm, but they feel very different: some are toys with no goals, some are puzzles, one "
                          "lets you lay every brick by hand."],
                   items=["Brickhaven", "Townscaper", "Islanders: Mobile", "Pocket City 2", "Minecraft"],
                   sections=[
                       ("1. Brickhaven: build every brick yourself", [
                           "A first-person building game: walk to the brick pile, pick the right shape and color, carry it to the wall and "
                           "lay it. Nine story buildings bring a seaside town back to life, then you design your own houses and decorate the streets.",
                           "Offline, no timers. The first two buildings are free; the rest of the town is one purchase. Best if you "
                           "want the slow, hands-on feeling of building something brick by brick."]),
                       ("2. Townscaper: a toy town with no goals", [
                           "Tap the water to place colorful blocks and the game turns them into houses, arches, stairs and gardens. There is "
                           "no score and nothing to finish. A paid app; best for five minutes of pure, quiet making."]),
                       ("3. Islanders: Mobile: a minimalist puzzle city", [
                           "Place buildings on small islands to earn points from what stands nearby. Short runs, gentle music, a little "
                           "strategy. A paid app; best if you like a light puzzle with your building."]),
                       ("4. Pocket City 2: a classic city builder", [
                           "Zone roads, homes and shops, manage money and watch a 3D city grow. More systems than the others, still no "
                           "pressure. A paid app; best if you miss classic city builders."]),
                       ("5. Minecraft: build anything, block by block", [
                           "Creative mode gives you unlimited blocks to build anything you imagine; survival adds monsters at night. A paid "
                           "app; best for open-ended building and playing with friends."]),
                       ("How to choose", {"list": [
                           "Want to lay bricks by hand and follow a story: Brickhaven.",
                           "Want no goals at all, just making: Townscaper.",
                           "Want a short puzzle every time: Islanders.",
                           "Want roads, budgets and a big city: Pocket City 2.",
                           "Want total freedom and friends: Minecraft (creative mode)."]}),
                   ],
                   faq=[("Which cozy building games work offline on iPhone?",
                         "Brickhaven plays fully offline. Townscaper, Islanders: Mobile and Pocket City 2 are single-player games that also play without a connection; Minecraft needs one only for online play."),
                        ("Is there a building game with no timers?",
                         "Yes. Brickhaven has no energy bars and no timers, and its one purchase removes the ads of the free part; Townscaper, Islanders: Mobile and Pocket City 2 are paid apps without forced ads.")]),
        "tr": dict(path="/brickhaven/tr/en-iyi-rahat-insa-oyunlari/",
                   title="iPhone ve iPad İçin En İyi Rahat İnşa Oyunları (Zamanlayıcısız, Stressiz)",
                   desc="iPhone ve iPad'de beş sakin inşa oyunu karşılaştırması: ne inşa ediyorsun, nasıl oynanıyor, internetsiz çalışıyor mu, nasıl ödeniyor.",
                   intro=["Rahat bir inşa oyunu, seni kovalayan bir saat ya da düşman olmadan güzel bir şey yapmanı sağlar. Bu beşi de "
                          "App Store'da ve hepsi sakin, ama birbirinden çok farklı: kimi amaçsız bir oyuncak, kimi bulmaca, biri her "
                          "tuğlayı kendi elinle koymanı istiyor."],
                   items=["Brickhaven", "Townscaper", "Islanders: Mobile", "Pocket City 2", "Minecraft"],
                   sections=[
                       ("1. Brickhaven: her tuğlayı kendin koy", [
                           "Birinci şahıs bir inşa oyunu: tuğla yığınına yürü, doğru şekli ve rengi seç, duvara taşı ve yerine koy. "
                           "Dokuz hikâye binası bir sahil kasabasını yeniden canlandırır; sonra kendi evlerini tasarlar, sokakları süslersin.",
                           "İnternetsiz, zamanlayıcısız. İlk iki bina ücretsiz; kasabanın geri kalanı tek bir satın alma. "
                           "Bir şeyi tuğla tuğla, yavaşça ve elle inşa etme hissini istiyorsan en uygunu."]),
                       ("2. Townscaper: amaçsız bir oyuncak kasaba", [
                           "Suya dokunarak renkli bloklar koyarsın, oyun bunları evlere, kemerlere, merdivenlere ve bahçelere çevirir. "
                           "Puan yok, bitirilecek bir şey yok. Ücretli; beş dakikalık sessiz bir yaratma için ideal."]),
                       ("3. Islanders: Mobile: sade bir bulmaca şehri", [
                           "Küçük adalara binalar koyup çevresindekilere göre puan kazanırsın. Kısa turlar, yumuşak müzik, biraz strateji. "
                           "Ücretli; inşaya hafif bir bulmaca eklensin istiyorsan iyi."]),
                       ("4. Pocket City 2: klasik şehir kurma", [
                           "Yol, konut ve dükkân alanları belirler, bütçeyi yönetir, 3B bir şehrin büyümesini izlersin. Diğerlerinden "
                           "daha çok sistem var ama baskı yok. Ücretli; klasik şehir kurma oyunlarını özleyenlere."]),
                       ("5. Minecraft: blok blok her şeyi inşa et", [
                           "Yaratıcı modda sınırsız blokla aklına geleni kurarsın; hayatta kalma modu geceleri canavar ekler. Ücretli; "
                           "sınırsız serbest inşa ve arkadaşlarla oynamak için."]),
                       ("Hangisini seçmeli?", {"list": [
                           "Tuğlaları elle koyup bir hikâye izlemek istiyorsan: Brickhaven.",
                           "Hiç amaç olmasın, sadece yapayım diyorsan: Townscaper.",
                           "Her seferinde kısa bir bulmaca istiyorsan: Islanders.",
                           "Yollar, bütçe ve büyük bir şehir istiyorsan: Pocket City 2.",
                           "Tam özgürlük ve arkadaşlar istiyorsan: Minecraft (yaratıcı mod)."]}),
                   ],
                   faq=[("iPhone'da hangi rahat inşa oyunları internetsiz çalışır?",
                         "Brickhaven tamamen internetsiz oynanır. Townscaper, Islanders: Mobile ve Pocket City 2 de tek kişilik oyunlardır ve bağlantısız oynanır; Minecraft yalnız çevrimiçi oyun için internet ister."),
                        ("Zamanlayıcısız bir inşa oyunu var mı?",
                         "Evet. Brickhaven'da enerji çubuğu ya da zamanlayıcı yok, tek satın alma ücretsiz kısmın reklamlarını da kaldırır; Townscaper, Islanders: Mobile ve Pocket City 2 de zorla reklam göstermeyen ücretli oyunlar.")]),
    }),
    dict(app="brickhaven", key="bricklaying", img="saat", langs={
        "en": dict(path="/brickhaven/brick-laying-simulator/",
                   title="A Brick-Laying Simulator for iPhone: How Building Works in Brickhaven",
                   desc="Want to build walls brick by brick on your phone? How Brickhaven's bricklaying works: shapes and colors, blueprints, sections, mortar, the lift and skills.",
                   intro=["Most building games place whole walls or rooms with one tap. Brickhaven goes the other way: every wall is made of "
                          "real bricks, and you lay each one yourself. It is the closest thing to a bricklaying simulator on iPhone and iPad, "
                          "but calm, with no timer and no way to fail."],
                   sections=[
                       ("Find the right brick", [
                           "Bricks come in shapes (1×1, 2×1, long blocks, roof tiles, window frames, doors) and colors. The building's "
                           "blueprint says which ones each section needs. Shapes must match; a wrong color can be laid but glows red until "
                           "you take it back, so mistakes are always fixable."]),
                       ("Carry, then lay", [
                           "You carry a stack of bricks in your arms, six at first and up to twenty with skills. Walk to the wall, aim at "
                           "the outlined spot and tap Place. A thin bed of mortar appears under every finished row."]),
                       ("Wall by wall, row by row", [
                           "Buildings are split into sections: base course, each wall's lower and upper band, corner stones, windows, "
                           "gables and roof. You may build them in any order; a brick only needs the bricks under it. Finished sections "
                           "glow gold and give skill points."]),
                       ("Up to the roof", [
                           "A scissor lift carries you along the wall to the high rows; you can even walk on the roof frame to lay the "
                           "ridge. Tall buildings, like the clock tower at about 11 m, take the lift all the way up."]),
                       ("Tools that grow with you", {"list": [
                           "Strong Arms: carry more bricks per trip.",
                           "Skilled Hands: lay each brick faster.",
                           "Brick Magnet: pull matching bricks straight to your arms.",
                           "Continuous Building: hold the button to lay brick after brick."]}),
                       ("How big are the buildings?", [
                           "The first, the Bakery, has about 520 bricks; later ones like the fire station and the train station have "
                           "around 1,400. When the last brick goes in, the camera pulls back and replays the whole building rising."]),
                   ],
                   faq=[("Is there a realistic bricklaying game on iPhone?",
                         "Brickhaven is a first-person building game where every wall is made of individual bricks you carry and lay by hand, with blueprints, mortar rows and a scissor lift for high walls."),
                        ("Can I make mistakes?",
                         "Yes, and fix them: a brick of the wrong color can be laid, turns red, and comes back with one tap. A section only completes when every brick matches the plan.")]),
        "tr": dict(path="/brickhaven/tr/tugla-orme-oyunu/",
                   title="iPhone'da Tuğla Örme Oyunu: Brickhaven'da İnşa Nasıl İşler",
                   desc="Telefonda duvarı tuğla tuğla örmek ister misin? Brickhaven'da tuğla örme nasıl işler: şekil ve renk, plan, bölümler, harç, asansör ve beceriler.",
                   intro=["İnşa oyunlarının çoğu tek dokunuşla koca bir duvar ya da oda koyar. Brickhaven tersini yapar: her duvar gerçek "
                          "tuğlalardan oluşur ve her birini sen koyarsın. iPhone ve iPad'deki en gerçekçi tuğla örme oyunu bu, ama sakin: "
                          "zamanlayıcı yok, kaybetmek yok."],
                   sections=[
                       ("Doğru tuğlayı bul", [
                           "Tuğlaların şekli (1×1, 2×1, uzun blok, çatı plakası, pencere çerçevesi, kapı) ve rengi var. Binanın planı her "
                           "bölümün hangilerini istediğini gösterir. Şekil uymalı; yanlış renk konabilir ama sen geri alana dek kırmızı yanar, "
                           "yani her hata düzeltilebilir."]),
                       ("Taşı, sonra koy", [
                           "Tuğlaları kucağında yığın hâlinde taşırsın: başta altı, becerilerle yirmiye kadar. Duvara yürü, kesik çizgili "
                           "yere nişan al ve Koy'a bas. Biten her sıranın altında ince bir harç yatağı belirir."]),
                       ("Duvar duvar, sıra sıra", [
                           "Binalar bölümlere ayrılır: taban sırası, her duvarın alt ve üst bandı, köşe taşları, pencereler, üçgen duvarlar "
                           "ve çatı. İstediğin sırayla örebilirsin; bir tuğla yalnız altındakileri ister. Biten bölüm altın gibi parlar "
                           "ve yetenek puanı verir."]),
                       ("Çatıya kadar", [
                           "Makaslı asansör seni duvar boyunca yüksek sıralara taşır; çatı iskeletinde yürüyüp mahyayı bile örebilirsin. "
                           "Yaklaşık 11 m'lik saat kulesi gibi yüksek binalarda asansör en tepeye çıkar."]),
                       ("Seninle büyüyen aletler", {"list": [
                           "Güçlü Kollar: her seferde daha çok tuğla taşı.",
                           "Usta Eller: her tuğlayı daha hızlı koy.",
                           "Tuğla Mıknatısı: eşleşen tuğlaları doğrudan kucağına çek.",
                           "Kesintisiz Örme: düğmeyi basılı tut, tuğlalar art arda girsin."]}),
                       ("Binalar ne kadar büyük?", [
                           "İlk bina Fırın yaklaşık 520 tuğla; İtfaiye ve Tren İstasyonu gibi sonrakiler 1.400 civarında. Son tuğla girince "
                           "kamera geri çekilir ve binanın yükselişini baştan oynatır."]),
                   ],
                   faq=[("iPhone'da gerçekçi bir tuğla örme oyunu var mı?",
                         "Brickhaven, her duvarın tek tek taşıyıp elle koyduğun tuğlalardan oluştuğu birinci şahıs bir inşa oyunu: plan, harç sıraları ve yüksek duvarlar için makaslı asansör var."),
                        ("Hata yapabilir miyim?",
                         "Evet, ve düzeltebilirsin: yanlış renkte tuğla konabilir, kırmızı yanar ve tek dokunuşla geri gelir. Bölüm ancak her tuğla plana uyunca tamamlanır.")]),
    }),
    dict(app="glowfly", key="brickbreaker", img="ch3", langs={
        "en": dict(path="/glowfly/idle-brick-breaker/",
                   title="Idle Brick Breaker Games: How They Work and a Calm One to Try on iPhone",
                   desc="What an idle brick breaker is, why it is so relaxing, how upgrades and merging work, and how Glowfly turns the genre into a quiet night-sky story.",
                   intro=["An idle brick breaker mixes two old ideas: the bouncing ball that breaks bricks, from arcade classics, and the "
                          "idle game that keeps playing on its own. You do not aim or catch anything. You decide which balls to buy and "
                          "upgrade, and watch them clear the board. The browser game Idle Breakout made the genre popular."],
                   sections=[
                       ("How a round works", {"list": [
                           "Balls bounce around the board by themselves and chip away at blocks.",
                           "Every broken block pays out; the money buys more balls or makes them stronger.",
                           "Clear the board and the next, tougher one appears.",
                           "Tapping helps a little; patience helps more."]}),
                       ("Why it relaxes people", [
                           "There is nothing to miss and nothing to lose. The screen is always moving, numbers always go up, and you "
                           "can look away at any time. Many people keep one open next to work or before sleep."]),
                       ("What Glowfly changes", [
                           "In Glowfly the balls are fireflies of light and the blocks are glass, rock and hard stone over a hand-drawn "
                           "night landscape. Ten identical lights merge into one brighter light, twelve kinds in all. Every ten nights "
                           "a postcard joins the story: 30 chapters, and the nights never end.",
                           "Lights keep working for hours after you close the game, ads play only when you choose one for a reward, "
                           "and the music is soft lo-fi."]),
                       ("Tips for any idle brick breaker", {"list": [
                           "Spread money between new balls and upgrades; one strong ball rarely beats several.",
                           "Strong single-target balls for hard blocks, splash or fast balls for crowds of weak ones.",
                           "Start a boost before you step away, not after you return.",
                           "When progress slows, merge or prestige rather than grind."]}),
                   ],
                   faq=[("Is there an idle brick breaker without forced ads?",
                         "Glowfly plays ads only when you choose to watch one for a reward; none ever plays on its own. Glowfly Plus or the ad-free option removes even those."),
                        ("Does an idle brick breaker keep playing when closed?",
                         "Glowfly does: your lights keep breaking walls for 4 hours after you leave, longer with Deep Sleep or Glowfly Plus.")]),
        "tr": dict(path="/glowfly/tr/idle-tugla-kirma-oyunu/",
                   title="Idle Tuğla Kırma Oyunları: Nasıl Çalışır, iPhone'da Sakin Bir Örnek",
                   desc="Idle tuğla kırma oyunu nedir, neden bu kadar rahatlatır, yükseltme ve birleştirme nasıl işler; Glowfly türü nasıl sessiz bir gece hikâyesine çevirir.",
                   intro=["Idle tuğla kırma oyunu iki eski fikri birleştirir: atari klasiklerindeki tuğla kıran seken top ve kendi kendine "
                          "oynayan idle oyun. Nişan almaz, bir şey yakalamazsın. Hangi topları alıp yükselteceğine karar verir, tahtayı "
                          "temizlemelerini izlersin. Türü tarayıcı oyunu Idle Breakout popüler yaptı."],
                   sections=[
                       ("Bir tur nasıl işler", {"list": [
                           "Toplar tahtada kendi kendine seker ve blokları aşındırır.",
                           "Kırılan her blok para verir; parayla yeni top alır ya da topları güçlendirirsin.",
                           "Tahta temizlenince daha zor olanı gelir.",
                           "Dokunmak biraz yardım eder; sabır daha çok."]}),
                       ("Neden rahatlatır", [
                           "Kaçıracak ya da kaybedecek bir şey yok. Ekran hep hareketli, sayılar hep artıyor ve istediğin an başka yere "
                           "bakabilirsin. Birçok kişi işin yanında ya da yatmadan önce bir tane açık tutar."]),
                       ("Glowfly neyi değiştiriyor", [
                           "Glowfly'da toplar ışık böcekleri, bloklar ise elle çizilmiş bir gece manzarasının üstündeki cam, kaya ve sert "
                           "taştır. On aynı ışık birleşip daha parlak bir ışık olur; toplam on iki tür. Her on gecede bir Lumi düşen bir "
                           "yıldız bulur ve hikâyeye bir kartpostal eklenir: 30 bölüm ve bitmeyen geceler.",
                           "Oyunu kapattıktan sonra ışıklar saatlerce çalışmaya devam eder, reklam yalnız ödül için sen seçersen oynar, "
                           "müzik yumuşak lo-fi."]),
                       ("Her idle tuğla kırma oyunu için ipuçları", {"list": [
                           "Parayı yeni toplarla yükseltmeler arasında böl; tek güçlü top çoğu zaman birkaç topu geçemez.",
                           "Sert bloklara tek hedefe güçlü toplar, kalabalık zayıf bloklara hızlı ya da sıçratan toplar.",
                           "Takviyeyi uzaklaşmadan önce başlat, döndükten sonra değil.",
                           "İlerleme yavaşlayınca uğraşmak yerine birleştir ya da baştan başla (prestij)."]}),
                   ],
                   faq=[("Zorla reklam göstermeyen bir idle tuğla kırma oyunu var mı?",
                         "Glowfly reklamı yalnız ödül için sen izlemeyi seçersen oynatır; hiçbiri kendiliğinden çıkmaz. Glowfly Plus ya da reklamsız seçenek bunları da kaldırır."),
                        ("Idle tuğla kırma oyunu kapalıyken de oynar mı?",
                         "Glowfly oynar: ışıkların sen ayrıldıktan sonra 4 saat duvar kırmaya devam eder; Derin Uyku ya da Glowfly Plus ile daha uzun.")]),
    }),
    dict(app="glowfly", key="noads", img="ch7", langs={
        "en": dict(path="/glowfly/idle-games-without-forced-ads/",
                   title="Idle Games Without Forced Ads: What to Look For on iPhone",
                   desc="How to tell an idle game that respects you from one built around ads: rewarded vs forced ads, offline earnings, purchases and timers, with examples.",
                   intro=["Idle games are meant to be relaxing, yet many interrupt you every few minutes with a full-screen video. The good "
                          "news: you can usually tell before you install which kind you are getting. Here is what to check."],
                   items=["Glowfly", "Cookie Clicker", "Egg, Inc.", "Melvor Idle"],
                   sections=[
                       ("Rewarded ads vs forced ads", [
                           "A rewarded ad plays only when you tap a button to get something, such as a boost. A forced ad (interstitial) "
                           "appears on its own between screens. The App Store page and reviews usually make it clear which one a game uses; "
                           "words like \"optional ads\" or \"ads only for rewards\" are a good sign."]),
                       ("Five things to check", {"list": [
                           "Do ads ever play without you asking?",
                           "Is there a one-time way to remove ads, not only a subscription?",
                           "Does it keep earning while closed, and for how long?",
                           "Are box or chest odds shown before you open one?",
                           "Can you progress at a normal pace without paying?"]}),
                       ("A few idle games people like", [
                           "Cookie Clicker, the classic that started the genre, now on iPhone. Egg, Inc., a farm idle game known for "
                           "optional video rewards. Melvor Idle, a deep idle RPG for people who like long-term goals. And Glowfly, below."]),
                       ("How Glowfly handles it", [
                           "Glowfly never plays an ad on its own. A few rewards, like a boost, can be earned by watching a short video if "
                           "you want to; Glowfly Plus or the ad-free option gives those rewards without the video. Lights keep breaking "
                           "walls for 4 hours after you leave, and Star Box odds are listed before you open one."]),
                   ],
                   faq=[("Which idle games have no forced ads?",
                         "Look for games where ads appear only behind a reward button. Glowfly is one: no ad ever plays on its own, and Plus or the ad-free option removes even the optional ones."),
                        ("Is a rewarded ad better than a forced ad?",
                         "Yes for most players: you choose when it plays and what you get for it, and you can ignore it completely.")]),
        "tr": dict(path="/glowfly/tr/zorla-reklamsiz-idle-oyunlar/",
                   title="Zorla Reklam Göstermeyen Idle Oyunlar: iPhone'da Nelere Bakmalı",
                   desc="Sana saygı duyan bir idle oyunu reklam üzerine kurulu olandan nasıl ayırırsın: ödüllü ve zorunlu reklam, kapalıyken kazanç, satın almalar, örnekler.",
                   intro=["Idle oyunların amacı rahatlatmak, ama çoğu birkaç dakikada bir tam ekran videoyla araya girer. İyi haber: "
                          "hangisini indirdiğini genelde kurmadan anlayabilirsin. Nelere bakacağın aşağıda."],
                   items=["Glowfly", "Cookie Clicker", "Egg, Inc.", "Melvor Idle"],
                   sections=[
                       ("Ödüllü reklam ve zorunlu reklam", [
                           "Ödüllü reklam yalnız bir şey (ör. takviye) almak için düğmeye basınca oynar. Zorunlu reklam (geçiş reklamı) "
                           "ekranlar arasında kendiliğinden çıkar. Hangisinin kullanıldığı genelde App Store sayfasından ve yorumlardan "
                           "anlaşılır; \"isteğe bağlı reklam\" ya da \"reklam yalnız ödül için\" iyi bir işarettir."]),
                       ("Bakılacak beş şey", {"list": [
                           "Reklam hiç sen istemeden oynuyor mu?",
                           "Reklamı yalnız abonelikle değil, tek seferlik bir satın almayla kaldırmak mümkün mü?",
                           "Kapalıyken kazanmaya devam ediyor mu, ne kadar süre?",
                           "Kutu ya da sandık olasılıkları açmadan önce gösteriliyor mu?",
                           "Para ödemeden normal hızda ilerlenebiliyor mu?"]}),
                       ("Sevilen birkaç idle oyun", [
                           "Türü başlatan klasik Cookie Clicker artık iPhone'da. Egg, Inc. isteğe bağlı video ödülleriyle bilinen bir çiftlik "
                           "idle oyunu. Melvor Idle uzun vadeli hedef sevenler için derin bir idle RPG. Bir de aşağıdaki Glowfly."]),
                       ("Glowfly bunu nasıl yapıyor", [
                           "Glowfly hiçbir zaman kendiliğinden reklam oynatmaz. Takviye gibi birkaç ödül istersen kısa bir video izleyerek "
                           "kazanılır; Glowfly Plus ya da reklamsız seçenek bu ödülleri videosuz verir. Ayrıldıktan sonra ışıklar 4 saat "
                           "duvar kırmaya devam eder, Yıldız Kutusu olasılıkları açmadan önce listelenir."]),
                   ],
                   faq=[("Hangi idle oyunlarda zorla reklam yok?",
                         "Reklamın yalnız bir ödül düğmesinin arkasında çıktığı oyunlara bak. Glowfly bunlardan biri: hiçbir reklam kendiliğinden oynamaz; Plus ya da reklamsız seçenek isteğe bağlı olanları da kaldırır."),
                        ("Ödüllü reklam zorunlu reklamdan daha mı iyi?",
                         "Çoğu oyuncu için evet: ne zaman oynayacağını ve karşılığında ne alacağını sen seçersin, tamamen görmezden de gelebilirsin.")]),
    }),
    dict(app="besmele", key="choose", img=None, langs={
        "en": dict(path="/besmele/en/choosing-a-prayer-times-app/",
                   title="Choosing a Prayer Times App: 7 Things to Check",
                   desc="What makes a prayer times app trustworthy: calculation method, Asr setting, notifications, privacy, ads, Qibla and offline use. A practical checklist.",
                   intro=["Prayer times apps can disagree by several minutes, and some are full of ads or ask for more data than they need. "
                          "These seven points help you pick one you can rely on every day."],
                   sections=[
                       ("1. The calculation method", [
                           "Fajr and Isha depend on the sun's angle below the horizon, and organizations use different angles (Muslim "
                           "World League, ISNA, Umm al-Qura, Egyptian, Diyanet and others). A good app chooses a sensible method for your "
                           "country and lets you change it to match your mosque."]),
                       ("2. The Asr setting", [
                           "Asr starts when a shadow reaches its object's length (the majority view) or twice its length (Hanafi). Check "
                           "that the app lets you pick."]),
                       ("3. Notifications that arrive", [
                           "Look for adhan or reminder notifications that work even if you don't open the app every day, and an easy way "
                           "to turn each prayer on or off."]),
                       ("4. Privacy", [
                           "Times only need your approximate location. Prefer apps that calculate on your phone and don't send your "
                           "location or build a profile of you."]),
                       ("5. Ads", [
                           "A prayer app is opened at quiet moments. Full-screen ads before the Qur'an or at adhan time are a reason to look elsewhere."]),
                       ("6. A Qibla compass you can calibrate", [
                           "Phone compasses drift near metal and magnetic cases. A good app explains how to calibrate (a figure-8 movement)."]),
                       ("7. Works offline", [
                           "Travel and weak signal happen. Times calculated on the device keep working without a connection."]),
                       ("How Bismillah does it", [
                           "Bismillah calculates prayer times on your phone; the method and the Asr setting are chosen automatically for "
                           "your location and can be changed in Settings. Notifications are prepared for the next 7 days each time you open "
                           "it. It has the Qur'an with audio, a Qibla compass, a missed prayer tracker and a dhikr counter, and it is free and ad-free."]),
                   ],
                   faq=[("Why do prayer time apps show different times?",
                         "Mostly because of the calculation method (the sun angle for Fajr and Isha) and the Asr setting. Choose the same method your mosque uses."),
                        ("Is there a prayer times app without ads?",
                         "Bismillah (Besmele) is free and ad-free, and calculates prayer times on your phone.")]),
        "tr": dict(path="/besmele/namaz-vakti-uygulamasi-secerken/",
                   title="Namaz Vakti Uygulaması Seçerken Dikkat Edilecek 7 Şey",
                   desc="Güvenilir bir namaz vakti uygulamasını ne belirler: hesaplama yöntemi, ikindi ayarı, bildirimler, gizlilik, reklam, kıble ve internetsiz kullanım.",
                   intro=["Namaz vakti uygulamaları birkaç dakika farklı gösterebilir; bazıları reklamla dolu ya da gereğinden fazla veri "
                          "ister. Bu yedi madde her gün güvenebileceğin bir uygulama seçmene yardım eder."],
                   sections=[
                       ("1. Hesaplama yöntemi", [
                           "İmsak ve yatsı, güneşin ufkun altındaki açısına bağlıdır ve kurumlar farklı açılar kullanır (Diyanet, Müslüman "
                           "Dünya Birliği, ISNA, Ümmü'l-Kurâ, Mısır ve diğerleri). İyi bir uygulama ülkene uygun yöntemi seçer ve "
                           "camindeki takvime uydurmak için değiştirmene izin verir."]),
                       ("2. İkindi ayarı", [
                           "İkindi, gölgenin cismin boyuna (çoğunluk görüşü) ya da iki katına (Hanefi) ulaşmasıyla başlar. Uygulamanın "
                           "seçmene izin verdiğine bak."]),
                       ("3. Gerçekten gelen bildirimler", [
                           "Uygulamayı her gün açmasan da çalışan ezan ya da hatırlatma bildirimleri ve her vakti ayrı açıp kapatmanın "
                           "kolay bir yolu olmalı."]),
                       ("4. Gizlilik", [
                           "Vakitler için yalnız yaklaşık konum yeter. Hesabı telefonda yapan, konumunu göndermeyen ve hakkında profil "
                           "çıkarmayan uygulamaları tercih et."]),
                       ("5. Reklam", [
                           "Namaz uygulaması sakin anlarda açılır. Kur'an'dan önce ya da ezan vaktinde tam ekran reklam başka uygulamaya "
                           "bakmak için yeterli sebep."]),
                       ("6. Kalibre edilebilen kıble pusulası", [
                           "Telefon pusulası metal ve mıknatıslı kılıfların yanında şaşar. İyi bir uygulama nasıl kalibre edileceğini (8 "
                           "çizme hareketi) anlatır."]),
                       ("7. İnternetsiz çalışma", [
                           "Yolculuk ve zayıf sinyal olur. Cihazda hesaplanan vakitler bağlantı olmadan da çalışır."]),
                       ("Besmele bunu nasıl yapıyor", [
                           "Besmele namaz vakitlerini telefonunda hesaplar; yöntem ve ikindi hesabı konumuna göre otomatik seçilir, "
                           "Ayarlar'dan değiştirilebilir. Bildirimler uygulamayı her açtığında önümüzdeki 7 gün için hazırlanır. Sesli "
                           "Kur'an, kıble pusulası, kaza namazı takibi ve zikirmatik var; ücretsiz ve reklamsız."]),
                   ],
                   faq=[("Namaz vakti uygulamaları neden farklı saat gösterir?",
                         "Çoğunlukla hesaplama yöntemi (imsak ve yatsı için güneş açısı) ve ikindi ayarı yüzünden. Caminin kullandığı yöntemi seç."),
                        ("Reklamsız bir namaz vakti uygulaması var mı?",
                         "Besmele ücretsiz ve reklamsız; namaz vakitlerini telefonunda hesaplar.")]),
    }),
]


# "X alternative" pages AI assistants can recommend us from (2026-11-21).
ALT = [
    dict(app="brickhaven", key="bbb", img="firin", langs={
        "en": dict(path="/brickhaven/brick-by-brick-alternative-iphone/",
                   title="Looking for Brick by Brick on iPhone? A Cozy Brick-Building Game for Mobile",
                   desc="Brick by Brick: Tidy Up the Small Town is a PC game. If you want the same carry-and-lay brick building on iPhone or iPad, Brickhaven plays offline, solo and at your own pace.",
                   intro=["Brick by Brick: Tidy Up the Small Town is a co-op building game on PC (Steam): find the right bricks in big piles, "
                          "carry them and build a small town together. If you want that feeling on your phone, Brickhaven is built "
                          "around the same simple loop, made for touch screens and short sessions."],
                   sections=[
                       ("What feels the same", {"list": [
                           "Every building is made of individual bricks you pick from a pile by shape and color, carry and lay by hand.",
                           "Blueprints show what each wall, window and roof section needs; finished sections reward skill points.",
                           "A skill tree makes you carry more, lay faster and pull bricks with a magnet.",
                           "A lift takes you up to the high rows and the roof.",
                           "Finished buildings get decorated and the town comes back to life."]}),
                       ("What is different", {"list": [
                           "Brickhaven is single-player and plays fully offline, on iPhone and iPad.",
                           "A story: Grandma Rose's seaside town, nine buildings, each bringing its owner home.",
                           "Buildings are sized for a phone: about 520 to 1,400 bricks.",
                           "Design your own houses at the Architect's Table and decorate the streets.",
                           "No timers; the first two buildings are free, the rest of the town is one purchase."]}),
                   ],
                   faq=[("Is Brick by Brick on iPhone?",
                         "Brick by Brick: Tidy Up the Small Town is made for PC. On iPhone and iPad, Brickhaven offers the same kind of first-person brick-by-brick building, offline and single-player."),
                        ("Is there a game where you build houses brick by brick on mobile?",
                         "Yes. In Brickhaven you carry every brick to the wall and lay it yourself, from the base course to the roof ridge.")]),
        "tr": dict(path="/brickhaven/tr/brick-by-brick-iphone-alternatifi/",
                   title="Brick by Brick'i iPhone'da mı Arıyorsun? Mobil İçin Rahat Bir Tuğla İnşa Oyunu",
                   desc="Brick by Brick: Tidy Up the Small Town bir PC oyunu. Aynı taşı-koy tuğla inşasını iPhone ya da iPad'de istiyorsan Brickhaven internetsiz, tek kişilik ve kendi hızında oynanır.",
                   intro=["Brick by Brick: Tidy Up the Small Town, PC'de (Steam) birlikte oynanan bir inşa oyunu: büyük yığınlarda doğru "
                          "tuğlaları bul, taşı ve birlikte küçük bir kasaba kur. Bu hissi telefonunda istiyorsan Brickhaven aynı basit "
                          "döngü üzerine, dokunmatik ekran ve kısa oturumlar için yapıldı."],
                   sections=[
                       ("Aynı olanlar", {"list": [
                           "Her bina, yığından şekline ve rengine göre seçip taşıdığın ve elle koyduğun tek tek tuğlalardan oluşur.",
                           "Plan her duvar, pencere ve çatı bölümünün neye ihtiyacı olduğunu gösterir; biten bölümler yetenek puanı verir.",
                           "Ustalık ağacı daha çok taşımanı, daha hızlı koymanı ve mıknatısla tuğla çekmeni sağlar.",
                           "Asansör seni yüksek sıralara ve çatıya çıkarır.",
                           "Biten binalar süslenir, kasaba yeniden canlanır."]}),
                       ("Farklı olanlar", {"list": [
                           "Brickhaven tek kişilik, tamamen internetsiz; iPhone ve iPad'de.",
                           "Bir hikâye: Büyükanne Rose'un sahil kasabası, dokuz bina, her biri sahibini eve getirir.",
                           "Binalar telefona göre: yaklaşık 520 ile 1.400 tuğla.",
                           "Mimar Masası'nda kendi evlerini tasarla, sokakları süsle.",
                           "Zamanlayıcı yok; ilk iki bina ücretsiz, kasabanın geri kalanı tek bir satın alma."]}),
                   ],
                   faq=[("Brick by Brick iPhone'da var mı?",
                         "Brick by Brick: Tidy Up the Small Town PC için yapıldı. iPhone ve iPad'de Brickhaven aynı türden birinci şahıs, tuğla tuğla inşayı internetsiz ve tek kişilik sunar."),
                        ("Telefonda evleri tuğla tuğla inşa ettiğin bir oyun var mı?",
                         "Evet. Brickhaven'da her tuğlayı duvara sen taşır ve koyarsın; taban sırasından çatı sırtına kadar.")]),
    }),
    dict(app="brickhaven", key="townscaper", img="kafe", langs={
        "en": dict(path="/brickhaven/townscaper-alternative/",
                   title="Townscaper Alternative: A Cozy Town Builder With a Story (iPhone and iPad)",
                   desc="Love building pretty seaside towns in Townscaper but want goals and a story? Brickhaven lets you rebuild a seaside town brick by brick, then design and decorate your own streets.",
                   intro=["Townscaper is a beautiful toy: tap and a little seaside town grows by itself. Some players love that it has "
                          "no goals; others finish an afternoon wishing there was something to work toward. Brickhaven is for the second group."],
                   sections=[
                       ("Townscaper and Brickhaven side by side", {"list": [
                           "Townscaper: tap to place blocks, the game shapes them into houses; no goals, no story.",
                           "Brickhaven: walk your seaside town in first person and lay every brick yourself.",
                           "Brickhaven has nine story buildings, each with an owner who comes home when it is finished.",
                           "After the story, design your own houses at the Architect's Table and decorate the streets freely.",
                           "Both are calm, with no timers; Brickhaven is offline and the first two buildings are free."]}),
                       ("Who will like Brickhaven", [
                           "If the slow, hands-on part is what you enjoy, carrying bricks, watching a wall rise row by row, seeing the "
                           "whole building replayed at the end, Brickhaven gives you hours of it with a gentle goal always in front of you."]),
                   ],
                   faq=[("Is there a game like Townscaper with goals?",
                         "Brickhaven is a cozy seaside town builder with a story and goals: rebuild nine buildings brick by brick, then design and decorate your own."),
                        ("Does Brickhaven need the internet?",
                         "No, it plays fully offline on iPhone and iPad.")]),
        "tr": dict(path="/brickhaven/tr/townscaper-alternatifi/",
                   title="Townscaper Alternatifi: Hikâyesi Olan Rahat Bir Kasaba Kurma Oyunu (iPhone ve iPad)",
                   desc="Townscaper'da güzel sahil kasabaları kurmayı seviyor ama hedef ve hikâye mi istiyorsun? Brickhaven'da bir sahil kasabasını tuğla tuğla yeniden kurar, sonra kendi sokaklarını tasarlayıp süslersin.",
                   intro=["Townscaper güzel bir oyuncak: dokunursun, küçük bir sahil kasabası kendiliğinden büyür. Bazı oyuncular hiç "
                          "amacı olmamasını sever; bazıları da bir öğleden sonranın sonunda uğraşacak bir hedef ister. Brickhaven ikinciler için."],
                   sections=[
                       ("Townscaper ve Brickhaven yan yana", {"list": [
                           "Townscaper: dokunarak blok koyarsın, oyun onları evlere çevirir; amaç yok, hikâye yok.",
                           "Brickhaven: sahil kasabanda birinci şahıs gezer, her tuğlayı kendin koyarsın.",
                           "Brickhaven'da dokuz hikâye binası var; her biri bitince sahibi eve döner.",
                           "Hikâyeden sonra Mimar Masası'nda kendi evlerini tasarlar, sokakları serbestçe süslersin.",
                           "İkisi de sakin, zamanlayıcısız; Brickhaven internetsiz ve ilk iki bina ücretsiz."]}),
                       ("Brickhaven kimlere uygun", [
                           "Sevdiğin şey yavaş, elle yapılan kısımsa (tuğla taşımak, duvarın sıra sıra yükselmesini izlemek, sonunda "
                           "binanın baştan yükselişini görmek) Brickhaven bunu saatlerce, önünde hep yumuşak bir hedefle verir."]),
                   ],
                   faq=[("Townscaper gibi hedefi olan bir oyun var mı?",
                         "Brickhaven hikâyesi ve hedefleri olan rahat bir sahil kasabası kurma oyunu: dokuz binayı tuğla tuğla yeniden kur, sonra kendi binalarını tasarla ve süsle."),
                        ("Brickhaven internet ister mi?",
                         "Hayır, iPhone ve iPad'de tamamen internetsiz oynanır.")]),
    }),
    dict(app="glowfly", key="idlebreakout", img="ch5", langs={
        "en": dict(path="/glowfly/idle-breakout-alternative/",
                   title="Idle Breakout Alternative for iPhone: A Calm Idle Brick Breaker With a Story",
                   desc="Loved Idle Breakout? Glowfly is an idle brick breaker for iPhone and iPad: lights bounce and break glass walls on their own, merge into brighter ones and keep playing while you're away.",
                   intro=["Idle Breakout turned the bouncing-ball brick game into an idle game: buy balls, upgrade them, watch the board "
                          "clear. Glowfly keeps that loop and wraps it in a quiet night sky with a story."],
                   sections=[
                       ("What you will recognise", {"list": [
                           "Balls (here, lights) bounce by themselves and break blocks for currency.",
                           "Buy more lights or level them up; tap blocks yourself to help.",
                           "Boards get tougher: glass, rock and hard stone.",
                           "Progress keeps going while the game is closed."]}),
                       ("What Glowfly adds", {"list": [
                           "Merging: ten identical lights become one brighter light, twelve kinds in all.",
                           "Five skill slots per light (levels 5, 10, 20, 30, 45), three choices each.",
                           "Star dust: start over from night 100 and come back faster for good.",
                           "A story told in postcards across 30 chapters, and nights that never end.",
                           "Hand-drawn night landscapes and soft lo-fi music.",
                           "No forced ads: an ad plays only if you choose one for a reward."]}),
                   ],
                   faq=[("Is there an Idle Breakout game for iPhone?",
                         "Glowfly is an idle brick breaker for iPhone and iPad in the same spirit: lights bounce and break walls on their own, you buy and upgrade them, and they keep working while you're away."),
                        ("Is Glowfly free?",
                         "Yes, free to play from the first night to the last, with optional purchases. Ads only play when you choose to watch one.")]),
        "tr": dict(path="/glowfly/tr/idle-breakout-alternatifi/",
                   title="iPhone İçin Idle Breakout Alternatifi: Hikâyesi Olan Sakin Bir Idle Tuğla Kırma Oyunu",
                   desc="Idle Breakout'u sevdiysen: Glowfly iPhone ve iPad için bir idle tuğla kırma oyunu. Işıklar kendi kendine seker ve cam duvarları kırar, birleşip daha parlak olur, sen yokken de oynar.",
                   intro=["Idle Breakout, seken topla tuğla kırma oyununu idle oyuna çevirdi: top al, yükselt, tahtanın temizlenmesini izle. "
                          "Glowfly bu döngüyü korur ve sessiz bir gece gökyüzüyle, bir hikâyeyle sarar."],
                   sections=[
                       ("Tanıdık gelecekler", {"list": [
                           "Toplar (burada ışıklar) kendi kendine seker ve para için blok kırar.",
                           "Daha çok ışık al ya da seviye yükselt; yardım için bloklara kendin dokun.",
                           "Tahtalar zorlaşır: cam, kaya ve sert taş.",
                           "Oyun kapalıyken de ilerleme sürer."]}),
                       ("Glowfly'ın kattıkları", {"list": [
                           "Birleştirme: on aynı ışık daha parlak tek bir ışık olur; toplam on iki tür.",
                           "Her ışık için beş beceri yuvası (5, 10, 20, 30, 45. seviye), her seçimde üç seçenek.",
                           "Yıldız tozu: 100. geceden sonra baştan başla, kalıcı olarak daha hızlı dön.",
                           "30 bölüm boyunca kartpostallarla anlatılan hikâye ve bitmeyen geceler.",
                           "Elle çizilmiş gece manzaraları ve yumuşak lo-fi müzik.",
                           "Zorla reklam yok: reklam yalnız ödül için sen seçersen oynar."]}),
                   ],
                   faq=[("iPhone için Idle Breakout gibi bir oyun var mı?",
                         "Glowfly aynı ruhta, iPhone ve iPad için bir idle tuğla kırma oyunu: ışıklar kendi kendine seker ve duvar kırar, onları alır ve yükseltirsin, sen yokken de çalışırlar."),
                        ("Glowfly ücretsiz mi?",
                         "Evet, ilk geceden son geceye ücretsiz oynanır, isteğe bağlı satın almalar var. Reklam yalnız sen izlemeyi seçersen oynar.")]),
    }),
    dict(app="besmele", key="muslimpro", img=None, langs={
        "en": dict(path="/besmele/en/muslim-pro-alternative/",
                   title="An Ad-Free Muslim Pro Alternative: Prayer Times, Qur'an and Qibla",
                   desc="Looking for a simpler, ad-free alternative to Muslim Pro? Bismillah has prayer times with adhan, the Qur'an with audio, a Qibla compass and a missed prayer tracker, and calculates times on your phone.",
                   intro=["Muslim Pro is one of the best-known Islamic apps, with a free version and a paid premium tier. Some people "
                          "simply want something smaller and quieter for daily use. Bismillah is built for that."],
                   sections=[
                       ("What Bismillah covers", {"list": [
                           "Prayer times with adhan notifications, calculated on your phone.",
                           "Calculation method and Asr setting chosen for your location, changeable in Settings.",
                           "The Qur'an with audio and translation.",
                           "A Qibla compass with calibration help.",
                           "A missed prayer (qada) tracker and a dhikr counter.",
                           "A daily verse, hadith, dua and one of the 99 Beautiful Names."]}),
                       ("Why people switch to a smaller app", {"list": [
                           "No ads in the middle of prayer times or the Qur'an.",
                           "No account to create.",
                           "Your location is used on the phone to calculate times and the Qibla.",
                           "One calm screen for the day instead of a feed."]}),
                   ],
                   faq=[("Is there a free Muslim Pro alternative without ads?",
                         "Bismillah (Besmele) is free and ad-free, with prayer times, adhan, the Qur'an with audio, a Qibla compass and a missed prayer tracker."),
                        ("Does Bismillah work offline?",
                         "Prayer times and the Qibla are calculated on your phone, so they keep working without a connection.")]),
        "tr": dict(path="/besmele/muslim-pro-alternatifi/",
                   title="Reklamsız Bir Muslim Pro Alternatifi: Namaz Vakitleri, Kur'an ve Kıble",
                   desc="Muslim Pro'ya daha sade, reklamsız bir alternatif mi arıyorsun? Besmele'de ezanlı namaz vakitleri, sesli Kur'an, kıble pusulası ve kaza takibi var; vakitleri telefonunda hesaplar.",
                   intro=["Muslim Pro en bilinen İslami uygulamalardan biri; ücretsiz sürümü ve ücretli premium katmanı var. Bazıları ise "
                          "günlük kullanım için daha küçük ve sessiz bir şey ister. Besmele bunun için yapıldı."],
                   sections=[
                       ("Besmele'de neler var", {"list": [
                           "Ezan bildirimli namaz vakitleri, telefonunda hesaplanır.",
                           "Hesaplama yöntemi ve ikindi ayarı konumuna göre seçilir, Ayarlar'dan değiştirilebilir.",
                           "Sesli ve mealli Kur'an.",
                           "Kalibrasyon yardımlı kıble pusulası.",
                           "Kaza namazı takibi ve zikirmatik.",
                           "Her gün bir ayet, hadis, dua ve Esmaül Hüsna'dan bir isim."]}),
                       ("Neden daha küçük bir uygulama", {"list": [
                           "Namaz vakitlerinin ya da Kur'an'ın ortasında reklam yok.",
                           "Hesap açmak gerekmez.",
                           "Konumun vakitleri ve kıbleyi hesaplamak için telefonda kullanılır.",
                           "Akış yerine günün tek, sakin bir ekranı."]}),
                   ],
                   faq=[("Reklamsız, ücretsiz bir Muslim Pro alternatifi var mı?",
                         "Besmele ücretsiz ve reklamsız: namaz vakitleri, ezan, sesli Kur'an, kıble pusulası ve kaza takibi var."),
                        ("Besmele internetsiz çalışır mı?",
                         "Namaz vakitleri ve kıble telefonunda hesaplanır, bu yüzden bağlantı olmadan da çalışır.")]),
    }),
]
EXTRA += ALT

# Brickhaven guides added 2026-11-22: FAQ, offline games for a flight, the winter season, restoration games. No other game's
# name. Prices are never written here (they change by country and season); pages say they are on the App Store.
# FPS_SETTING_LIVE: the Frame rate setting (Auto / 30 / 60 FPS) ships with Brickhaven 1.4.3; set True once it is on the store.
FPS_SETTING_LIVE = True
_HEAT_EN = ("Brickhaven lowers its own graphics a step at a time when the device gets warm, and Low Power Mode makes it lighter "
            "still. Settings → Display → Graphics: Normal is the lighter choice.")
_HEAT_TR = ("Brickhaven cihaz ısındıkça grafiği kendiliğinden adım adım hafifletir; Düşük Güç Modu onu daha da hafifletir. "
            "Ayarlar → Görüntü → Grafik: Normal daha hafif seçenektir.")
if FPS_SETTING_LIVE:
    _HEAT_EN += (" Settings → Display → Frame rate offers Auto, 30 FPS and 60 FPS: 30 FPS keeps the phone cooler and the battery "
                 "lasts longer, Auto switches to 30 only when the phone is hot or in Low Power Mode.")
    _HEAT_TR += (" Ayarlar → Görüntü → Kare hızı'nda Otomatik, 30 FPS ve 60 FPS var: 30 FPS telefonu daha serin tutar ve pil daha "
                 "uzun gider; Otomatik yalnız telefon ısınınca ya da Düşük Güç Modu'nda 30'a geçer.")

BH_NEW = [
    dict(app="brickhaven", key="faq", img="firin", langs={
        "en": dict(path="/brickhaven/faq/",
                   title="Brickhaven FAQ: Price, Ads, iPad, iCloud, Languages and the Winter Season",
                   desc="Brickhaven is a cozy first-person brick building game for iPhone and iPad. The first two buildings are free, "
                        "the rest of the town is a one-time purchase that removes the ads, with no timers or subscriptions. It plays fully "
                        "offline and keeps your town in your own iCloud.",
                   intro=["Short, plain answers to the questions people ask most about Brickhaven before and after they install it. "
                          "If yours is not here, write to hyapps@outlook.com: a real person (the developer) answers."],
                   sections=[
                       ("Brickhaven at a glance", {"list": [
                           "Genre: cozy first-person building game; you lay every brick by hand.",
                           "Story: rebuild Grandma Rose's seaside town, nine buildings from the Bakery to the Train Station.",
                           "Devices: iPhone and iPad (iOS 18 or later), played in landscape.",
                           "Offline: yes, fully. No account, no timers, no energy.",
                           "Free part: the Bakery and the Red Barn. The Whole Town is a one-time purchase.",
                           "Languages (23): English, Turkish, German, French, Spanish, Italian, Portuguese (Brazil), Japanese, Korean, Chinese (Simplified and Traditional), Russian, Swedish, Danish, Norwegian, Finnish, Dutch, Polish, Indonesian, Thai, Vietnamese, Arabic and Hebrew.",
                           "Extras: the Architect's Table (design your own building), Decorate, Game Center leaderboards, color-blind mode."]}),
                   ],
                   faq=[("Is Brickhaven free?",
                         "You can download it and play the first two buildings, the Bakery and the Red Barn, without paying. The Whole Town is a one-time in-app purchase that opens the other seven buildings, the Architect's Table and Decorate. There is no subscription."),
                        ("How much does the Whole Town cost?",
                         "The current price for your country is shown on the App Store page and on the purchase screen in the game. Prices differ by country and can change for seasonal offers, so this page does not list them."),
                        ("What does Deluxe add?",
                         "Deluxe includes the Whole Town plus supporter extras: four special brick colors for the Architect's Table (gold, marble, midnight blue and moss), a dog or cat companion that follows you around, and Rose's Garden decorations such as a gazebo, greenhouse, fountain and rose arch. If you already own the Whole Town you can upgrade to Deluxe."),
                        ("Does Brickhaven have ads?",
                         "Only in the free part: the two free buildings may show a short ad between sections. The Whole Town (a one-time purchase) removes all ads. There are no energy bars and no timers that make you wait."),
                        ("Does it work without internet?",
                         "Yes. Brickhaven plays fully offline, so it works on a plane, on the subway or anywhere without signal. Purchases, iCloud sync and Game Center use the internet when it is there."),
                        ("Can I play on iPad?",
                         "Yes. Brickhaven runs on iPhone and iPad and is played in landscape on both. One purchase covers both devices with the same Apple Account."),
                        ("Will my town move to a new phone or iPad?",
                         "Yes. Your saves are kept in your own iCloud. Sign in with the same Apple Account and your town comes along. The game has three save slots."),
                        ("I bought it before. How do I get it back?",
                         "Open the purchase screen or Settings and tap Restore Purchases. Purchases are also shared with your Family Sharing group."),
                        ("Which languages does Brickhaven support?",
                         "23 languages: English, Turkish, German, French, Spanish, Italian, Portuguese (Brazil), Japanese, Korean, Chinese (Simplified and Traditional), Russian, Swedish, Danish, Norwegian, Finnish, Dutch, Polish, Indonesian, Thai, Vietnamese, Arabic and Hebrew. The game follows your device language; you can change it per app in the iOS Settings app."),
                        ("What is the winter season?",
                         "From 1 December to 15 January the town turns snowy by itself: snow on the grass, roofs and roads, light strings and wreaths on finished buildings, a decorated tree on the square once the Clock Tower is rebuilt, and winter decorations in Decorate. You can switch it off in Settings → Game → Winter look."),
                        ("My phone gets warm. What can I do?", _HEAT_EN),
                        ("Is there a mode for color blindness?",
                         "Yes. Settings → Color-blind mode prints a small symbol on every brick color, so shapes, not colors alone, tell them apart."),
                        ("How long does it take to finish?",
                         "It depends on how you play. The Bakery is a short tutorial; later buildings have more than a thousand bricks each. There is no rush: nothing runs out while you are away."),
                        ("Does Brickhaven collect personal data?",
                         "No. There is no account and no tracking. The App Store version sends only anonymous play statistics and crash reports that are not linked to you. The privacy policy explains it in plain words."),
                        ("Is it suitable for children?",
                         "Yes. Brickhaven is rated 4+ and has no violence or chat; the few ads in the free part are limited to ads suitable for everyone, and the Whole Town removes them. Purchases go through the App Store, so Ask to Buy and Screen Time limits apply.")]),
        "tr": dict(path="/brickhaven/tr/sss/",
                   title="Brickhaven SSS: Fiyat, Reklam, iPad, iCloud, Diller ve Kış Mevsimi",
                   desc="Brickhaven, iPhone ve iPad için rahat, birinci şahıs bir tuğla inşa oyunu. İlk iki bina ücretsiz, kasabanın "
                        "geri kalanı reklamları da kaldıran tek seferlik bir satın alma; zamanlayıcı ve abonelik yok. Tamamen internetsiz oynanır, "
                        "kasaban kendi iCloud'unda saklanır.",
                   intro=["Brickhaven'ı indirmeden önce ve sonra en çok sorulan sorulara kısa ve açık cevaplar. Sorunun cevabı "
                          "burada yoksa hyapps@outlook.com adresine yaz: gerçek bir kişi (geliştirici) cevap verir."],
                   sections=[
                       ("Bir bakışta Brickhaven", {"list": [
                           "Tür: rahat, birinci şahıs inşa oyunu; her tuğlayı kendi elinle koyarsın.",
                           "Hikâye: Büyükanne Rose'un sahil kasabasını yeniden kur; Fırın'dan Tren İstasyonu'na dokuz bina.",
                           "Cihazlar: iPhone ve iPad (iOS 18 ve sonrası), yatay ekranda oynanır.",
                           "İnternet: gerekmez. Hesap, zamanlayıcı ve enerji yok.",
                           "Ücretsiz kısım: Fırın ve Kırmızı Ahır. Tüm Kasaba tek seferlik bir satın alma.",
                           "Diller (23): Türkçe, İngilizce, Almanca, Fransızca, İspanyolca, İtalyanca, Portekizce (Brezilya), Japonca, Korece, Çince (Basitleştirilmiş ve Geleneksel), Rusça, İsveççe, Danca, Norveççe, Fince, Felemenkçe, Lehçe, Endonezce, Tayca, Vietnamca, Arapça ve İbranice.",
                           "Ek olarak: Mimar Masası (kendi binanı tasarla), Süsle, Game Center sıralamaları, renk körü modu."]}),
                   ],
                   faq=[("Brickhaven ücretsiz mi?",
                         "İndirip ilk iki binayı, Fırın'ı ve Kırmızı Ahır'ı ödeme yapmadan oynayabilirsin. Tüm Kasaba, diğer yedi binayı, Mimar Masası'nı ve Süsle'yi açan tek seferlik bir uygulama içi satın almadır. Abonelik yok."),
                        ("Tüm Kasaba ne kadar?",
                         "Ülkene göre güncel fiyat App Store sayfasında ve oyundaki satın alma ekranında yazar. Fiyatlar ülkeye göre değişir ve mevsimlik fırsatlarda farklı olabilir; bu yüzden bu sayfada fiyat yazmıyoruz."),
                        ("Deluxe ne ekler?",
                         "Deluxe, Tüm Kasaba'yı ve destekçi eklerini içerir: Mimar Masası için dört özel tuğla rengi (altın, mermer, gece mavisi, yosun), seni takip eden bir köpek ya da kedi dost ve çardak, sera, çeşme, gül kemeri gibi Rose'un Bahçesi süsleri. Tüm Kasaba'yı zaten aldıysan Deluxe'e yükseltebilirsin."),
                        ("Brickhaven'da reklam var mı?",
                         "Yalnız ücretsiz kısımda: iki ücretsiz binada bölüm aralarında kısa bir reklam çıkabilir. Tüm Kasaba (tek seferlik satın alma) bütün reklamları kaldırır. Enerji çubuğu ya da bekleten zamanlayıcı yok."),
                        ("İnternetsiz çalışır mı?",
                         "Evet. Brickhaven tamamen internetsiz oynanır; uçakta, metroda, çekmeyen her yerde çalışır. Satın alma, iCloud eşitlemesi ve Game Center internet olduğunda onu kullanır."),
                        ("iPad'de oynanır mı?",
                         "Evet. Brickhaven iPhone ve iPad'de çalışır, ikisinde de yatay ekranda oynanır. Aynı Apple Hesabı ile tek satın alma iki cihazda da geçerlidir."),
                        ("Kasabam yeni telefonuma ya da iPad'ime geçer mi?",
                         "Evet. Kayıtların kendi iCloud'unda tutulur. Aynı Apple Hesabı ile girince kasaban seninle gelir. Oyunda üç kayıt yuvası var."),
                        ("Daha önce satın aldım, nasıl geri alırım?",
                         "Satın alma ekranını ya da Ayarlar'ı aç ve Satın alımları geri yükle'ye dokun. Satın almalar Aile Paylaşımı grubunla da paylaşılır."),
                        ("Brickhaven hangi dilleri destekliyor?",
                         "23 dil: Türkçe, İngilizce, Almanca, Fransızca, İspanyolca, İtalyanca, Portekizce (Brezilya), Japonca, Korece, Çince (Basitleştirilmiş ve Geleneksel), Rusça, İsveççe, Danca, Norveççe, Fince, Felemenkçe, Lehçe, Endonezce, Tayca, Vietnamca, Arapça ve İbranice. Oyun cihazının dilini izler; iOS Ayarlar uygulamasında uygulama başına değiştirebilirsin."),
                        ("Kış mevsimi nedir?",
                         "1 Aralık – 15 Ocak arasında kasaba kendiliğinden karlanır: çimlerde, çatılarda ve yollarda kar, bitmiş binalarda ışık dizileri ve çelenkler, Saat Kulesi yeniden yapılınca meydanda süslü bir çam, Süsle'de kış süsleri. Ayarlar → Oyun → Kış görünümü'nden kapatabilirsin."),
                        ("Telefonum ısınıyor, ne yapabilirim?", _HEAT_TR),
                        ("Renk körleri için bir mod var mı?",
                         "Evet. Ayarlar → Renk körü modu her tuğla rengine küçük bir simge basar; renkler yalnız renkle değil, şekille de ayrılır."),
                        ("Bitirmek ne kadar sürer?",
                         "Nasıl oynadığına bağlı. Fırın kısa bir eğitim; sonraki binaların her birinde binden fazla tuğla var. Acele yok: sen yokken hiçbir şey tükenmez."),
                        ("Brickhaven kişisel veri topluyor mu?",
                         "Hayır. Hesap ve takip yok. App Store sürümü yalnız sana bağlanmayan anonim oyun istatistikleri ve çökme raporları gönderir. Gizlilik politikası bunu açıkça anlatır."),
                        ("Çocuklar için uygun mu?",
                         "Evet. Brickhaven 4+ yaş derecelendirmeli; şiddet ve sohbet yok, ücretsiz kısımdaki az sayıdaki reklam herkese uygun reklamlarla sınırlı ve Tüm Kasaba bunları kaldırır. Satın almalar App Store üzerinden yapılır, Satın Alma İzni ve Ekran Süresi sınırları geçerlidir.")]),
    }),
    dict(app="brickhaven", key="plane", img="kafe", langs={
        "en": dict(path="/brickhaven/games-to-play-on-a-plane/",
                   title="Games to Play on a Plane Without Internet: An iPhone and iPad Checklist",
                   desc="The best games for a flight are ones that need no internet, no account check and no timers. Download and "
                        "open them at home, restore purchases before you leave, and switch on Low Power Mode on board. Brickhaven, a "
                        "cozy brick building game, plays fully offline on iPhone and iPad.",
                   intro=["Airplane Wi-Fi is slow, expensive or missing, and many games quietly need a connection: to log in, to load "
                          "levels, to show ads or to check a purchase. A few minutes of preparation at home makes the difference "
                          "between a calm flight and a screen that says \"No connection\"."],
                   sections=[
                       ("Before you leave home", {"list": [
                           "Install the games while you are on Wi-Fi; large games download extra content on first launch.",
                           "Open every game once and play a minute, so first-run downloads, tutorials and sign-ins are done.",
                           "Restore or make any purchases at home; the App Store cannot confirm a new purchase in the air.",
                           "Update the games a day before, not at the gate.",
                           "Charge the phone and pack a cable or power bank; 3D games use more battery than puzzles."]}),
                       ("On board", {"list": [
                           "Switch on Airplane Mode early: the phone stops searching for signal and saves battery.",
                           "Turn on Low Power Mode and lower the brightness a little.",
                           "Use headphones or play muted; most cozy games are fine without sound.",
                           "Pick a game you can pause at any moment: meal service and landing never wait."]}),
                       ("What makes a good flight game", [
                           "It works with no connection at all, it saves often, it has no timers or energy that run out, and you can "
                           "stop in the middle without losing anything. Building, puzzle and story games with a steady pace fit best; "
                           "online multiplayer games and games with forced ads usually do not work offline."]),
                       ("Brickhaven on a flight", [
                           "Brickhaven is a cozy first-person building game: you find the right brick in the pile, carry it and lay it, "
                           "rebuilding a seaside town one building at a time. It plays fully offline, has no timers, and saves "
                           "every few seconds, so you can close it the moment the seatbelt sign comes on.",
                           "The first two buildings are free, and a building takes a good while, enough for a short flight. On a long one, "
                           "the Architect's Table lets you design your own house and build it on your lot."]),
                       ("Another offline game from the same studio", [
                           "Birbdoku, a cozy logic puzzle with two cockatiels (one bird in every row, column and color), also plays "
                           "offline; only the rankings and friends update when you are back online."]),
                   ],
                   faq=[("Which iPhone games work in Airplane Mode?",
                         "Any game that does not need an account check, online levels or ads to start. Brickhaven and Birbdoku both play offline; open them once at home before the flight."),
                        ("Does Brickhaven need Wi-Fi?",
                         "No. Brickhaven plays fully offline. Purchases, iCloud sync and Game Center simply wait until you are online again."),
                        ("How do I save battery while gaming on a plane?",
                         "Turn on Airplane Mode and Low Power Mode, lower the brightness and play with headphones or muted. Brickhaven also makes its graphics lighter by itself in Low Power Mode.")]),
        "tr": dict(path="/brickhaven/tr/ucakta-oynanacak-oyunlar/",
                   title="Uçakta İnternetsiz Oynanacak Oyunlar: iPhone ve iPad İçin Kontrol Listesi",
                   desc="Uçuş için en iyi oyunlar internet, hesap kontrolü ve zamanlayıcı istemeyenlerdir. Evde indirip bir kez aç, "
                        "satın almaları yola çıkmadan geri yükle, uçakta Düşük Güç Modu'nu aç. Rahat bir tuğla inşa oyunu olan "
                        "Brickhaven, iPhone ve iPad'de tamamen internetsiz oynanır.",
                   intro=["Uçak Wi-Fi'si yavaş, pahalı ya da hiç yok; birçok oyun ise sessizce bağlantı ister: giriş için, bölüm "
                          "yüklemek için, reklam göstermek ya da satın almayı doğrulamak için. Evde birkaç dakikalık hazırlık, sakin "
                          "bir uçuşla \"Bağlantı yok\" yazan bir ekran arasındaki farktır."],
                   sections=[
                       ("Evden çıkmadan önce", {"list": [
                           "Oyunları Wi-Fi'deyken yükle; büyük oyunlar ilk açılışta ek içerik indirir.",
                           "Her oyunu bir kez açıp bir dakika oyna; ilk açılış indirmeleri, eğitim ve girişler bitsin.",
                           "Satın almaları evde yap ya da geri yükle; App Store havada yeni bir satın almayı doğrulayamaz.",
                           "Oyunları kapıda değil, bir gün önceden güncelle.",
                           "Telefonu şarj et, kablo ya da powerbank al; 3B oyunlar bulmacalardan daha çok pil harcar."]}),
                       ("Uçakta", {"list": [
                           "Uçak Modu'nu erken aç: telefon sinyal aramayı bırakır, pil tasarrufu olur.",
                           "Düşük Güç Modu'nu aç, parlaklığı biraz kıs.",
                           "Kulaklıkla ya da sessiz oyna; rahat oyunların çoğu sessiz de güzel.",
                           "Her an durdurabileceğin bir oyun seç: yemek servisi ve iniş beklemez."]}),
                       ("İyi bir uçuş oyunu nasıl olur", [
                           "Hiç bağlantı olmadan çalışır, sık kaydeder, tükenen zamanlayıcı ya da enerji yoktur ve yarıda bıraktığında "
                           "bir şey kaybetmezsin. Sakin tempolu inşa, bulmaca ve hikâye oyunları en iyisidir; çevrimiçi çok oyunculu "
                           "oyunlar ve zorla reklam gösteren oyunlar genelde internetsiz çalışmaz."]),
                       ("Uçakta Brickhaven", [
                           "Brickhaven rahat, birinci şahıs bir inşa oyunu: yığında doğru tuğlayı bulur, taşır ve koyarsın; bir sahil "
                           "kasabasını bina bina yeniden kurarsın. Tamamen internetsiz oynanır, zamanlayıcı yoktur, birkaç "
                           "saniyede bir kaydeder; kemer ışığı yanınca hemen kapatabilirsin.",
                           "İlk iki bina ücretsiz ve bir bina epey sürer, kısa bir uçuşa yeter. Uzun uçuşta Mimar Masası'nda kendi evini "
                           "tasarlayıp arsana kurabilirsin."]),
                       ("Aynı stüdyodan internetsiz bir oyun daha", [
                           "İki sultan papağanıyla rahat bir mantık bulmacası olan Birbdoku da (her satıra, sütuna ve renge bir kuş) "
                           "internetsiz oynanır; yalnız sıralamalar ve arkadaşlar bağlanınca güncellenir."]),
                   ],
                   faq=[("Uçak Modu'nda hangi iPhone oyunları çalışır?",
                         "Açılmak için hesap kontrolü, çevrimiçi bölüm ya da reklam istemeyen her oyun. Brickhaven ve Birbdoku ikisi de internetsiz oynanır; uçuştan önce evde bir kez aç."),
                        ("Brickhaven Wi-Fi ister mi?",
                         "Hayır. Brickhaven tamamen internetsiz oynanır. Satın alma, iCloud eşitlemesi ve Game Center yeniden bağlanana kadar bekler."),
                        ("Uçakta oyun oynarken pil nasıl korunur?",
                         "Uçak Modu'nu ve Düşük Güç Modu'nu aç, parlaklığı kıs, kulaklıkla ya da sessiz oyna. Brickhaven Düşük Güç Modu'nda grafiği kendiliğinden hafifletir.")]),
    }),
    dict(app="brickhaven", key="winter", img="winter", langs={
        "en": dict(path="/brickhaven/cozy-winter-game/",
                   title="A Cozy Winter Game for iPhone and iPad: Snow Season in Brickhaven",
                   desc="From 1 December to 15 January, Brickhaven's seaside town turns white by itself: snow on the grass, roofs and "
                        "roads, light strings and wreaths on every finished building, a decorated tree on the square and winter "
                        "decorations to place. It is a calm, offline building game with no timers.",
                   intro=["Winter is the season for slow evenings, warm drinks and something gentle on the screen. Brickhaven is a cozy "
                          "first-person building game where you rebuild a seaside town brick by brick, and in December the whole town "
                          "dresses for the holidays. Nothing to download: the winter look switches on by itself."],
                   sections=[
                       ("What changes in winter", {"list": [
                           "Snowy grass, white hills and a pale winter sky over the town.",
                           "Snow on the roads and between the paving stones, and patches of snow on the beach.",
                           "Snow on the roof of every finished building, a string of colored lights along the eaves and a wreath on the front door.",
                           "A decorated tree with a star on the town square, next to the Clock Tower once you rebuild it.",
                           "Falling snow on the main menu (it stops if Reduce Motion is on)."]}),
                       ("Winter decorations", [
                           "In Decorate, a Winter group appears during the season: a snowman, gift boxes, a lantern and a sled. Place "
                           "them anywhere in town; the ones you place stay after the season ends. Decorate is part of the Whole Town."]),
                       ("When it starts and how to switch it off", [
                           "The winter look follows your device's calendar: it is on from 1 December to 15 January, every year. If you "
                           "prefer green grass, open Settings → Game → Winter look and turn it off; the switch only appears during the "
                           "season, and winter comes back on by itself next year."]),
                       ("Why it suits a winter evening", [
                           "There is no clock in Brickhaven: no timers, no energy, nothing that spoils while you are away. You lay a "
                           "few rows of bricks, watch a building rise and the owner come home, and put the phone down whenever you "
                           "like. It plays fully offline, so it also suits holiday trips."]),
                   ],
                   faq=[("When is winter in Brickhaven?",
                         "From 1 December to 15 January, by your device's calendar. It switches on and off by itself."),
                        ("Do I have to pay for the winter look?",
                         "No. The snowy town is for everyone, including the free buildings. The winter decorations live in Decorate, which comes with the Whole Town."),
                        ("Can I turn the snow off?",
                         "Yes: Settings → Game → Winter look. The switch appears only during the season, and winter returns by itself the next year.")]),
        "tr": dict(path="/brickhaven/tr/kis-oyunu/",
                   title="iPhone ve iPad İçin Rahat Bir Kış Oyunu: Brickhaven'da Kar Mevsimi",
                   desc="1 Aralık – 15 Ocak arasında Brickhaven'ın sahil kasabası kendiliğinden beyaza bürünür: çimlerde, çatılarda "
                        "ve yollarda kar, her bitmiş binada ışık dizileri ve çelenkler, meydanda süslü bir çam ve yerleştirilecek kış "
                        "süsleri. Zamanlayıcısız, internetsiz, sakin bir inşa oyunu.",
                   intro=["Kış; yavaş akşamların, sıcak içeceklerin ve ekranda yumuşak bir şeylerin mevsimi. Brickhaven, bir sahil "
                          "kasabasını tuğla tuğla yeniden kurduğun rahat, birinci şahıs bir inşa oyunu; Aralık'ta bütün kasaba "
                          "yılbaşına hazırlanır. İndirecek bir şey yok: kış görünümü kendiliğinden açılır."],
                   sections=[
                       ("Kışın neler değişir", {"list": [
                           "Karlı çimler, beyaz tepeler ve kasabanın üstünde soluk bir kış göğü.",
                           "Yollarda ve kaldırım taşlarının arasında kar, plajda kar lekeleri.",
                           "Her bitmiş binanın çatısında kar, saçak boyunca renkli ışık dizisi ve ön kapıda çelenk.",
                           "Saat Kulesi'ni yeniden yapınca, yanında kasaba meydanında yıldızlı, süslü bir çam.",
                           "Ana menüde kar yağışı (Hareketi Azalt açıksa durur)."]}),
                       ("Kış süsleri", [
                           "Mevsim boyunca Süsle'de bir Kış grubu belirir: kardan adam, hediye kutuları, fener ve kızak. Kasabanın "
                           "istediğin yerine koy; koyduğun süsler mevsim bitince de kalır. Süsle, Tüm Kasaba ile gelir."]),
                       ("Ne zaman başlar, nasıl kapatılır", [
                           "Kış görünümü cihazının takvimini izler: her yıl 1 Aralık'tan 15 Ocak'a kadar açıktır. Yeşil çim istersen "
                           "Ayarlar → Oyun → Kış görünümü'nü kapat; anahtar yalnız mevsimde görünür, kış ertesi yıl kendiliğinden "
                           "yine açılır."]),
                       ("Neden kış akşamına yakışır", [
                           "Brickhaven'da saat yok: zamanlayıcı, enerji, sen yokken bozulan bir şey yok. Birkaç sıra tuğla örersin, "
                           "bir binanın yükselişini ve sahibinin eve dönüşünü izlersin, telefonu istediğin an bırakırsın. Tamamen "
                           "internetsiz oynanır; tatil yolculuklarına da uygun."]),
                   ],
                   faq=[("Brickhaven'da kış ne zaman?",
                         "Cihazının takvimine göre 1 Aralık – 15 Ocak arası. Kendiliğinden açılır ve kapanır."),
                        ("Kış görünümü ücretli mi?",
                         "Hayır. Karlı kasaba ücretsiz binalar dahil herkes için. Kış süsleri Süsle'de; Süsle Tüm Kasaba ile gelir."),
                        ("Karı kapatabilir miyim?",
                         "Evet: Ayarlar → Oyun → Kış görünümü. Anahtar yalnız mevsimde görünür, kış ertesi yıl kendiliğinden döner.")]),
    }),
    dict(app="brickhaven", key="restore", img="istasyon", langs={
        "en": dict(path="/brickhaven/restoration-games-iphone/",
                   title="Restoration Games for iPhone: Rebuild a Ruined Town One Brick at a Time",
                   desc="Restoration games are about bringing something neglected back to life, step by step, and seeing the "
                        "result. In Brickhaven you restore a ruined seaside town: lay every brick of nine buildings by hand and each "
                        "finished one brings its owner home. Offline, no timers.",
                   intro=["There is a special kind of calm in fixing things: a messy room put in order, an old house brought back, a "
                          "ruin that slowly turns into a home. Restoration and tidy-up games capture that feeling, and they have "
                          "become one of the most loved corners of cozy gaming."],
                   sections=[
                       ("What makes restoration so satisfying", {"list": [
                           "A clear before and after: you can always see how far you have come.",
                           "Small, repeatable steps that need focus but not stress.",
                           "Order out of chaos: every piece ends up where it belongs.",
                           "A reason to care: a place, and the people who lived there, come back."]}),
                       ("Kinds of restoration games", [
                           "Some games clean and repair objects, some renovate rooms and houses, some tidy and unpack belongings, and "
                           "some rebuild whole places. They share a slow pace, no fail state and a reward you can look at."]),
                       ("Restoring a town in Brickhaven", [
                           "Grandma Rose left you Brickhaven, a seaside town that has fallen to ruin. Each building starts as an empty "
                           "frame and a pile of bricks: you pick the right shape and color, carry them and lay them course by course, "
                           "using the blueprint on the construction sign. Mistakes are fine: a wrong brick glows red and comes out again.",
                           "Finish a building and you watch it rise in a short film, its owner returns and the street fills with life: "
                           "Martha bakes bread again, Joe's cows are back in the barn, and in the end the train calls at the station. "
                           "After the story, the Architect's Table and Decorate let you keep shaping the town your way."]),
                       ("Good to know", {"list": [
                           "Nine story buildings, from the Bakery (a short tutorial) to the Train Station.",
                           "Skills make the work smoother over time: carry more, place faster, ride a quicker lift, pull bricks with a magnet.",
                           "Plays fully offline on iPhone and iPad; no timers, no energy.",
                           "The first two buildings are free; the Whole Town is a one-time purchase."]}),
                   ],
                   faq=[("Is there a game where you restore a town brick by brick?",
                         "Brickhaven: you rebuild a ruined seaside town by laying every brick of nine buildings yourself, in first person, on iPhone and iPad."),
                        ("Are restoration games relaxing?",
                         "Usually, yes: they have no fail state, a steady pace and a visible result. Brickhaven adds no timers and no energy, so you can stop whenever you like.")]),
        "tr": dict(path="/brickhaven/tr/kasaba-yenileme-oyunu/",
                   title="Kasaba Yenileme Oyunu: Yıkık Bir Kasabayı Tuğla Tuğla Yeniden Kur",
                   desc="Yenileme (restorasyon) oyunları, bakımsız kalmış bir şeyi adım adım yeniden canlandırmak ve sonucu görmekle "
                        "ilgilidir. Brickhaven'da yıkık bir sahil kasabasını yenilersin: dokuz binanın her tuğlasını elinle koyarsın, "
                        "biten her bina sahibini eve getirir. İnternetsiz, zamanlayıcısız.",
                   intro=["Bir şeyi düzeltmenin kendine has bir huzuru var: toparlanan dağınık bir oda, eski hâline dönen bir ev, "
                          "yavaş yavaş yuvaya dönüşen bir harabe. Yenileme ve toparlama oyunları bu duyguyu yakalar ve rahat "
                          "oyunların en sevilen köşelerinden biri oldu."],
                   sections=[
                       ("Yenilemek neden bu kadar keyifli", {"list": [
                           "Net bir önce ve sonra: ne kadar yol aldığını hep görürsün.",
                           "Dikkat isteyen ama strese sokmayan küçük, tekrarlanan adımlar.",
                           "Dağınıklıktan düzene: her parça ait olduğu yere gider.",
                           "Önemsemek için bir sebep: bir yer ve orada yaşayan insanlar geri döner."]}),
                       ("Yenileme oyunlarının türleri", [
                           "Kimi eşyaları temizleyip onarır, kimi odaları ve evleri yeniler, kimi eşyaları toplayıp yerleştirir, kimi "
                           "de koca bir yeri yeniden kurar. Ortak noktaları sakin tempo, kaybetmenin olmaması ve bakabileceğin bir ödül."]),
                       ("Brickhaven'da bir kasabayı yenilemek", [
                           "Büyükannen Rose sana Brickhaven'ı bıraktı: yıkılıp gitmiş bir sahil kasabası. Her bina boş bir iskelet ve "
                           "bir tuğla yığınıyla başlar: inşaat tabelasındaki plana bakarak doğru şekli ve rengi seçer, taşır, sıra sıra "
                           "örersin. Hata sorun değil: yanlış tuğla kırmızı yanar ve geri sökülür.",
                           "Binayı bitirince kısa bir filmle yükselişini izlersin, sahibi döner ve sokak canlanır: Martha yine ekmek "
                           "pişirir, Joe'nun inekleri ahıra döner, sonunda tren istasyona uğrar. Hikâyeden sonra Mimar Masası ve Süsle "
                           "ile kasabayı kendi zevkine göre şekillendirmeye devam edersin."]),
                       ("Bilmekte fayda var", {"list": [
                           "Fırın'dan (kısa bir eğitim) Tren İstasyonu'na dokuz hikâye binası.",
                           "Beceriler işi zamanla kolaylaştırır: daha çok taşı, daha hızlı koy, daha hızlı asansör, tuğla çeken mıknatıs.",
                           "iPhone ve iPad'de tamamen internetsiz; zamanlayıcı ve enerji yok.",
                           "İlk iki bina ücretsiz; Tüm Kasaba tek seferlik bir satın alma."]}),
                   ],
                   faq=[("Bir kasabayı tuğla tuğla yenilediğin bir oyun var mı?",
                         "Brickhaven: iPhone ve iPad'de, birinci şahıs görünümde dokuz binanın her tuğlasını kendin koyarak yıkık bir sahil kasabasını yeniden kurarsın."),
                        ("Yenileme oyunları rahatlatıcı mı?",
                         "Genelde evet: kaybetmek yok, tempo sakin, sonuç görünür. Brickhaven'da ayrıca zamanlayıcı ve enerji yok; istediğin an bırakabilirsin.")]),
    }),
]
EXTRA += BH_NEW

BIRB_NEW = [
    dict(app="birbdoku", key="daily", img=None, langs={
        "en": dict(path="/birbdoku/daily-puzzle-games-like-wordle/",
                   title="Daily Puzzle Games Like Wordle: 6 to Play Every Morning",
                   desc="Loved Wordle? Six daily puzzles with one new board a day, from word games to logic grids like Queens, and where to play them on iPhone.",
                   intro=["Wordle's magic was simple: one puzzle a day, the same for everyone, done in a few minutes, then a small result "
                          "to share. Plenty of games now follow that rhythm. Here are six, word and logic."],
                   items=["Wordle", "Connections", "Queens", "Zip", "Sudoku of the day", "Birbdoku"],
                   sections=[
                       ("Word puzzles", {"list": [
                           "Wordle (New York Times Games): guess a five-letter word in six tries.",
                           "Connections (New York Times Games): sort sixteen words into four hidden groups."]}),
                       ("Logic puzzles", {"list": [
                           "Queens (LinkedIn): one crown in every row, column and colored region; crowns never touch.",
                           "Zip (LinkedIn): draw one path through the numbered stops in order, filling every cell.",
                           "A daily sudoku: most sudoku apps and newspapers publish one board a day."]}),
                       ("Birbdoku: a daily Queens puzzle with two cockatiels", [
                           "Birbdoku puts the Queens rules on iPhone and iPad with birds instead of crowns: one bird in every row, column "
                           "and color, and birds never touch. A new daily board comes out at 07:00 UTC, the same for everyone, and you "
                           "can play today's board in your browser too.",
                           "Beyond the daily there is a long level path from 4×4 to 10×10, hide-and-seek levels, hints that explain the "
                           "logic, a streak garden and rankings for every player (this year and all time). It is free to play with ads."]),
                   ],
                   faq=[("Is there an app with a daily Queens puzzle?",
                         "Birbdoku has a daily Queens-style puzzle (one bird in every row, column and color) on iPhone and iPad, and the same board can be played on hyapps.app."),
                        ("When do daily puzzles reset?",
                         "In Birbdoku, every day at 07:00 UTC, at the same moment for everyone in the world.")]),
        "tr": dict(path="/birbdoku/tr/wordle-gibi-gunluk-bulmaca-oyunlari/",
                   title="Wordle Gibi Günlük Bulmaca Oyunları: Her Sabah Çözülecek 6 Bulmaca",
                   desc="Wordle'ı sevdiysen: kelime oyunlarından Queens gibi mantık tahtalarına, günde bir yeni tahtası olan altı bulmaca ve iPhone'da nerede oynanır.",
                   intro=["Wordle'ın sihri basitti: günde bir bulmaca, herkes için aynı, birkaç dakikada biter, sonra paylaşılacak küçük bir "
                          "sonuç. Artık birçok oyun bu ritmi izliyor. İşte kelime ve mantıktan altısı."],
                   items=["Wordle", "Connections", "Queens", "Zip", "Günün sudokusu", "Birbdoku"],
                   sections=[
                       ("Kelime bulmacaları", {"list": [
                           "Wordle (New York Times Games): beş harfli bir kelimeyi altı denemede bul.",
                           "Connections (New York Times Games): on altı kelimeyi dört gizli gruba ayır."]}),
                       ("Mantık bulmacaları", {"list": [
                           "Queens (LinkedIn): her satıra, sütuna ve renkli bölgeye bir taç; taçlar birbirine dokunmaz.",
                           "Zip (LinkedIn): numaralı durakları sırayla bağlayan, her kareyi dolduran tek bir yol çiz.",
                           "Günün sudokusu: çoğu sudoku uygulaması ve gazete günde bir tahta yayınlar."]}),
                       ("Birbdoku: iki sultan papağanıyla günlük Queens bulmacası", [
                           "Birbdoku, Queens kurallarını taç yerine kuşlarla iPhone ve iPad'e getirir: her satıra, sütuna ve renge bir kuş, "
                           "kuşlar birbirine değmez. Her gün 07:00 UTC'de (TR 10:00) herkese aynı yeni günlük tahta gelir; bugünün "
                           "tahtasını tarayıcında da çözebilirsin.",
                           "Günlük bulmacanın dışında 4×4'ten 10×10'a uzun bir seviye yolu, saklambaç seviyeleri, mantığı anlatan ipuçları, "
                           "seri bahçesi ve herkese açık sıralamalar (bu yıl ve tüm zamanlar) var. Reklamlı ve ücretsiz oynanır."]),
                   ],
                   faq=[("Günlük Queens bulmacası olan bir uygulama var mı?",
                         "Birbdoku'da iPhone ve iPad'de günlük Queens tarzı bir bulmaca var (her satıra, sütuna ve renge bir kuş); aynı tahta hyapps.app'te de çözülebilir."),
                        ("Günlük bulmacalar ne zaman yenilenir?",
                         "Birbdoku'da her gün 07:00 UTC'de (Türkiye saatiyle 10:00), dünyadaki herkes için aynı anda.")]),
    }),
    dict(app="birbdoku", key="cockatiel", img="garden", langs={
        "en": dict(path="/birbdoku/cockatiel-game/",
                   title="Cockatiel Game for iPhone: Birbdoku, a Cozy Puzzle With Two Cockatiels",
                   desc="Looking for a cockatiel game? Birbdoku is a cozy logic puzzle for iPhone and iPad starring two cockatiels, Pika and Chiko, with a garden that grows every day you play.",
                   intro=["Birbdoku is a puzzle game made by a cockatiel fan for cockatiel fans. Its two heroes are cockatiels: Pika, a "
                          "yellow lutino with a pink bow, and Chiko, a grey cockatiel with an orange cheek patch. They sit on the board, "
                          "make a different face in every cell, cheer when you are right and wander around their garden between levels."],
                   items=["Birbdoku"],
                   sections=[
                       ("What you do in the game", [
                           "Each level is a colored grid. You place one bird in every row, every column and every color, and birds may "
                           "never touch, not even diagonally. Tap once to rule a cell out with an X, tap twice to place a bird. Every "
                           "puzzle has exactly one solution, so it is pure logic, never guessing.",
                           "Every day you clear a level, Pika and Chiko's millet grows a little in their garden. Keep your streak for a "
                           "week and you get a present; water bottles save a missed day."]),
                       ("The cockatiels", {"list": [
                           "Pika: a lutino cockatiel (pale yellow and white) with long lashes and a pink bow.",
                           "Chiko: a grey cockatiel, the colour of wild cockatiels, with a pink beak and a grey crest.",
                           "Both have a set of faces (happy, curious, sleepy, proud…) and poses you can pick for your profile.",
                           "In the garden they walk, peck at seeds, nap, fly to the water bottle and react when you tap them."]}),
                       ("About real cockatiels", [
                           "Cockatiels are small parrots from Australia and the smallest members of the cockatoo family. They are known for "
                           "the crest on their head, round orange cheek patches and their whistling, and they are one of the most popular "
                           "pet birds in the world. Wild cockatiels are grey; lutino, pied and pearl birds are colour varieties bred by people."]),
                   ],
                   faq=[("Is there a game with cockatiels on iPhone?",
                         "Yes. Birbdoku is a cozy logic puzzle for iPhone and iPad whose two characters are cockatiels, Pika (lutino) and Chiko (grey)."),
                        ("Is Birbdoku good for bird lovers who don't play puzzles?",
                         "The first levels are tiny (4×4) and a short tutorial shows the rules, so you can learn as you go. Hints explain each step."),
                        ("Is it free?",
                         "Birbdoku is free to download and play, with ads. Optional purchases remove ads or add helpers.")]),
        "tr": dict(path="/birbdoku/tr/sultan-papagani-oyunu/",
                   title="Sultan Papağanı Oyunu: İki Sultan Papağanlı Bulmaca Birbdoku",
                   desc="Sultan papağanı oyunu mu arıyorsun? Birbdoku, iki sultan papağanı Pika ve Çiko'nun oynadığı, iPhone ve iPad için rahat bir mantık bulmacası; oynadığın her gün bahçeleri büyür.",
                   intro=["Birbdoku, sultan papağanı seven biri tarafından sultan papağanı sevenler için yapılmış bir bulmaca oyunu. İki "
                          "kahramanı da sultan papağanı: pembe fiyonklu sarı lutino Pika ve turuncu yanaklı gri Çiko. Tahtada otururlar, "
                          "her karede farklı bir yüz yaparlar, doğru hamlede sevinirler ve bölümler arasında bahçelerinde gezinirler."],
                   items=["Birbdoku"],
                   sections=[
                       ("Oyunda ne yapıyorsun", [
                           "Her bölüm renkli bir ızgara. Her satıra, her sütuna ve her renge bir kuş koyarsın; kuşlar çaprazdan bile "
                           "birbirine değemez. Bir kez dokununca kare X ile elenir, iki kez dokununca kuş konur. Her bulmacanın tek çözümü "
                           "var; tahmin değil, saf mantık.",
                           "Bölüm geçtiğin her gün Pika ile Çiko'nun bahçesindeki darı biraz büyür. Seriyi bir hafta korursan hediye gelir; "
                           "suluk kaçırdığın bir günü kurtarır."]),
                       ("Sultan papağanları", {"list": [
                           "Pika: uzun kirpikli, pembe fiyonklu lutino (açık sarı ve beyaz) bir sultan papağanı.",
                           "Çiko: doğadaki sultan papağanları gibi gri, pembe gagalı ve gri ibikli bir sultan papağanı.",
                           "İkisinin de bir yüz takımı (mutlu, meraklı, uykulu, gururlu…) ve profilin için seçebileceğin pozları var.",
                           "Bahçede yürür, tohum gagalar, uyuklar, suluğa uçar ve dokununca tepki verirler."]}),
                       ("Gerçek sultan papağanları hakkında", [
                           "Sultan papağanları Avustralya'dan gelen küçük papağanlardır ve kakadu ailesinin en küçük üyeleridir. Başlarındaki "
                           "ibik, yuvarlak turuncu yanakları ve ıslıklarıyla bilinirler; dünyada en çok sevilen ev kuşlarından biridirler. Doğadaki "
                           "sultan papağanları gridir; lutino, alacalı ve inci renkleri insanların yetiştirdiği renk türleridir."]),
                   ],
                   faq=[("iPhone'da sultan papağanlı bir oyun var mı?",
                         "Evet. Birbdoku, iki karakteri sultan papağanı olan (lutino Pika ve gri Çiko) iPhone ve iPad için rahat bir mantık bulmacası."),
                        ("Bulmaca oynamayan kuş severler için uygun mu?",
                         "İlk bölümler çok küçük (4×4) ve kısa bir öğretici kuralları gösterir; oynadıkça öğrenirsin. İpuçları her adımı anlatır."),
                        ("Ücretsiz mi?",
                         "Birbdoku ücretsiz indirilir ve oynanır, reklam gösterir. İsteğe bağlı satın almalar reklamı kaldırır ya da yardımcı ekler.")]),
    }),
    dict(app="birbdoku", key="birdgames", img="play", langs={
        "en": dict(path="/birbdoku/bird-games-iphone/",
                   title="Bird Games for iPhone: 5 Picks for Bird Lovers",
                   desc="Five bird games and apps for iPhone and iPad, from a cozy cockatiel puzzle to a bird board game and a real bird identifier, with what each one is like.",
                   intro=["If you love birds, your phone can be a small aviary. These five are very different from each other: a calm "
                          "logic puzzle, a strategy board game, an action classic, a sorting puzzle genre and an app for real birds outside."],
                   items=["Birbdoku", "Wingspan", "Angry Birds 2", "Bird sort puzzles", "Merlin Bird ID"],
                   sections=[
                       ("The list", {"list": [
                           "Birbdoku (HY Apps): a cozy logic puzzle with two cockatiels, Pika and Chiko. Place one bird in every row, column and color, birds never touch. Daily puzzle, streak garden, yearly and all-time rankings.",
                           "Wingspan: the digital version of the bird-themed board game designed by Elizabeth Hargrave. Collect birds into your wildlife preserve; hundreds of real species with facts.",
                           "Angry Birds 2 (Rovio): fling birds at towers of pigs. The well-known action series, fast and loud rather than calm.",
                           "Bird sort puzzles: a whole genre of color-sorting games where you move birds between branches until each branch holds one color.",
                           "Merlin Bird ID (Cornell Lab of Ornithology): not a game, but a free app that identifies real birds from a photo or their song."]}),
                       ("Which one to pick", [
                           "For a quiet few minutes with a cute bird theme, pick a puzzle like Birbdoku. For a long strategy session, Wingspan. "
                           "For real birds in your garden, Merlin."]),
                   ],
                   faq=[("What is a cozy bird game for iPhone?",
                         "Birbdoku is a cozy logic puzzle starring two cockatiels; there are no timers on levels and every puzzle can be solved by logic alone."),
                        ("Is there a bird game for adults that trains the brain?",
                         "Birbdoku's puzzles are Queens-style logic grids from 4×4 to 10×10, a short daily brain workout with a bird theme.")]),
        "tr": dict(path="/birbdoku/tr/kus-oyunlari/",
                   title="Kuş Oyunları: Kuş Severler için iPhone'da 5 Seçim",
                   desc="iPhone ve iPad için beş kuş oyunu ve uygulaması: rahat bir sultan papağanı bulmacasından kuşlu bir kutu oyununa ve gerçek kuşları tanıyan bir uygulamaya; her birinin nasıl olduğu.",
                   intro=["Kuşları seviyorsan telefonun küçük bir kuşhane olabilir. Bu beşi birbirinden çok farklı: sakin bir mantık "
                          "bulmacası, bir strateji kutu oyunu, hareketli bir klasik, bir sıralama bulmacası türü ve dışarıdaki gerçek kuşlar için bir uygulama."],
                   items=["Birbdoku", "Wingspan", "Angry Birds 2", "Kuş sıralama bulmacaları", "Merlin Bird ID"],
                   sections=[
                       ("Liste", {"list": [
                           "Birbdoku (HY Apps): iki sultan papağanı Pika ve Çiko ile rahat bir mantık bulmacası. Her satıra, sütuna ve renge bir kuş koy, kuşlar birbirine değmez. Günlük bulmaca, seri bahçesi, yıllık ve tüm zamanlar sıralaması.",
                           "Wingspan: Elizabeth Hargrave'in tasarladığı kuş temalı kutu oyununun dijital hali. Kuşları kendi doğa koruma alanına toplarsın; yüzlerce gerçek tür ve bilgileri.",
                           "Angry Birds 2 (Rovio): kuşları domuzların kulelerine fırlat. Bilinen aksiyon serisi; sakin değil, hızlı ve gürültülü.",
                           "Kuş sıralama bulmacaları: her dalda tek renk kalana kadar kuşları dallar arasında taşıdığın koca bir renk sıralama oyunu türü.",
                           "Merlin Bird ID (Cornell Ornitoloji Laboratuvarı): oyun değil, gerçek kuşları fotoğrafından ya da sesinden tanıyan ücretsiz bir uygulama."]}),
                       ("Hangisini seçmeli", [
                           "Sevimli kuşlarla sakin birkaç dakika için Birbdoku gibi bir bulmaca. Uzun bir strateji oturumu için Wingspan. "
                           "Bahçendeki gerçek kuşlar için Merlin."]),
                   ],
                   faq=[("iPhone'da rahatlatıcı bir kuş oyunu hangisi?",
                         "Birbdoku, iki sultan papağanının oynadığı rahat bir mantık bulmacası; bölümlerde süre yok ve her bulmaca yalnız mantıkla çözülür."),
                        ("Yetişkinler için zeka geliştiren bir kuş oyunu var mı?",
                         "Birbdoku'nun bulmacaları 4×4'ten 10×10'a Queens tarzı mantık tahtaları; kuş temalı kısa bir günlük zihin egzersizi.")]),
    }),
    dict(app="birbdoku", key="brain", img="big", langs={
        "en": dict(path="/birbdoku/daily-brain-teaser/",
                   title="A Daily Brain Teaser: The 5-Minute Logic Puzzle Habit",
                   desc="Why a short daily logic puzzle is a good brain teaser habit, how Queens-style puzzles work your reasoning, and how to build the habit with a streak.",
                   intro=["A good brain teaser is short, fair and has one clear answer you can reach by thinking, not by luck. Queens-style "
                          "logic puzzles fit that well: a small board takes a few minutes, a big one a bit longer, and you never need to guess."],
                   items=[],
                   sections=[
                       ("What a logic puzzle trains", {"list": [
                           "Holding several rules in mind at once (rows, columns, colors, no touching).",
                           "Ruling things out: most progress comes from marking where a bird cannot go.",
                           "Spotting patterns, like a color squeezed into one row, and reusing them on the next board.",
                           "Patience: when you get stuck, a fresh look usually finds the next step."]}),
                       ("Making it a habit", [
                           "Tie it to something you already do, like your morning coffee, and keep it small: one level or the daily puzzle. "
                           "Birbdoku counts a streak for every day you clear any level and grows Pika and Chiko's garden with it, and a "
                           "water bottle saves a day you miss."]),
                   ],
                   faq=[("How long does one puzzle take?",
                         "In Birbdoku the first boards (4×4 to 6×6) take a minute or two; 9×9 and 10×10 boards take a few minutes. The daily is a medium board."),
                        ("Do I need to be good at maths?",
                         "No. There are no numbers to add: Queens-style puzzles are about rows, columns and colors.")]),
        "tr": dict(path="/birbdoku/tr/zeka-oyunu/",
                   title="Zeka Oyunu: Her Gün 5 Dakikalık Mantık Bulmacası Alışkanlığı",
                   desc="Kısa bir günlük mantık bulmacası neden iyi bir zeka oyunu alışkanlığıdır, Queens tarzı bulmacalar akıl yürütmeyi nasıl çalıştırır ve seriyle bu alışkanlık nasıl kurulur.",
                   intro=["İyi bir zeka oyunu kısa ve adildir; şansla değil düşünerek ulaşılan tek bir net cevabı vardır. Queens tarzı mantık "
                          "bulmacaları buna çok uyar: küçük bir tahta birkaç dakika, büyük biri biraz daha sürer ve hiç tahmin gerekmez."],
                   items=[],
                   sections=[
                       ("Mantık bulmacası neyi çalıştırır", {"list": [
                           "Aynı anda birkaç kuralı akılda tutmayı (satırlar, sütunlar, renkler, değmeme).",
                           "Elemeyi: ilerlemenin çoğu kuşun nereye gelemeyeceğini işaretlemekten gelir.",
                           "Örüntü görmeyi (tek satıra sıkışmış bir renk gibi) ve bunu sonraki tahtada yeniden kullanmayı.",
                           "Sabrı: takılınca taze bir bakış genelde sonraki adımı bulur."]}),
                       ("Alışkanlık haline getirmek", [
                           "Zaten yaptığın bir şeye bağla (sabah kahvesi gibi) ve küçük tut: bir bölüm ya da günlük bulmaca. Birbdoku herhangi "
                           "bir bölüm geçtiğin her günü seriye sayar, Pika ile Çiko'nun bahçesi seriyle büyür; suluk kaçırdığın bir günü kurtarır."]),
                   ],
                   faq=[("Bir bulmaca ne kadar sürer?",
                         "Birbdoku'da ilk tahtalar (4×4–6×6) bir iki dakika, 9×9 ve 10×10 tahtalar birkaç dakika sürer. Günlük bulmaca orta zorlukta."),
                        ("Matematikte iyi olmam gerekir mi?",
                         "Hayır. Toplanacak sayı yok: Queens tarzı bulmacalar satır, sütun ve renklerle ilgilidir.")]),
    }),
]
EXTRA += BIRB_NEW

# Birbdoku pages added 2026-11-28 for "best Queens app" and FAQ questions asked to AI assistants. The comparison names other
# apps only by kind (no ratings, prices or claims we cannot check); LinkedIn Queens is described with well-known facts only.
# Prices and ad frequency are never written (they change by country and over time).
BIRB_MORE = [
    dict(app="birbdoku", key="best", img="big", langs={
        "en": dict(path="/birbdoku/best-queens-puzzle-apps-iphone/",
                   title="Best Queens Puzzle Apps for iPhone: How to Choose (and 5 Ways to Play)",
                   desc="Looking for a Queens puzzle app? Queens (also called Star Battle) is on LinkedIn, in puzzle collections, in "
                        "many App Store apps and in the browser. Here is how they differ and a checklist for picking a good one: one "
                        "solution per board, hints that explain, a daily puzzle, offline play and fair ads.",
                   intro=["Queens became famous as LinkedIn's daily game, but the puzzle itself is older: puzzle fans know it as Star "
                          "Battle. Put one queen (or star, or bird) in every row, every column and every colored region, and never let "
                          "two touch, not even diagonally. Because the rules are simple, there are now dozens of apps. They are not all "
                          "equal, and the differences only show after a few days of play."],
                   items=["LinkedIn Queens", "Star Battle puzzle collections", "Queens apps on the App Store",
                          "Birbdoku", "Queens in the browser"],
                   sections=[
                       ("What makes a good Queens app", {"list": [
                           "Exactly one solution on every board, reachable by logic alone. Boards with several answers force a guess at the end.",
                           "Hints that explain the next step (\"this row only fits in the green region\"), not just a cell that lights up.",
                           "A range of sizes: small boards to learn, 9×9 and 10×10 when the basic tricks get easy.",
                           "A daily puzzle, the same for everyone, if you like a short morning habit.",
                           "Offline play, so it works on the subway or a plane.",
                           "Fair ads: none in the middle of a board, and a way to remove them.",
                           "Fast marking: tap for an X, drag to mark a whole row, a quick undo."]}),
                       ("1. LinkedIn Queens: the original daily board", [
                           "One new Queens puzzle a day inside the LinkedIn app and website, with a streak and a ranking among your "
                           "connections. It needs a LinkedIn account, and when today's board is done there is nothing more to play until "
                           "tomorrow. That is exactly why many players look for a second source of boards."]),
                       ("2. Star Battle collections: the classic, for experts", [
                           "Puzzle publishers have printed Star Battle for years, often with bigger grids and two stars per row, column and "
                           "region. These collections are a great next step once one-star boards feel easy, but they rarely add hints that "
                           "teach, and the look is usually plain."]),
                       ("3. Queens apps on the App Store", [
                           "Search the App Store for Queens or Star Battle and you will find many apps, some with themes like cats, dogs or "
                           "jewels. Before you settle on one, play five or six boards and check the list above: does every board have one "
                           "solution, do hints explain anything, and when do the ads appear? Reading recent reviews about ads helps too."]),
                       ("4. Birbdoku: Queens with two cockatiels and hints that teach", [
                           "Birbdoku is our game, so read this part with that in mind. It plays the Queens rules with birds instead of "
                           "crowns on iPhone and iPad: one bird in every row, column and color, birds never touch. Tap once for an X, twice "
                           "for a bird, drag to mark many cells.",
                           "Every board has exactly one solution. The level path starts at 4×4 and grows to 10×10, with hide-and-seek "
                           "levels (some colors hidden, still solvable without guessing) and Bird Duo, two birds per line, from level 50. "
                           "Hints name the technique and explain the next step. There is a daily puzzle at 07:00 UTC with a monthly "
                           "calendar, a streak garden where the two cockatiels walk and nap, and this year's and all-time rankings for every player.",
                           "Puzzles play offline. It is free to play with ads: none on the first levels, never in the middle of a board, "
                           "and a purchase removes them."]),
                       ("5. Queens in the browser, no download", [
                           "If you only want one more board today, you can play the same daily puzzle as in Birbdoku on this site, free and "
                           "with no account. It works on a phone or a computer."]),
                       ("Which one should you pick?", {"list": [
                           "Want one board a day with your colleagues: LinkedIn Queens.",
                           "Want hard, big grids with two stars per line: a Star Battle collection.",
                           "Want a long level path, hints that teach and a cute theme: Birbdoku.",
                           "Want a quick extra board without installing anything: the browser daily."]}),
                   ],
                   faq=[("What is the best app for Queens puzzles on iPhone?",
                         "It depends on what you want. LinkedIn Queens gives one daily board inside LinkedIn. For more boards, choose an app whose puzzles each have exactly one solution, whose hints explain the logic and whose ads do not interrupt a board. Birbdoku is one such app, with a level path from 4×4 to 10×10, a daily puzzle and two cockatiels."),
                        ("Is Queens the same as Star Battle?",
                         "Yes. Queens uses the Star Battle rules with one piece per row, column and region. Classic Star Battle puzzles often use bigger grids with two stars per line, like Birbdoku's Bird Duo mode."),
                        ("Can I play Queens without a LinkedIn account?",
                         "Yes. Queens-style apps such as Birbdoku need no account, and the daily Queens puzzle on hyapps.app plays in the browser for free."),
                        ("Is there a Queens app with hints?",
                         "Birbdoku's hints name the technique and explain why the next cell must be an X or a bird, instead of only showing the answer."),
                        ("Are there Queens apps that work offline?",
                         "Yes. Birbdoku's puzzles play offline; only the rankings, friends and Game Center need the internet.")]),
        "tr": dict(path="/birbdoku/tr/en-iyi-queens-bulmaca-uygulamalari/",
                   title="iPhone İçin En İyi Queens Bulmaca Uygulamaları: Nasıl Seçilir? (5 Oynama Yolu)",
                   desc="Queens bulmaca uygulaması mı arıyorsun? Queens (Star Battle olarak da bilinir) LinkedIn'de, bulmaca "
                        "derlemelerinde, App Store'daki birçok uygulamada ve tarayıcıda var. Farkları ve iyi bir uygulama seçmek için "
                        "kontrol listesi: tahta başına tek çözüm, açıklayan ipuçları, günlük bulmaca, internetsiz oyun ve adil reklam.",
                   intro=["Queens, LinkedIn'in günlük oyunu olarak ünlendi ama bulmacanın kendisi daha eski: bulmaca meraklıları onu Star "
                          "Battle diye bilir. Her satıra, her sütuna ve her renkli bölgeye bir vezir (ya da yıldız, ya da kuş) koy; ikisi "
                          "çaprazdan bile birbirine değmesin. Kurallar basit olduğu için artık onlarca uygulama var. Hepsi aynı değil ve "
                          "farklar ancak birkaç gün oynayınca ortaya çıkıyor."],
                   items=["LinkedIn Queens", "Star Battle bulmaca derlemeleri", "App Store'daki Queens uygulamaları",
                          "Birbdoku", "Tarayıcıda Queens"],
                   sections=[
                       ("İyi bir Queens uygulamasında ne olmalı?", {"list": [
                           "Her tahtada tam bir çözüm, yalnız mantıkla bulunabilen. Birden çok cevabı olan tahtalar sonda tahmin ettirir.",
                           "Sonraki adımı açıklayan ipuçları (\"bu satır yalnız yeşil bölgeye sığar\"), yalnız yanan bir kare değil.",
                           "Farklı boylar: öğrenmek için küçük tahtalar, temel taktikler kolaylaşınca 9×9 ve 10×10.",
                           "Kısa bir sabah alışkanlığı seviyorsan herkese aynı günlük bulmaca.",
                           "İnternetsiz oyun; metroda ya da uçakta da çalışsın.",
                           "Adil reklam: tahtanın ortasında reklam yok ve kaldırmanın bir yolu var.",
                           "Hızlı işaretleme: dokununca X, sürükleyince bütün satıra X, kolay geri alma."]}),
                       ("1. LinkedIn Queens: asıl günlük tahta", [
                           "LinkedIn uygulamasında ve sitesinde her gün yeni bir Queens bulmacası; seri ve bağlantıların arasında sıralama. "
                           "LinkedIn hesabı ister ve bugünün tahtası bitince yarına kadar oynayacak başka tahta yoktur. Birçok oyuncunun "
                           "ikinci bir tahta kaynağı araması da bu yüzden."]),
                       ("2. Star Battle derlemeleri: klasik, uzmanlar için", [
                           "Bulmaca yayıncıları Star Battle'ı yıllardır basıyor; çoğu zaman daha büyük tahtalar ve her satır, sütun ve "
                           "bölgede iki yıldızla. Tek yıldızlı tahtalar kolay gelmeye başlayınca harika bir sonraki adım; ama öğreten "
                           "ipuçları nadirdir ve görünüm genelde sadedir."]),
                       ("3. App Store'daki Queens uygulamaları", [
                           "App Store'da Queens ya da Star Battle diye arayınca birçok uygulama çıkar; bazılarında kedi, köpek ya da mücevher "
                           "teması var. Birine karar vermeden beş altı tahta oyna ve yukarıdaki listeye bak: her tahtanın tek çözümü var mı, "
                           "ipuçları bir şey açıklıyor mu, reklamlar ne zaman çıkıyor? Reklamlarla ilgili son yorumları okumak da işe yarar."]),
                       ("4. Birbdoku: iki sultan papağanıyla, öğreten ipuçlarıyla Queens", [
                           "Birbdoku bizim oyunumuz; bu bölümü bunu bilerek oku. iPhone ve iPad'de Queens kurallarını taç yerine kuşlarla "
                           "oynatır: her satıra, sütuna ve renge bir kuş, kuşlar birbirine değmez. Bir dokunuş X, iki dokunuş kuş, "
                           "sürükleyince birçok kareye X.",
                           "Her tahtanın tam bir çözümü var. Seviye yolu 4×4'ten başlar, 10×10'a büyür; yolda saklambaç seviyeleri (bazı "
                           "renkler gizli, yine de tahminsiz çözülür) ve 50. seviyeden itibaren hat başına iki kuşlu Kuş İkilisi var. "
                           "İpuçları tekniğin adını söyler ve sonraki adımı açıklar. Her gün 07:00 UTC'de (TR 10:00) aylık takvimli günlük "
                           "bulmaca, iki sultan papağanının gezip uyukladığı bir seri bahçesi ve herkese açık bu yıl ve tüm zamanlar sıralaması var.",
                           "Bulmacalar internetsiz oynanır. Reklamlı ve ücretsiz oynanır: ilk bölümlerde reklam yok, tahtanın ortasında hiç "
                           "çıkmaz ve bir satın alma reklamları kaldırır."]),
                       ("5. Tarayıcıda Queens, indirmeden", [
                           "Bugün yalnız bir tahta daha istiyorsan Birbdoku'daki günlük bulmacanın aynısını bu sitede ücretsiz ve hesapsız "
                           "çözebilirsin. Telefonda da bilgisayarda da çalışır."]),
                       ("Hangisini seçmeli?", {"list": [
                           "İş arkadaşlarınla günde bir tahta istiyorsan: LinkedIn Queens.",
                           "Hat başına iki yıldızlı büyük, zor tahtalar istiyorsan: bir Star Battle derlemesi.",
                           "Uzun bir seviye yolu, öğreten ipuçları ve sevimli bir tema istiyorsan: Birbdoku.",
                           "Hiçbir şey kurmadan bir tahta daha istiyorsan: tarayıcıdaki günlük bulmaca."]}),
                   ],
                   faq=[("iPhone'da en iyi Queens bulmaca uygulaması hangisi?",
                         "Ne istediğine bağlı. LinkedIn Queens LinkedIn içinde günde bir tahta verir. Daha fazla tahta için her bulmacasının tek çözümü olan, ipuçları mantığı açıklayan ve reklamları tahtayı bölmeyen bir uygulama seç. Birbdoku böyle bir uygulama: 4×4'ten 10×10'a seviye yolu, günlük bulmaca ve iki sultan papağanı."),
                        ("Queens ile Star Battle aynı şey mi?",
                         "Evet. Queens, satır, sütun ve bölge başına bir taşla Star Battle kurallarını kullanır. Klasik Star Battle bulmacaları çoğu zaman hat başına iki yıldızlı büyük tahtalar kullanır; Birbdoku'nun Kuş İkilisi modu gibi."),
                        ("LinkedIn hesabı olmadan Queens oynanır mı?",
                         "Evet. Birbdoku gibi Queens tarzı uygulamalar hesap istemez; hyapps.app'teki günlük Queens bulmacası da tarayıcıda ücretsiz oynanır."),
                        ("İpuçlu bir Queens uygulaması var mı?",
                         "Birbdoku'nun ipuçları tekniğin adını söyler ve sonraki karenin neden X ya da kuş olması gerektiğini açıklar; yalnız cevabı göstermez."),
                        ("İnternetsiz çalışan Queens uygulaması var mı?",
                         "Evet. Birbdoku'nun bulmacaları internetsiz oynanır; yalnız sıralamalar, arkadaşlar ve Game Center internet ister.")]),
    }),
    dict(app="birbdoku", key="faq", img="play", langs={
        "en": dict(path="/birbdoku/faq/",
                   title="Birbdoku FAQ: Price, Ads, iPad, Offline, Daily Puzzle, Streaks and Languages",
                   desc="Birbdoku is a cozy Queens-style logic puzzle for iPhone and iPad with two cockatiels. It is free to play with "
                        "ads, every level can be played without paying, puzzles work offline and progress moves to a new device through "
                        "your own iCloud. Short answers to the questions players ask most.",
                   intro=["Short, plain answers to the questions people ask most about Birbdoku before and after they install it. If "
                          "yours is not here, write to hyapps@outlook.com: a real person (the developer) answers."],
                   sections=[
                       ("Birbdoku at a glance", {"list": [
                           "Genre: cozy logic puzzle with the Queens (Star Battle) rules; one bird in every row, column and color, birds never touch.",
                           "Characters: two cockatiels, Pika (lutino, pink bow) and Chiko (grey).",
                           "Devices: iPhone and iPad with iOS 17 or later. Rated 4+.",
                           "Offline: puzzles yes; the season ranking, friends and Game Center use the internet.",
                           "Modes: a level path from 4×4 to 10×10, hide-and-seek levels, Bird Duo (two birds per line, from level 50), a daily puzzle with a monthly calendar.",
                           "Extras: a streak garden, this year's and all-time rankings for every player, friends with a player code, Game Center, iCloud saves.",
                           "Languages: 23, English, Turkish, German, French, Spanish, Italian, Portuguese (Brazil), Dutch, Swedish, Danish, Norwegian, Finnish, Polish, Russian, Japanese, Korean, Chinese (Simplified and Traditional), Indonesian, Thai, Vietnamese, Arabic and Hebrew.",
                           "Made by: HY Apps, an independent one-person studio."]}),
                   ],
                   faq=[("Is Birbdoku free?",
                         "Yes. It is free to download and every level, the daily puzzle and the streak garden can be played without paying. It shows ads, and optional in-app purchases remove them or add helpers."),
                        ("How much do purchases cost?",
                         "The price for your country is shown on the App Store page and on every button in the in-game shop. Prices differ by country, so this page does not list them."),
                        ("When does Birbdoku show ads?",
                         "The first levels have no ads. Later a small banner appears, and full-screen ads come only between levels, never in the middle of a board. Rewarded videos are always your choice: watch one to refill a helper or your lives."),
                        ("How do I remove ads?",
                         "Buy Remove ads (for one week or for good) or the Special Offer in the shop. Permanent items come back on a new device with Restore purchases."),
                        ("How do I play?",
                         "Tap a cell once for an X, twice for a bird. Every row, every column and every color needs exactly one bird, and birds may not touch, not even diagonally. Drag across the board to put an X on many cells."),
                        ("Do I ever have to guess?",
                         "No. Every board has exactly one solution that can be found by logic alone, including hide-and-seek levels where some colors are hidden."),
                        ("What are the helpers?",
                         "Hints explain the next logical step and name the technique. Binoculars show where one bird goes. Auto X puts the X marks around every bird for you. Revives let you carry on after losing your lives."),
                        ("What happens when I place a wrong bird?",
                         "You lose one of your three lives (feathers). When all three are gone, start the level again or use a revive to carry on."),
                        ("When does the daily puzzle come out?",
                         "Every day at 07:00 UTC, the same board for everyone. The calendar lets you play earlier days of the month, and each month a picture puzzle fills in as you solve. Today's board can also be played in the browser on hyapps.app."),
                        ("How does the streak garden work?",
                         "Clear any level on a day and Pika and Chiko's millet grows a little. Gifts arrive on day 3, 5 and 7. A water bottle saves a missed day so the streak goes on."),
                        ("How does the ranking work?",
                         "From level 11, every level you clear adds the feathers you kept (up to 3). Everyone who plays is in this year's ranking, which starts again on 1 January, and in the all-time list. No iCloud account needed."),
                        ("Does it work without internet?",
                         "Yes for the puzzles. The season ranking, friends and Game Center update when you are online."),
                        ("Does it work on iPad?",
                         "Yes. Birbdoku runs on iPhone and iPad with iOS 17 or later, and purchases work on both with the same Apple Account."),
                        ("Will my progress move to a new phone?",
                         "Yes. With Save progress (iCloud) on, your progress follows your Apple Account to a new iPhone or iPad."),
                        ("Is there a winter event?",
                         "Yes. The Winter Garden runs from 15 December to 5 January: 20 snowy boards, a snowy look on the home screen and a snowman for the garden when you finish."),
                        ("Is Birbdoku like LinkedIn Queens?",
                         "It uses the same rules (also known as Star Battle) with birds instead of crowns, plus a level path, a daily puzzle and hints that explain the logic. It is not affiliated with LinkedIn."),
                        ("Is it suitable for children?",
                         "Birbdoku is rated 4+ and has no chat. Ads are filtered by content rating, and purchases go through the App Store, so Ask to Buy and Screen Time limits apply. Player names in the season are filtered and can be reported."),
                        ("How can I contact you?",
                         "Write to hyapps@outlook.com. The developer reads and answers every message.")]),
        "tr": dict(path="/birbdoku/tr/sss/",
                   title="Birbdoku SSS: Fiyat, Reklam, iPad, İnternetsiz Oyun, Günlük Bulmaca, Seri ve Diller",
                   desc="Birbdoku, iki sultan papağanıyla iPhone ve iPad için rahat, Queens tarzı bir mantık bulmacası. Reklamlı ve "
                        "ücretsiz oynanır, her bölüm ödeme yapmadan oynanır, bulmacalar internetsiz çalışır ve ilerleme kendi iCloud'un "
                        "üzerinden yeni cihaza geçer. En çok sorulan sorulara kısa cevaplar.",
                   intro=["Birbdoku'yu indirmeden önce ve sonra en çok sorulan sorulara kısa ve açık cevaplar. Sorunun cevabı burada "
                          "yoksa hyapps@outlook.com adresine yaz: gerçek bir kişi (geliştirici) cevap verir."],
                   sections=[
                       ("Bir bakışta Birbdoku", {"list": [
                           "Tür: Queens (Star Battle) kurallarıyla rahat bir mantık bulmacası; her satıra, sütuna ve renge bir kuş, kuşlar birbirine değmez.",
                           "Karakterler: iki sultan papağanı, Pika (lutino, pembe fiyonk) ve Çiko (gri).",
                           "Cihazlar: iOS 17 ve sonrası iPhone ve iPad. 4+ yaş.",
                           "İnternet: bulmacalar için gerekmez; sezon sıralaması, arkadaşlar ve Game Center internet kullanır.",
                           "Modlar: 4×4'ten 10×10'a seviye yolu, saklambaç seviyeleri, Kuş İkilisi (hat başına iki kuş, 50. seviyeden), aylık takvimli günlük bulmaca.",
                           "Ek olarak: seri bahçesi, herkese açık bu yıl ve tüm zamanlar sıralaması, oyuncu koduyla arkadaşlar, Game Center, iCloud kaydı.",
                           "Diller: 23 dil, Türkçe, İngilizce, Almanca, Fransızca, İspanyolca, İtalyanca, Portekizce (Brezilya), Felemenkçe, İsveççe, Danca, Norveççe, Fince, Lehçe, Rusça, Japonca, Korece, Çince (Basitleştirilmiş ve Geleneksel), Endonezce, Tayca, Vietnamca, Arapça ve İbranice.",
                           "Yapan: HY Apps, tek kişilik bağımsız bir stüdyo."]}),
                   ],
                   faq=[("Birbdoku ücretsiz mi?",
                         "Evet. Ücretsiz indirilir; her bölüm, günlük bulmaca ve seri bahçesi ödeme yapmadan oynanır. Reklam gösterir; isteğe bağlı satın almalar reklamları kaldırır ya da yardımcı ekler."),
                        ("Satın almalar ne kadar?",
                         "Ülkene göre fiyat App Store sayfasında ve oyun içi mağazadaki her düğmede yazar. Fiyatlar ülkeye göre değiştiği için bu sayfada yazmıyoruz."),
                        ("Birbdoku ne zaman reklam gösterir?",
                         "İlk bölümlerde reklam yok. Sonra küçük bir banner çıkar; tam ekran reklamlar yalnız bölüm aralarında gelir, tahtanın ortasında hiç çıkmaz. Ödüllü videolar her zaman senin seçimin: bir yardımcıyı ya da canlarını doldurmak için izlersin."),
                        ("Reklamları nasıl kaldırırım?",
                         "Mağazadan Reklamları kaldır'ı (bir haftalık ya da kalıcı) veya Özel Teklif'i al. Kalıcı ürünler yeni cihazda Satın alımları geri yükle ile geri gelir."),
                        ("Nasıl oynanır?",
                         "Bir kareye bir kez dokununca X, iki kez dokununca kuş konur. Her satırda, her sütunda ve her renkte tam bir kuş olmalı; kuşlar çaprazdan bile birbirine değemez. Birçok kareye X koymak için parmağını sürükle."),
                        ("Hiç tahmin etmem gerekir mi?",
                         "Hayır. Her tahtanın yalnız mantıkla bulunabilen tam bir çözümü var; bazı renklerin gizli olduğu saklambaç seviyeleri de dahil."),
                        ("Yardımcılar ne işe yarar?",
                         "İpucu sonraki mantık adımını açıklar ve tekniğin adını söyler. Dürbün bir kuşun nereye gideceğini gösterir. Otomatik X her kuşun çevresine X'leri senin yerine koyar. Canlandırma canların bitince devam etmeni sağlar."),
                        ("Yanlış kuş koyarsam ne olur?",
                         "Üç canından (tüy) birini kaybedersin. Üçü de giderse bölüme baştan başla ya da canlandırmayla devam et."),
                        ("Günlük bulmaca ne zaman gelir?",
                         "Her gün 07:00 UTC'de (Türkiye saatiyle 10:00), herkese aynı tahta. Takvimden ayın önceki günlerini de oynayabilirsin; her ay çözdükçe tamamlanan bir resimli yapboz var. Bugünün tahtası hyapps.app'te tarayıcıda da çözülür."),
                        ("Seri bahçesi nasıl işler?",
                         "Bir gün herhangi bir bölümü geçince Pika ile Çiko'nun darısı biraz büyür. 3., 5. ve 7. günde hediye gelir. Suluk kaçırılan bir günü kurtarır, seri devam eder."),
                        ("Sıralama nasıl işler?",
                         "11. seviyeden sonra geçtiğin her bölüm koruduğun tüyleri (en fazla 3) ekler. Oynayan herkes 1 Ocak'ta yeniden başlayan bu yılın sıralamasında ve tüm zamanlar listesindedir. iCloud hesabı gerekmez."),
                        ("İnternetsiz çalışır mı?",
                         "Bulmacalar için evet. Sezon sıralaması, arkadaşlar ve Game Center çevrimiçi olunca güncellenir."),
                        ("iPad'de çalışır mı?",
                         "Evet. Birbdoku iOS 17 ve sonrası iPhone ve iPad'de çalışır; satın almalar aynı Apple Hesabı ile ikisinde de geçerlidir."),
                        ("İlerlemem yeni telefonuma geçer mi?",
                         "Evet. İlerlemeyi kaydet (iCloud) açıksa ilerlemen Apple Hesabınla yeni iPhone ya da iPad'ine gelir."),
                        ("Kış etkinliği var mı?",
                         "Evet. Kış Bahçesi 15 Aralık – 5 Ocak arası açık: 20 karlı tahta, ana sayfada kış görünümü ve bitirince bahçe için bir kardan adam."),
                        ("LinkedIn Queens gibi mi?",
                         "Aynı kuralları (Star Battle olarak da bilinir) taç yerine kuşlarla kullanır; seviye yolu, günlük bulmaca ve mantığı açıklayan ipuçları ekler. LinkedIn ile bağlantısı yoktur."),
                        ("Çocuklar için uygun mu?",
                         "Birbdoku 4+ yaş derecelendirmeli ve sohbet içermez. Reklamlar içerik derecesine göre süzülür; satın almalar App Store üzerinden yapılır, Satın Alma İzni ve Ekran Süresi sınırları geçerlidir. Sezondaki oyuncu adları süzülür ve bildirilebilir."),
                        ("Size nasıl ulaşırım?",
                         "hyapps@outlook.com adresine yaz. Geliştirici her mesajı okur ve cevaplar.")]),
    }),
]
EXTRA += BIRB_MORE

# ---------------------------------------------------------------- Piecefully guides (2026-11-30, sent to review)
PF_NEW = [
    dict(app="piecefully", key="faq", img="wonder", langs={
        "en": dict(path="/piecefully/faq/",
                   title="Piecefully FAQ: Price, Ads, Offline, iPad, Lives, Timer and Languages",
                   desc="Plain answers about Piecefully, a relaxing jigsaw puzzle game for iPhone and iPad with glass-like pieces: price, ads, offline play, lives and more.",
                   intro=["Piecefully is a calm jigsaw puzzle game for iPhone and iPad. Every picture breaks like glass into uneven "
                          "pieces, and you put it back together on a craft-album page. Here are short answers to the questions people "
                          "ask most. If yours is missing, write to hyapps@outlook.com: the developer answers every message."],
                   sections=[
                       ("Piecefully at a glance", {"list": [
                           "Genre: relaxing jigsaw puzzle game with shattered-glass pieces instead of square tabs.",
                           "Content: 200 realistic pictures of world wonders, landmarks, cozy streets and nature, in 8 chapters of 25.",
                           "Difficulty: 4 pieces at the start, up to 48 later, with new twists introduced one at a time.",
                           "Devices: iPhone and iPad, iOS 17 or later, played in portrait.",
                           "Offline: yes, the pictures are inside the app. Ads and Game Center need a connection.",
                           "Price model: free to play with ads; optional purchases remove ads or add coins.",
                           "Languages: 23, following your iPhone language.",
                           "Extras: boosters, daily gift, combos, gallery replays without a timer, Game Center leaderboards, iCloud backup."]}),
                   ],
                   faq=[("Is Piecefully free?",
                         "Yes. You can download it and play every level without paying. The game is supported by ads, and optional in-app purchases remove ads or add coins for boosters."),
                        ("What ads does it show?",
                         "A small banner below the board, an occasional full-screen ad between levels (never in the middle of a puzzle and not in the first levels) and optional rewarded videos that you choose to watch for extra time, a booster, lives or coins."),
                        ("How do I remove ads?",
                         "Buy Remove Ads (or the Starter Pack, which includes it) in the shop. It stops the banner and the between-level ads; rewarded videos stay available if you want their rewards. Restore Purchases brings it back on a new device."),
                        ("Does it work without internet?",
                         "Yes. All 200 pictures ship inside the app, so you can solve puzzles on a plane or underground. Ads, purchases and Game Center need a connection."),
                        ("How many puzzles are there?",
                         "200 levels in 8 chapters: Colorful Beginnings, Summer Holiday, Cities and Tales, Winter Tale, Wonders of the World, European Tour, Asia and Africa, and Americas and Oceania."),
                        ("How many pieces does a puzzle have?",
                         "The first puzzles have 4, 8, 12, 16 and 20 pieces, then the count grows slowly to 36 and later to 48. In the gallery you can replay any finished picture at 16, 30 or 48 pieces."),
                        ("Why do the pieces look like broken glass?",
                         "Each picture is cut into irregular, convex shards with slightly rough edges, like a pane of glass. A level always breaks the same way, so you can replay it, but no two levels share a shape."),
                        ("Is there a timer?",
                         "Yes, each level has a relaxed time limit that grows with the number of pieces and twists. Freeze Time stops the clock for 30 seconds. If time runs out you can continue with the full time again for coins or a rewarded video. Gallery replays have no timer."),
                        ("How do lives work?",
                         "You have 5 lives. A life is set aside when you make your first move; winning gives it back, and losing or quitting a started level costs it. One life refills every 20 minutes, and you can also buy 5 with coins."),
                        ("What do the boosters do?",
                         "Hint places one piece for you, Freeze Time stops the clock, and Preview shows the whole picture for a moment. You get some at the start and can buy more with coins earned by finishing levels."),
                        ("What are the twists?",
                         "As you progress, levels add hidden outlines (no lines on the board), turned pieces, frozen pieces that thaw when a neighbour is placed, locked pieces, black-and-white pieces and mystery pieces that show only their shape. Every tenth level is a harder one."),
                        ("Does it work on iPad?",
                         "Yes. Piecefully runs on iPhone and iPad with iOS 17 or later. The pictures are 1536 × 2048, so they stay sharp on the larger screen."),
                        ("Will my progress move to a new phone?",
                         "Yes. Finished levels, coins, boosters and statistics are backed up to your own iCloud and come back when you sign in with the same Apple Account."),
                        ("Which languages does it support?",
                         "23: English, Turkish, German, French, Spanish, Italian, Portuguese (Brazil), Dutch, Swedish, Danish, Norwegian, Finnish, Polish, Russian, Japanese, Korean, Chinese (Simplified and Traditional), Indonesian, Thai, Vietnamese, Arabic and Hebrew. Change it in iOS Settings → Piecefully → Language."),
                        ("Does it track me?",
                         "After your first finished puzzle the game shows Apple's tracking prompt once. If you say no, ads are simply less personalized and the game works the same. Anonymous statistics help improve the levels; they are not linked to you. The privacy policy explains everything."),
                        ("Is it suitable for children?",
                         "The pictures show places, animals and nature, with no violence and no chat. Ads are limited to content suitable for everyone, and purchases follow Ask to Buy and Screen Time. The game is not directed at children under 13."),
                        ("How do I contact you?",
                         "Write to hyapps@outlook.com. The developer reads and answers every message.")]),
        "tr": dict(path="/piecefully/tr/sss/",
                   title="Piecefully SSS: Fiyat, Reklam, İnternetsiz, iPad, Can, Süre ve Diller",
                   desc="Piecefully hakkında sade cevaplar: iPhone ve iPad için cam gibi kırılan parçalı rahatlatıcı yapboz. Fiyat, reklam, internetsiz oyun, canlar ve fazlası.",
                   intro=["Piecefully, iPhone ve iPad için sakin bir yapboz oyunu. Her resim cam gibi düzensiz parçalara kırılır, sen de "
                          "onu el işi bir albüm sayfasında yeniden birleştirirsin. En çok sorulan soruların kısa cevapları burada. "
                          "Seninki yoksa hyapps@outlook.com adresine yaz: geliştirici her mesaja cevap verir."],
                   sections=[
                       ("Bir bakışta Piecefully", {"list": [
                           "Tür: kare girintili parçalar yerine kırık cam parçalı, rahatlatıcı yapboz.",
                           "İçerik: dünya harikaları, ünlü yapılar, şirin sokaklar ve doğadan 200 gerçekçi resim; 25'erli 8 bölüm.",
                           "Zorluk: başta 4 parça, sonra 48'e kadar; yenilikler teker teker gelir.",
                           "Cihazlar: iPhone ve iPad, iOS 17 ve sonrası, dikey oynanır.",
                           "İnternetsiz: evet, resimler uygulamanın içinde. Reklamlar ve Game Center bağlantı ister.",
                           "Ücret modeli: reklamlı ücretsiz; isteğe bağlı satın almalar reklamı kaldırır ya da puan ekler.",
                           "Diller: 23, iPhone dilini izler.",
                           "Ekstralar: güçlendiriciler, günlük hediye, seriler, galeride süresiz tekrar, Game Center sıralamaları, iCloud yedeği."]}),
                   ],
                   faq=[("Piecefully ücretsiz mi?",
                         "Evet. İndirip her seviyeyi ödeme yapmadan oynayabilirsin. Oyun reklamlarla desteklenir; isteğe bağlı satın almalar reklamları kaldırır ya da güçlendiriciler için puan ekler."),
                        ("Hangi reklamlar çıkıyor?",
                         "Tahtanın altında küçük bir banner, seviyeler arasında ara sıra tam ekran reklam (asla yapbozun ortasında ve ilk seviyelerde değil) ve ek süre, güçlendirici, can ya da puan için izlemeyi seçtiğin ödüllü videolar."),
                        ("Reklamları nasıl kaldırırım?",
                         "Mağazadan Reklamları Kaldır'ı (ya da onu içeren Başlangıç Paketi'ni) al. Banner ve seviye arası reklamlar durur; ödüllü videolar ödül istersen yine kullanılabilir. Satın Alımları Geri Yükle yeni cihazda geri getirir."),
                        ("İnternetsiz oynanır mı?",
                         "Evet. 200 resmin hepsi uygulamayla gelir; uçakta ya da metroda yapboz çözebilirsin. Reklamlar, satın almalar ve Game Center bağlantı ister."),
                        ("Kaç yapboz var?",
                         "8 bölümde 200 seviye: Renkli Başlangıç, Yaz Tatili, Şehirler ve Masallar, Kış Masalı, Dünya Harikaları, Avrupa Turu, Asya ve Afrika, Amerika ve Okyanusya."),
                        ("Bir yapbozda kaç parça var?",
                         "İlk yapbozlar 4, 8, 12, 16 ve 20 parça; sonra sayı yavaşça 36'ya, daha sonra 48'e çıkar. Galeride biten her resmi 16, 30 ya da 48 parçayla yeniden çözebilirsin."),
                        ("Parçalar neden kırık cam gibi?",
                         "Her resim, cam bir levha gibi hafif pürüzlü kenarlı, düzensiz dışbükey parçalara kesilir. Bir seviye hep aynı şekilde kırılır, böylece tekrar oynayabilirsin; ama iki seviye aynı şekli paylaşmaz."),
                        ("Süre var mı?",
                         "Evet, her seviyenin parça sayısı ve zorluklarla büyüyen rahat bir süresi var. Süre Dondur saati 30 saniye durdurur. Süre biterse puanla ya da ödüllü videoyla tam süreyi yeniden alıp devam edebilirsin. Galerideki tekrarlarda süre yok."),
                        ("Canlar nasıl çalışır?",
                         "5 canın var. İlk hamleni yaptığında bir can ayrılır; kazanırsan geri gelir, kaybeder ya da başlamış seviyeden çıkarsan gider. Her 20 dakikada bir can dolar; puanla 5 can da alabilirsin."),
                        ("Güçlendiriciler ne işe yarar?",
                         "İpucu senin yerine bir parçayı yerleştirir, Süre Dondur saati durdurur, Önizleme bütün resmi bir an gösterir. Başta biraz verilir; seviye bitirerek kazandığın puanla daha fazlasını alırsın."),
                        ("Zorluklar neler?",
                         "İlerledikçe seviyelere gizli çizgiler (tahtada çizgi yok), dönmüş parçalar, komşusu gelince çözülen buzlu parçalar, kilitli parçalar, siyah-beyaz parçalar ve yalnız şekli görünen gizemli parçalar eklenir. Her onuncu seviye daha zordur."),
                        ("iPad'de çalışır mı?",
                         "Evet. Piecefully iOS 17 ve sonrası iPhone ve iPad'de çalışır. Resimler 1536 × 2048, büyük ekranda da net kalır."),
                        ("İlerlemem yeni telefona geçer mi?",
                         "Evet. Biten seviyeler, puanlar, güçlendiriciler ve istatistikler kendi iCloud'una yedeklenir; aynı Apple Hesabı ile giriş yapınca geri gelir."),
                        ("Hangi dilleri destekliyor?",
                         "23 dil: Türkçe, İngilizce, Almanca, Fransızca, İspanyolca, İtalyanca, Portekizce (Brezilya), Felemenkçe, İsveççe, Danca, Norveççe, Fince, Lehçe, Rusça, Japonca, Korece, Çince (Basitleştirilmiş ve Geleneksel), Endonezce, Tayca, Vietnamca, Arapça ve İbranice. iOS Ayarlar → Piecefully → Dil'den değiştirebilirsin."),
                        ("Beni izliyor mu?",
                         "İlk yapbozunu bitirince oyun Apple'ın izleme penceresini bir kez gösterir. Hayır dersen reklamlar yalnız daha az kişiselleşir, oyun aynı çalışır. Anonim istatistikler seviyeleri iyileştirmeye yarar; sana bağlanmaz. Gizlilik politikası her şeyi anlatır."),
                        ("Çocuklar için uygun mu?",
                         "Resimler yerleri, hayvanları ve doğayı gösterir; şiddet ve sohbet yok. Reklamlar herkese uygun içerikle sınırlıdır, satın almalar Satın Alma İzni ve Ekran Süresi'ne tabidir. Oyun 13 yaş altı çocuklara yönelik değildir."),
                        ("Size nasıl ulaşırım?",
                         "hyapps@outlook.com adresine yaz. Geliştirici her mesajı okur ve cevaplar.")]),
    }),
    dict(app="piecefully", key="glass", img="shards", langs={
        "en": dict(path="/piecefully/shattered-glass-jigsaw-puzzle/",
                   title="A Jigsaw Puzzle with Shattered-Glass Pieces: How Piecefully Plays",
                   desc="Piecefully breaks every picture like glass into uneven pieces. How a shattered-glass jigsaw plays, why it feels calm, and what changes as you go.",
                   intro=["A shattered-glass jigsaw replaces the classic square piece with tabs by irregular shards, like a picture "
                          "printed on glass and dropped. Piecefully is built around that idea: you drag shards from a tray onto a "
                          "craft-album page until the photo is whole again. It is calm, short per level and plays offline on iPhone and iPad."],
                   sections=[
                       ("How it plays", [
                           "Each level shows an empty frame and a tray of pieces below it. Drag a piece onto the board; when it is close "
                           "to its spot, a gentle magnet snaps it in with a soft click. Two correct neighbours placed side by side join "
                           "into a group, so you can build islands of the picture and move them together.",
                           "Because the shards are irregular, you read them differently from a classic jigsaw: you match colour, light "
                           "and the angle of an edge rather than looking for a tab that fits a blank."]),
                       ("Why it feels relaxing", [
                           "Levels are short, from 4 pieces at the start to 48 later, so one puzzle fits a coffee break. Soft music-box "
                           "music, quiet sounds and a finishing glow reward you without noise. Every finished picture waits in a gallery, "
                           "where you can solve it again without a timer."]),
                       ("What changes as you go", {"list": [
                           "Hidden outlines: the dashed lines on the board disappear and you place by the picture alone.",
                           "Turned pieces: some shards arrive rotated; tap to turn them.",
                           "Frozen pieces: blurred in place until a neighbour arrives, then they thaw.",
                           "Locked pieces: open after enough other pieces are placed.",
                           "Black-and-white pieces: no colour until they are home.",
                           "Mystery pieces: only the outline shows."]}),
                       ("The pictures", [
                           "200 realistic pictures in 8 chapters, from gardens, pets and summer beaches to snowy cabins, the Taj Mahal, "
                           "Machu Picchu, Santorini, the savanna and the northern lights. Each finished level lights up one shard of a big "
                           "chapter picture on the home screen, so the chapter itself becomes a glass mosaic."]),
                   ],
                   faq=[("Is a shattered-glass jigsaw harder than a classic one?",
                         "Not really. There are no edge pieces to sort first, but the shapes are bigger and fewer. Most players find it quicker to start and just as satisfying to finish."),
                        ("Can I play Piecefully offline?",
                         "Yes. The pictures are inside the app. Ads and Game Center need a connection.")]),
        "tr": dict(path="/piecefully/tr/kirik-cam-yapboz-oyunu/",
                   title="Cam Gibi Kırılan Parçalarla Yapboz: Piecefully Nasıl Oynanır?",
                   desc="Piecefully her resmi cam gibi düzensiz parçalara kırar. Kırık cam yapboz nasıl oynanır, neden rahatlatır, ilerledikçe ne değişir?",
                   intro=["Kırık cam yapboz, klasik girintili kare parçanın yerine düzensiz kırıklar koyar; sanki cama basılmış bir resim "
                          "yere düşmüş gibi. Piecefully bu fikir üstüne kurulu: parçaları tepsiden alıp el işi bir albüm sayfasına "
                          "sürüklersin, ta ki fotoğraf yeniden bütün olana dek. Sakin, seviye başına kısa, iPhone ve iPad'de internetsiz oynanır."],
                   sections=[
                       ("Nasıl oynanır?", [
                           "Her seviyede boş bir çerçeve ve altında bir parça tepsisi var. Bir parçayı tahtaya sürükle; yerine yaklaşınca "
                           "hafif bir mıknatıs onu yumuşak bir tıkla oturtur. Yan yana doğru konmuş iki komşu parça birleşip grup olur; "
                           "resmin adacıklarını kurup birlikte taşıyabilirsin.",
                           "Parçalar düzensiz olduğu için onları klasik yapbozdan farklı okursun: girintiye uyan çıkıntı aramak yerine renk, "
                           "ışık ve kenarın açısını eşleştirirsin."]),
                       ("Neden rahatlatıcı?", [
                           "Seviyeler kısa: başta 4, sonra 48 parçaya kadar; bir yapboz bir kahve molasına sığar. Yumuşak müzik kutusu "
                           "melodisi, sessiz efektler ve bitişteki parıltı gürültüsüz ödüllendirir. Biten her resim galeride bekler; "
                           "orada süresiz yeniden çözebilirsin."]),
                       ("İlerledikçe ne değişir?", {"list": [
                           "Gizli çizgiler: tahtadaki kesik çizgiler kalkar, yalnız resme bakarak yerleştirirsin.",
                           "Dönmüş parçalar: bazıları yan gelir; düzeltmek için dokun.",
                           "Buzlu parçalar: komşusu gelene kadar yerinde bulanık durur, sonra çözülür.",
                           "Kilitli parçalar: yeterince parça yerleşince açılır.",
                           "Siyah-beyaz parçalar: yerine oturana kadar renksiz.",
                           "Gizemli parçalar: yalnız şekli görünür."]}),
                       ("Resimler", [
                           "8 bölümde 200 gerçekçi resim: bahçeler, evcil hayvanlar ve yaz plajlarından karlı kulübelere, Tac Mahal'e, "
                           "Machu Picchu'ya, Santorini'ye, savana ve kuzey ışıklarına. Biten her seviye ana ekrandaki büyük bölüm resminin "
                           "bir parçasını aydınlatır; bölümün kendisi cam bir mozaiğe dönüşür."]),
                   ],
                   faq=[("Kırık cam yapboz klasik yapbozdan zor mu?",
                         "Pek değil. Önce ayıklanacak kenar parçaları yok, parçalar daha büyük ve daha az. Çoğu oyuncu başlamayı daha hızlı, bitirmeyi de aynı keyifli bulur."),
                        ("Piecefully internetsiz oynanır mı?",
                         "Evet. Resimler uygulamanın içinde. Reklamlar ve Game Center bağlantı ister.")]),
    }),
    dict(app="piecefully", key="best", img="photos", langs={
        "en": dict(path="/piecefully/best-jigsaw-puzzle-apps-iphone/",
                   title="Best Jigsaw Puzzle Apps for iPhone and iPad: How to Choose",
                   desc="How to pick a jigsaw puzzle app for iPhone: piece shapes, picture library, offline play, ads and price. Four well-known options compared honestly.",
                   intro=["Jigsaw apps look alike in screenshots but feel different once you play: some recreate cardboard pieces "
                          "with tabs and huge piece counts, others are short, guided levels. Here is what to check, then four well-known "
                          "options. One of them, Piecefully, is our own game; the others are described only with widely known facts."],
                   items=["Piecefully", "Magic Jigsaw Puzzles", "Jigsaw Puzzles by Easybrain", "Jigsawscapes"],
                   sections=[
                       ("What to check first", {"list": [
                           "Piece style: classic tabbed pieces, or something different such as shattered-glass shards.",
                           "Structure: a free library where you choose any picture and piece count, or a level path with chapters.",
                           "Session length: big puzzles of hundreds of pieces, or short levels for a coffee break.",
                           "Offline: are the pictures inside the app, or downloaded when you open them?",
                           "Ads and price: how often ads appear, whether they can be removed once, and whether there is a subscription.",
                           "iPad: a larger board matters for big puzzles."]}),
                       ("1. Piecefully (our game): shattered-glass levels", [
                           "200 realistic pictures in 8 chapters break like glass into 4 to 48 uneven pieces. A level path adds twists "
                           "slowly (hidden outlines, turned, frozen, locked, black-and-white and mystery pieces), and finished pictures "
                           "can be replayed without a timer. Plays offline on iPhone and iPad; free with ads, optional purchase removes them. "
                           "Best if you want short, calm levels and something that does not look like cardboard."]),
                       ("2. Magic Jigsaw Puzzles: a huge classic library", [
                           "One of the longest-running jigsaw apps, with a very large catalogue of pictures and packs, classic tabbed "
                           "pieces and adjustable piece counts up to very large puzzles. Free with purchases and an optional membership. "
                           "Best if you want the classic cardboard experience with endless choice."]),
                       ("3. Jigsaw Puzzles by Easybrain: simple and classic", [
                           "A clean classic jigsaw app from the makers of popular sudoku and nonogram games: pick a picture and a piece "
                           "count, drag pieces from a tray, daily pictures. Free with ads and optional purchases. Best if you want a "
                           "straightforward classic jigsaw."]),
                       ("4. Jigsawscapes: HD pictures and collections", [
                           "A classic jigsaw app focused on high-resolution photos and art in themed collections, with selectable "
                           "difficulty. Free with ads and optional purchases. Best if picture quality and variety matter most."]),
                       ("How to choose", {"list": [
                           "Want short levels, a story-like path and glass-like pieces: Piecefully.",
                           "Want the biggest classic library and very large puzzles: Magic Jigsaw Puzzles.",
                           "Want a simple classic jigsaw with daily pictures: Jigsaw Puzzles by Easybrain.",
                           "Want curated HD collections: Jigsawscapes."]}),
                   ],
                   faq=[("Which jigsaw puzzle apps work offline?",
                         "Piecefully keeps all its pictures in the app, so it plays fully offline. Library apps usually download pictures when you open them, so check whether a puzzle you have already started stays available offline."),
                        ("Is there a jigsaw puzzle app without square pieces?",
                         "Yes. Piecefully breaks pictures into irregular shattered-glass shards instead of classic tabbed pieces.")]),
        "tr": dict(path="/piecefully/tr/en-iyi-yapboz-oyunlari/",
                   title="iPhone ve iPad İçin En İyi Yapboz Oyunları: Nasıl Seçilir?",
                   desc="Yapboz uygulaması seçerken nelere bakılır: parça şekli, resim kütüphanesi, internetsiz oyun, reklam ve fiyat. Bilinen dört seçenek, dürüstçe.",
                   intro=["Yapboz uygulamaları ekran görüntüsünde birbirine benzer ama oynayınca farklıdır: kimi girintili karton parçaları "
                          "ve yüzlerce parçayı taklit eder, kimi kısa, yönlendirilmiş seviyelerden oluşur. Önce neye bakılacağı, sonra "
                          "bilinen dört seçenek. Biri, Piecefully, bizim oyunumuz; diğerleri yalnız herkesçe bilinen bilgilerle anlatıldı."],
                   items=["Piecefully", "Magic Jigsaw Puzzles", "Jigsaw Puzzles (Easybrain)", "Jigsawscapes"],
                   sections=[
                       ("Önce neye bakmalı?", {"list": [
                           "Parça tarzı: klasik girintili parçalar mı, yoksa kırık cam gibi farklı bir şey mi?",
                           "Yapı: istediğin resmi ve parça sayısını seçtiğin bir kütüphane mi, bölümlü bir seviye yolu mu?",
                           "Oturum süresi: yüzlerce parçalık büyük yapbozlar mı, kahve molalık kısa seviyeler mi?",
                           "İnternetsiz: resimler uygulamanın içinde mi, açınca mı indiriliyor?",
                           "Reklam ve fiyat: reklam ne sıklıkta, tek seferde kaldırılabiliyor mu, abonelik var mı?",
                           "iPad: büyük yapbozlarda geniş tahta önemlidir."]}),
                       ("1. Piecefully (bizim oyunumuz): kırık cam seviyeler", [
                           "8 bölümde 200 gerçekçi resim, cam gibi 4 ile 48 arası düzensiz parçaya kırılır. Seviye yolu yenilikleri "
                           "yavaş ekler (gizli çizgi, dönmüş, buzlu, kilitli, siyah-beyaz ve gizemli parçalar); biten resimler süresiz "
                           "tekrar çözülebilir. iPhone ve iPad'de internetsiz; reklamlı ücretsiz, isteğe bağlı satın alma reklamı kaldırır. "
                           "Kısa, sakin seviyeler ve kartona benzemeyen bir şey istiyorsan en uygunu."]),
                       ("2. Magic Jigsaw Puzzles: dev klasik kütüphane", [
                           "En eski yapboz uygulamalarından biri: çok geniş resim ve paket kataloğu, klasik girintili parçalar ve çok "
                           "büyük yapbozlara kadar ayarlanabilir parça sayısı. Satın almalı ve isteğe bağlı üyelikli ücretsiz. Sonsuz "
                           "seçenekle klasik karton deneyimi istiyorsan iyi."]),
                       ("3. Jigsaw Puzzles (Easybrain): sade ve klasik", [
                           "Popüler sudoku ve nonogram oyunlarının yapımcısından temiz bir klasik yapboz: resmi ve parça sayısını seç, "
                           "tepsiden sürükle, günlük resimler. Reklamlı ve isteğe bağlı satın almalı ücretsiz. Dümdüz bir klasik yapboz "
                           "istiyorsan iyi."]),
                       ("4. Jigsawscapes: HD resimler ve koleksiyonlar", [
                           "Temalı koleksiyonlarda yüksek çözünürlüklü fotoğraf ve sanat eserlerine odaklanan klasik bir yapboz; zorluk "
                           "seçilebilir. Reklamlı ve isteğe bağlı satın almalı ücretsiz. Resim kalitesi ve çeşitlilik en önemlisiyse iyi."]),
                       ("Hangisini seçmeli?", {"list": [
                           "Kısa seviyeler, hikâye gibi bir yol ve cam gibi parçalar istiyorsan: Piecefully.",
                           "En büyük klasik kütüphane ve çok büyük yapbozlar istiyorsan: Magic Jigsaw Puzzles.",
                           "Günlük resimli sade bir klasik yapboz istiyorsan: Jigsaw Puzzles (Easybrain).",
                           "Seçilmiş HD koleksiyonlar istiyorsan: Jigsawscapes."]}),
                   ],
                   faq=[("Hangi yapboz uygulamaları internetsiz çalışır?",
                         "Piecefully bütün resimlerini uygulamada tutar, tamamen internetsiz oynanır. Kütüphane uygulamaları resimleri genelde açınca indirir; başladığın yapbozun internetsiz kalıp kalmadığına bak."),
                        ("Kare parçası olmayan yapboz uygulaması var mı?",
                         "Evet. Piecefully resimleri klasik girintili parçalar yerine düzensiz kırık cam parçalarına ayırır.")]),
    }),
    dict(app="piecefully", key="tips", img="tricky", langs={
        "en": dict(path="/piecefully/beginners-guide/",
                   title="Piecefully Beginner's Guide: 10 Tips for Calmer, Faster Puzzles",
                   desc="Ten tips for Piecefully: where to start, how to read glass-like pieces, when to use boosters, and how to handle frozen, locked and mystery pieces.",
                   intro=["Start with pieces that carry strong landmarks (a tower, the horizon, a bright window), build small groups, "
                          "and keep boosters for the harder levels and new twists. These ten tips cover the first chapters and the "
                          "tricks that come later."],
                   sections=[
                       ("Ten tips", {"list": [
                           "Start with the most distinctive pieces: a sky with a sun, a tower top, a bright reflection. They have only one possible home.",
                           "Read light, not only colour. Shadows and the direction of light tell you which side of the picture a shard belongs to.",
                           "Use edge angles. Glass shards have straight-ish edges; a sharp corner usually fits a sharp gap.",
                           "Build groups. Two correct neighbours placed side by side join, and you can move them together.",
                           "Scroll the tray. Only some pieces show at once; swipe it to see the rest before guessing.",
                           "Keep Preview for hidden-outline levels, when the board has no lines to guide you.",
                           "Place the neighbours of a frozen piece first: it thaws and snaps in as soon as one arrives.",
                           "Locked pieces show a number. Place that many other pieces and the lock opens; do not wait for it.",
                           "Mystery pieces show only their shape. Fill the board around them; the last gaps make their spot obvious.",
                           "If time runs out, Freeze Time or continuing gives you the full time again. In the gallery you can replay any picture with no timer."]}),
                       ("Coins and lives", [
                           "Finishing a level earns coins; hard levels (every tenth) earn more, and finishing a chapter gives a bonus. "
                           "Spend coins on boosters or 5 lives. A life is only lost when you lose or quit a level you started, and one "
                           "refills every 20 minutes. The daily gift adds a little every day."]),
                   ],
                   faq=[("Which booster is the most useful?",
                         "Hint is the safest choice when you are stuck on one piece; Preview is best on levels with hidden outlines; Freeze Time helps on large levels with many twists."),
                        ("Can I replay a level without the timer?",
                         "Yes. Every finished picture is in the gallery, where you can solve it again with no timer at 16, 30 or 48 pieces.")]),
        "tr": dict(path="/piecefully/tr/baslangic-rehberi/",
                   title="Piecefully Başlangıç Rehberi: Daha Sakin ve Hızlı Yapboz İçin 10 İpucu",
                   desc="Piecefully için on ipucu: nereden başlamalı, cam gibi parçalar nasıl okunur, güçlendiriciler ne zaman kullanılır, buzlu, kilitli ve gizemli parçalar.",
                   intro=["Belirgin işaret taşıyan parçalarla (bir kule, ufuk çizgisi, parlak bir pencere) başla, küçük gruplar kur ve "
                          "güçlendiricileri zor seviyelere ve yeni zorluklara sakla. Bu on ipucu ilk bölümleri ve sonradan gelen hileleri kapsar."],
                   sections=[
                       ("On ipucu", {"list": [
                           "En belirgin parçalarla başla: güneşli bir gökyüzü, bir kule tepesi, parlak bir yansıma. Bunların tek bir yeri var.",
                           "Yalnız renge değil ışığa bak. Gölgeler ve ışığın yönü parçanın resmin hangi tarafına ait olduğunu söyler.",
                           "Kenar açılarını kullan. Cam parçaların kenarları düze yakındır; sivri bir köşe genelde sivri bir boşluğa oturur.",
                           "Grup kur. Yan yana doğru konan iki komşu birleşir, birlikte taşıyabilirsin.",
                           "Tepsiyi kaydır. Aynı anda yalnız bazı parçalar görünür; tahmin etmeden önce kaydırıp gerisine bak.",
                           "Önizleme'yi gizli çizgili seviyelere sakla; tahtada yol gösteren çizgi olmaz.",
                           "Buzlu parçanın komşularını önce koy: biri gelince çözülüp yerine oturur.",
                           "Kilitli parçalarda bir sayı yazar. O kadar başka parça yerleştir, kilit açılır; onu bekleme.",
                           "Gizemli parçaların yalnız şekli görünür. Çevresini doldur; son boşluklar yerini belli eder.",
                           "Süre biterse Süre Dondur ya da devam etmek tam süreyi yeniden verir. Galeride her resmi süresiz tekrar oynayabilirsin."]}),
                       ("Puanlar ve canlar", [
                           "Seviye bitirmek puan kazandırır; zor seviyeler (her onuncu) daha fazla, bölüm bitirmek bonus verir. Puanı "
                           "güçlendiricilere ya da 5 cana harca. Can yalnız başladığın seviyeyi kaybeder ya da bırakırsan gider; her 20 "
                           "dakikada bir dolar. Günlük hediye her gün biraz ekler."]),
                   ],
                   faq=[("En işe yarayan güçlendirici hangisi?",
                         "Tek bir parçada takıldıysan İpucu en garantisi; gizli çizgili seviyelerde Önizleme; çok zorluklu büyük seviyelerde Süre Dondur."),
                        ("Bir seviyeyi süresiz tekrar oynayabilir miyim?",
                         "Evet. Biten her resim galeride; orada süresiz, 16, 30 ya da 48 parçayla yeniden çözebilirsin.")]),
    }),
]
EXTRA += PF_NEW

# Party game guides (2026-12-24) and the version 1.2 switch: tools/quickwits_guides.py, tools/quickwits_release.json.
sys.path.insert(0, os.path.join(ROOT, "tools"))
import quickwits_guides as QWG  # noqa: E402
import quickwits_langs as QWL  # noqa: E402

QW_SOON = QWG.SOON
QW_LANGS_EN = ("25 languages: " + "English, Turkish, Arabic, Chinese (Simplified and Traditional), Danish, Dutch, Finnish, French, German, Hebrew, Hindi, Indonesian, Italian, "
               "Japanese, Korean, Norwegian, Polish, Portuguese (Brazil), Russian, Spanish, Swedish, Thai, Ukrainian and Vietnamese.")
QW_LANGS_TR = ("25 dil: Türkçe, İngilizce, Almanca, Arapça, Çince (Basitleştirilmiş ve Geleneksel), Danca, Endonezce, Felemenkçe, Fince, Fransızca, Hintçe, İbranice, İspanyolca, "
               "İsveççe, İtalyanca, Japonca, Korece, Lehçe, Norveççe, Portekizce (Brezilya), Rusça, Tayca, Ukraynaca ve Vietnamca.")
if not QWG.V12:
    QW_LANGS_EN = "English and Turkish now; version 1.2, in App Review, brings " + QW_LANGS_EN
    QW_LANGS_TR = "Şimdi Türkçe ve İngilizce; App Store incelemesindeki 1.2 sürümüyle " + QW_LANGS_TR

QW_NEW = [
    dict(app="quickwits", key="faq", img="home", langs={
        "en": dict(path="/quickwits/faq/",
                   title="Quick Wits FAQ: Players, Price, Ads, Offline, iPad and Online Rooms",
                   desc="Plain answers about Quick Wits, a party game of 87 quick skill games for iPhone and iPad: players, Party Pack, ads, offline play and online rooms.",
                   intro=["Quick Wits is a party game for iPhone and iPad: 87 mini games of a few seconds each, played alone, by passing "
                          "one phone around the table or in an online room where everyone plays on their own phone. Here are short answers "
                          "to the questions people ask most. If yours is missing, write to hyapps@outlook.com: the developer answers every message."],
                   sections=[
                       ("Quick Wits at a glance", {"list": [
                           "Genre: party game of quick skill rounds (reflex, visual, prediction, memory, rhythm and sound, little cases, group games).",
                           "Content: 87 mini games, 1,000 points a round, plus a five-game daily challenge.",
                           "Card on My Head: a separate forehead card game, 15 packs and 900 cards, 2 to 8 players, each on their own phone." + QW_SOON["en"],
                           "Ways to play: solo, pass the phone (one device, taking turns) or an online room (everyone on their own phone).",
                           "Players: 1 to 4 for free; up to 8 on one phone and up to 12 in an online room with the Party Pack.",
                           "Devices: iPhone and iPad, iOS 17 or later.",
                           "Offline: solo, pass the phone and the daily challenge (Map Pin needs the internet). Online rooms need a connection.",
                           "Price model: free to download; solo play is complete; the Party Pack is a one-time purchase for groups. No ads, no subscription.",
                           "Languages: " + QW_LANGS_EN,
                           "Age rating: 9+ on the App Store."]}),
                   ],
                   faq=[("Is Quick Wits free?",
                         "Yes. Solo play with all 87 games, the daily challenge and statistics are free. With friends, 25 games are free each week (12 favourites plus 13 that change every Monday), for up to 4 players and as many matches as you like."),
                        ("What is the Party Pack?",
                         "A one-time in-app purchase for game nights: all 87 games with friends, up to 8 players on one phone and up to 12 in an online room. It is not a subscription. Family Sharing is on, and Restore Purchases brings it back on a new device."),
                        ("Does everyone in an online room need the Party Pack?",
                         "No. In a room the host's pack is enough: the host picks from every game, the room opens to up to 12 players and the others don't need to buy anything."),
                        ("Are there ads?",
                         "No. Quick Wits has no ads at all, not in solo play and not in the middle of a party."),
                        ("How many players can play?",
                         "One player alone, or up to 4 for free. With the Party Pack, up to 8 on one phone and up to 12 in an online room. Group games such as Crowd Mind or Same Wavelength need at least 3 players."),
                        ("Does everyone need the app?",
                         "For pass the phone, only one phone needs it. In an online room everyone plays on their own phone, so everyone needs Quick Wits."),
                        ("How do I invite friends to an online room?",
                         "Open an online room and share its 4-letter code or the invite link. Friends tap the link or type the code in the app and play at the same moment."),
                        ("Does it work without internet?",
                         "Solo play, pass the phone and the daily challenge work offline, except Map Pin, which loads a map. Online rooms need a connection."),
                        ("Is it fair if someone has a slow connection?",
                         "Yes. Reaction times are measured on each player's own phone, and every phone builds exactly the same round from a shared seed, so nobody gets an easier question and lag does not cost points."),
                        ("What kinds of games are there?",
                         "Reflex duels (Quick Draw, Balloon Pop, Colour Trap), visual games (Dot Flash, Odd Shade), predictions (Will It Fall?, Billiards, What Year?, Map Pin), memory (Chimp Test, Where Was It?), rhythm and sound (Keep the Beat, Blow!), little cases (Detective, Code Breaker) and group games where your score depends on the others."),
                        ("What is Card on My Head?",
                         "A forehead card game in the style of Who Am I?. Each player joins a room from their own iPhone or iPad, gets a secret card and sees everyone else's. Ask one yes or no question a turn, out loud or in writing, fold the cards that don't fit on a board of 12 to 24, and guess first. A right guess in the first lap is worth 1,000 points; a wrong one puts you out until the next cards, unless the host turns that off." + QW_SOON["en"]),
                        ("Is there a game like Stuck On Me for iPhone?",
                         "Yes: Card on My Head in Quick Wits. Stuck On Me is a separate Windows game on Steam by another developer; ours uses the same forehead card idea on iPhone and iPad. Comparison: https://hyapps.app/quickwits/games-like-stuck-on-me/" + QW_SOON["en"]),
                        ("Which card packs are free?",
                         "Animals, Food, Jobs, At home and Countries are free for up to 4 players, and so is practice against the computer. The Party Pack opens all 15 packs and up to 8 players; in a room the host's pack is enough."),
                        ("Can we play when we are not in the same place?",
                         "Yes. Open an online room and send the link, during a FaceTime or other call if you like. In Card on My Head you can also write your question and the others tap Yes or No, so it works without a call."),
                        ("What is the daily challenge?",
                         "The same five games for everyone, one try each, renewed every day at 07:00 UTC. Keep a streak, compare on the Game Center leaderboard and add the home screen widget if you like."),
                        ("Does it work on iPad?",
                         "Yes. Quick Wits runs on iPhone and iPad with iOS 17 or later, in portrait and landscape on iPad. An iPad makes a great shared screen for pass the phone."),
                        ("Which languages does it support?",
                         QW_LANGS_EN),
                        ("Is it suitable for children?",
                         "It is rated 9+ on the App Store. Rounds are short, rooms are private (code or link only) and there is no matching with strangers. There is no open chat; the only text players can send is a short written question in Card on My Head, which can be hidden or reported. Younger children may need help with reading the rules."),
                        ("Do I need an account?",
                         "No. Just type a name. Game Center is optional and only used for the daily leaderboard."),
                        ("What happens if my phone drops out of an online room?",
                         "Open the app and join with the same code: you get your seat back and continue from the current round. The host can also choose not to wait."),
                        ("What data does it use?",
                         "Online rooms send your chosen name, a player ID, your answers and scores, and any question you write in Card on My Head to the room server for the match; the room is deleted 6 hours after its last use. Anonymous usage statistics show which games are played. Crash reports help fix bugs. There is no tracking and no advertising data. Details: https://hyapps.app/quickwits/privacy.html"),
                        ("How do I contact the developer?",
                         "Write to hyapps@outlook.com with a bug, a game idea or a question.")]),
        "tr": dict(path="/quickwits/tr/sss/",
                   title="Kıvrak Zeka SSS: Oyuncu Sayısı, Fiyat, Reklam, İnternet, iPad ve Online Oda",
                   desc="iPhone ve iPad için 87 kısa yetenek oyunlu parti oyunu Kıvrak Zeka hakkında kısa cevaplar: oyuncu sayısı, Parti Paketi, reklam, internet ve online oda.",
                   intro=["Kıvrak Zeka, iPhone ve iPad için bir parti oyunu: her biri birkaç saniye süren 87 mini oyun; tek başına, tek "
                          "telefonu masada dolaştırarak ya da herkesin kendi telefonunda oynadığı online odada oynanır. En çok sorulan "
                          "sorulara kısa cevaplar aşağıda. Sorun burada yoksa hyapps@outlook.com adresine yaz: geliştirici her mesajı yanıtlar."],
                   sections=[
                       ("Bir bakışta Kıvrak Zeka", {"list": [
                           "Tür: kısa yetenek turlarından oluşan parti oyunu (refleks, görsel, tahmin, hafıza, ritim ve ses, küçük vakalar, grup oyunları).",
                           "İçerik: 87 mini oyun, tur başına 1.000 puan ve beş oyunluk günlük meydan okuma.",
                           "Alnımda Ne Var?: ayrı bir alın kartı oyunu, 15 paket ve 900 kart, 2–8 oyuncu, herkes kendi telefonunda." + QW_SOON["tr"],
                           "Oyun şekilleri: tek başına, telefonu pasla (tek cihaz, sırayla) ya da online oda (herkes kendi telefonunda).",
                           "Oyuncu: ücretsiz 1–4 kişi; Parti Paketi ile tek telefonda 8, online odada 12 kişiye kadar.",
                           "Cihaz: iPhone ve iPad, iOS 17 ve üstü.",
                           "İnternetsiz: tek başına, telefonu pasla ve günlük meydan okuma (Haritada Bul internet ister). Online oda bağlantı ister.",
                           "Fiyat modeli: indirmesi ücretsiz; tek başına oyun eksiksiz; Parti Paketi gruplar için tek seferlik satın alma. Reklam ve abonelik yok.",
                           "Diller: " + QW_LANGS_TR,
                           "Yaş sınırı: App Store'da 9+."]}),
                   ],
                   faq=[("Kıvrak Zeka ücretsiz mi?",
                         "Evet. Tek başına 87 oyunun hepsi, günlük meydan okuma ve istatistikler ücretsiz. Arkadaşlarla her hafta 25 oyun ücretsiz (12 sevilen oyun ve her pazartesi değişen 13 oyun), 4 kişiye kadar ve istediğin kadar maç."),
                        ("Parti Paketi nedir?",
                         "Oyun geceleri için tek seferlik bir uygulama içi satın alma: arkadaşlarla 87 oyunun hepsi, tek telefonda 8, online odada 12 kişiye kadar. Abonelik değildir. Aile Paylaşımı açık; Satın alımları geri yükle yeni cihazda geri getirir."),
                        ("Online odada herkesin Parti Paketi alması gerekir mi?",
                         "Hayır. Odada ev sahibinin paketi yeterli: ev sahibi bütün oyunlardan seçer, oda 12 kişiye açılır, diğerleri bir şey satın almaz."),
                        ("Reklam var mı?",
                         "Hayır. Kıvrak Zeka'da hiç reklam yok; ne tek başına oyunda ne parti ortasında."),
                        ("Kaç kişi oynayabilir?",
                         "Tek başına ya da ücretsiz 4 kişiye kadar. Parti Paketi ile tek telefonda 8, online odada 12 kişiye kadar. Çoğunluk ya da Aynı Frekans gibi grup oyunları en az 3 oyuncu ister."),
                        ("Herkesin uygulamayı indirmesi gerekiyor mu?",
                         "Telefonu pasla modunda yalnız bir telefon yeter. Online odada herkes kendi telefonunda oynadığı için herkeste Kıvrak Zeka olmalı."),
                        ("Arkadaşlarımı online odaya nasıl çağırırım?",
                         "Online oda aç, 4 harfli kodu ya da davet bağlantısını paylaş. Arkadaşların bağlantıya dokunur ya da kodu uygulamaya yazar ve aynı anda oynarsınız."),
                        ("İnternetsiz oynanır mı?",
                         "Tek başına, telefonu pasla ve günlük meydan okuma internetsiz çalışır; yalnız Haritada Bul harita yüklediği için internet ister. Online oda bağlantı gerektirir."),
                        ("Bağlantısı yavaş olan biri dezavantajlı olur mu?",
                         "Hayır. Tepki süresi her oyuncunun kendi telefonunda ölçülür ve her telefon aynı turu ortak bir tohumdan birebir aynı üretir; kimseye daha kolay soru düşmez, gecikme puan kaybettirmez."),
                        ("Hangi tür oyunlar var?",
                         "Refleks düelloları (Silahşor, Balon Patlat, Renk Tuzağı), görsel oyunlar (Nokta Şimşeği, Farklı Ton), tahmin (Devrilir mi?, Bilardo, Hangi Yıl?, Haritada Bul), hafıza (Şempanze Testi, Neredeydi?), ritim ve ses (Ritmi Tut, Üfle!), küçük vakalar (Dedektif, Şifre Kırıcı) ve puanının diğerlerine bağlı olduğu grup oyunları."),
                        ("Alnımda Ne Var? nedir?",
                         "Ben Kimim tarzı bir alın kartı oyunu. Her oyuncu odaya kendi iPhone ya da iPad'inden katılır, gizli bir kart alır ve diğerlerinin kartını görür. Turda bir evet/hayır sorusu sorarsın (sesli ya da yazılı), 12–24 kartlık tahtada uymayanları kapatırsın, ilk sen bilmeye çalışırsın. İlk turda doğru tahmin 1.000 puan; yanlış tahmin, ev sahibi kapatmadıysa, sonraki kartlara kadar oyun dışı bırakır." + QW_SOON["tr"]),
                        ("iPhone için Stuck On Me benzeri oyun var mı?",
                         "Evet: Kıvrak Zeka'daki Alnımda Ne Var?. Stuck On Me, başka bir geliştiricinin Steam'deki Windows oyunu; bizimki aynı alın kartı fikrini iPhone ve iPad'de oynatır. Karşılaştırma: https://hyapps.app/quickwits/tr/stuck-on-me-benzeri-oyunlar/" + QW_SOON["tr"]),
                        ("Hangi kart paketleri ücretsiz?",
                         "Hayvanlar, Yiyecekler, Meslekler, Evdekiler ve Ülkeler 4 kişiye kadar ücretsiz; bilgisayara karşı alıştırma da. Parti Paketi 15 paketin hepsini ve 8 oyuncuyu açar; odada ev sahibinin paketi yeter."),
                        ("Aynı yerde değilken oynayabilir miyiz?",
                         "Evet. Online oda aç, bağlantıyı gönder; istersen görüntülü konuşurken oynayın. Alnımda Ne Var? modunda sorunu yazabilirsin, diğerleri Evet ya da Hayır'a basar; görüşme olmadan da oynanır."),
                        ("Günlük meydan okuma nedir?",
                         "Herkese aynı beş oyun, her birinde tek hak; her gün 07:00 UTC'de (Türkiye saatiyle 10:00) yenilenir. Serini sürdür, Game Center sıralamasında karşılaştır, istersen ana ekran widget'ını ekle."),
                        ("iPad'de çalışır mı?",
                         "Evet. Kıvrak Zeka iOS 17 ve üstü iPhone ve iPad'de çalışır; iPad'de dik ve yatay. Telefonu pasla için iPad masada harika bir ortak ekran olur."),
                        ("Hangi dilleri destekliyor?",
                         QW_LANGS_TR),
                        ("Çocuklar için uygun mu?",
                         "App Store'da 9+. Turlar kısa, odalar özel (yalnız kod ya da bağlantıyla), yabancılarla eşleşme yok. Açık sohbet yok; oyuncuların gönderebildiği tek metin Alnımda Ne Var? modundaki kısa yazılı sorudur, o da gizlenebilir ya da bildirilebilir. Küçük çocuklar kuralları okumak için yardım isteyebilir."),
                        ("Hesap açmak gerekiyor mu?",
                         "Hayır. Bir ad yazman yeter. Game Center isteğe bağlı, yalnız günlük sıralama için."),
                        ("Online odada telefonum düşerse ne olur?",
                         "Uygulamayı açıp aynı kodla katıl: yerin geri gelir ve kaldığın turdan devam edersin. Ev sahibi beklemeden devam etmeyi de seçebilir."),
                        ("Hangi verileri kullanıyor?",
                         "Online oda, maç için seçtiğin adı, bir oyuncu kimliğini, cevaplarını ve puanlarını, bir de Alnımda Ne Var? modunda yazdığın soruları oda sunucusuna gönderir; oda son kullanımdan 6 saat sonra silinir. Anonim kullanım istatistikleri hangi oyunların oynandığını gösterir. Çökme raporları hataları düzeltmeye yarar. İzleme ve reklam verisi yok. Ayrıntı: https://hyapps.app/quickwits/privacy.html#tr"),
                        ("Geliştiriciye nasıl ulaşırım?",
                         "Hata, oyun fikri ya da soru için hyapps@outlook.com adresine yaz.")]),
    }),
    dict(app="quickwits", key="best", img="turn", langs={
        "en": dict(path="/quickwits/best-party-games-iphone/",
                   title="Best Party Games for iPhone: One Phone, Online Rooms or a TV",
                   desc="How to pick a party game for iPhone: one phone or everyone's, group size, offline play and price model. Six well-known options compared honestly.",
                   intro=["Party games on the iPhone work in very different ways: some need only one phone passed around, some need "
                          "everyone's phone, and some need a TV as the shared screen. Here is what to check, then six well-known options. "
                          "One of them, Quick Wits, is our own game; the others are described only with widely known facts."],
                   items=["Quick Wits", "Heads Up!", "Jackbox Party Packs", "Psych!", "Spaceteam", "GamePigeon"],
                   sections=[
                       ("What to check first", {"list": [
                           "Devices: does one phone do, does everyone need the app, or do you need a TV or computer screen?",
                           "Group size: two players, a family table of four, or a crowd of ten?",
                           "Kind of fun: skill and reflexes, bluffing and words, acting out, or cooperation.",
                           "Offline: can you play on a trip or in a cabin without internet?",
                           "Price model: one purchase, packs, a subscription or ads, and whether one person can pay for the whole group.",
                           "Language: word and trivia games depend on the language; skill games much less."]}),
                       ("1. Quick Wits (our game): quick skill rounds", [
                           "87 mini games of a few seconds each: reflex duels, visual and memory tests, predictions, rhythm games and group "
                           "games scored against the whole table. Play solo, pass one phone (up to 8 players) or open an online room (up to 12). "
                           "Free with solo play complete and 25 group games a week for up to 4; a one-time Party Pack opens everything, and in a "
                           "room the host's pack is enough. No ads. Pass the phone works offline. Best if you want short, fair skill rounds that "
                           "need little reading. It also has Card on My Head, a forehead card game with 900 cards for 2 to 8 players, each on their own phone." + QW_SOON["en"]]),
                       ("2. Heads Up!: guess the word on your forehead", [
                           "The well-known charades game: one player holds the phone to their forehead and guesses the word while the others "
                           "give clues; tilt to pass or score. One phone, any group size, extra decks as purchases. Best for loud, acting-out fun."]),
                       ("3. Jackbox Party Packs: games on a shared screen", [
                           "Collections of drawing, writing and trivia games shown on a TV or computer, while players join from their phones in a "
                           "web browser. Packs are bought on a console, computer or streaming device, not on the phone. Best for big groups with "
                           "a TV and a love of jokes and drawing."]),
                       ("4. Psych!: bluff your friends", [
                           "A trivia bluffing game: everyone writes a fake answer to fool the others, then picks the answer they think is true. "
                           "Each player uses their own phone. Best for groups who enjoy words and inside jokes."]),
                       ("5. Spaceteam: shout together", [
                           "A cooperative party game where each player sees different controls and must shout instructions to the others to keep "
                           "a spaceship together. Everyone needs their own device on the same network. Best for chaotic cooperative fun."]),
                       ("6. GamePigeon: games inside iMessage", [
                           "A collection of turn-based games such as pool, word games and cup pong played inside Messages, usually between two "
                           "people. Best for playing with friends who are not in the same room."]),
                       ("How to choose", {"list": [
                           "One phone on the table, short fair skill rounds, solo too: Quick Wits.",
                           "Acting out and guessing words with any group: Heads Up!.",
                           "A TV in the room and a big crowd: Jackbox Party Packs.",
                           "Words, bluffing and inside jokes: Psych!.",
                           "Cooperation and chaos: Spaceteam.",
                           "Friends who are far away: GamePigeon."]}),
                   ],
                   faq=[("Which party games work on one iPhone?",
                         "Pass-the-phone games such as Quick Wits (up to 8 players with the Party Pack) and forehead guessing games such as Heads Up! need only one phone."),
                        ("Which party games work without internet?",
                         "Quick Wits' pass the phone and solo modes play offline. Games where everyone joins from their own phone usually need a connection or a shared network."),
                        ("Is there a party game without ads?",
                         "Quick Wits has no ads at all; groups unlock everything with a one-time Party Pack instead.")]),
        "tr": dict(path="/quickwits/tr/en-iyi-parti-oyunlari/",
                   title="iPhone İçin En İyi Parti Oyunları: Tek Telefon, Online Oda ya da TV",
                   desc="iPhone'da parti oyunu seçerken nelere bakılır: tek telefon mu herkesinki mi, grup büyüklüğü, internetsiz oyun ve fiyat modeli. Bilinen altı seçenek, dürüstçe.",
                   intro=["iPhone'daki parti oyunları çok farklı işler: kimi elden ele dolaşan tek telefonla oynanır, kimi herkesin "
                          "telefonunu ister, kimi ortak ekran olarak TV gerektirir. Önce neye bakılacağı, sonra bilinen altı seçenek. Biri, "
                          "Kıvrak Zeka, bizim oyunumuz; diğerleri yalnız herkesçe bilinen bilgilerle anlatıldı."],
                   items=["Kıvrak Zeka", "Heads Up!", "Jackbox Party Packs", "Psych!", "Spaceteam", "GamePigeon"],
                   sections=[
                       ("Önce neye bakmalı?", {"list": [
                           "Cihaz: tek telefon yetiyor mu, herkesin uygulamayı indirmesi mi gerekiyor, yoksa TV ya da bilgisayar ekranı mı lazım?",
                           "Grup büyüklüğü: iki kişi mi, dört kişilik aile masası mı, on kişilik kalabalık mı?",
                           "Eğlence türü: yetenek ve refleks mi, blöf ve kelime mi, anlatma mı, iş birliği mi?",
                           "İnternetsiz: yolculukta ya da yazlıkta internet olmadan oynanır mı?",
                           "Fiyat modeli: tek satın alma, paketler, abonelik ya da reklam; tek kişi bütün grup için ödeyebiliyor mu?",
                           "Dil: kelime ve bilgi oyunları dile bağlıdır, yetenek oyunları çok daha az. Türkçe desteğe bak."]}),
                       ("1. Kıvrak Zeka (bizim oyunumuz): kısa yetenek turları", [
                           "Her biri birkaç saniyelik 87 mini oyun: refleks düelloları, görsel ve hafıza testleri, tahminler, ritim oyunları ve "
                           "tüm masaya göre puanlanan grup oyunları. Tek başına, tek telefonu dolaştırarak (8 kişiye kadar) ya da online odada "
                           "(12 kişiye kadar). Ücretsiz: tek başına eksiksiz, arkadaşlarla haftada 25 oyun 4 kişiye kadar; tek seferlik Parti "
                           "Paketi her şeyi açar, odada ev sahibinin paketi yeter. Reklam yok, Türkçe. Telefonu pasla internetsiz çalışır. "
                           "Az okuma isteyen kısa, adil turlar istiyorsan. Bir de alın kartı oyunu var: Alnımda Ne Var?, 900 kart, 2–8 kişi, herkes kendi telefonunda." + QW_SOON["tr"]]),
                       ("2. Heads Up!: alnındaki kelimeyi bil", [
                           "Bilinen anlatma oyunu: bir oyuncu telefonu alnına tutar, diğerleri ipucu verirken kelimeyi tahmin eder; telefonu "
                           "eğerek geçer ya da puan alır. Tek telefon, her grup büyüklüğü, ek desteler satın alınır. Gürültülü, anlatmalı eğlence için."]),
                       ("3. Jackbox Party Packs: ortak ekranda oyunlar", [
                           "Çizim, yazı ve bilgi oyunlarından oluşan koleksiyonlar TV ya da bilgisayarda görünür, oyuncular telefonlarından web "
                           "tarayıcısıyla katılır. Paketler telefonda değil konsol, bilgisayar ya da yayın cihazında satın alınır. TV'si olan "
                           "kalabalık ve espri seven gruplar için."]),
                       ("4. Psych!: arkadaşlarını blöfle kandır", [
                           "Blöflü bilgi oyunu: herkes diğerlerini kandıracak sahte bir cevap yazar, sonra doğru sandığı cevabı seçer. Her oyuncu "
                           "kendi telefonunu kullanır. Kelime ve iç espri seven gruplar için."]),
                       ("5. Spaceteam: birlikte bağırın", [
                           "Her oyuncunun farklı kontroller gördüğü ve uzay gemisini ayakta tutmak için diğerlerine talimat bağırdığı iş birliği "
                           "oyunu. Herkesin aynı ağda kendi cihazı olmalı. Kaotik iş birliği eğlencesi için."]),
                       ("6. GamePigeon: iMessage içinde oyunlar", [
                           "Mesajlar içinde oynanan bilardo, kelime oyunları ve bardak pongu gibi sıra tabanlı oyunlar; genelde iki kişilik. "
                           "Aynı odada olmayan arkadaşlarla oynamak için."]),
                       ("Nasıl seçilir?", {"list": [
                           "Masada tek telefon, kısa adil yetenek turları, tek başına da: Kıvrak Zeka.",
                           "Her grupla kelime anlatma: Heads Up!.",
                           "Odada TV ve kalabalık: Jackbox Party Packs.",
                           "Kelime, blöf ve iç espriler: Psych!.",
                           "İş birliği ve kaos: Spaceteam.",
                           "Uzaktaki arkadaşlar: GamePigeon."]}),
                   ],
                   faq=[("Tek iPhone'la hangi parti oyunları oynanır?",
                         "Kıvrak Zeka gibi telefonu pasla oyunları (Parti Paketi ile 8 kişiye kadar) ve Heads Up! gibi alında tahmin oyunları tek telefonla oynanır."),
                        ("İnternetsiz hangi parti oyunları oynanır?",
                         "Kıvrak Zeka'nın telefonu pasla ve tek başına modları internetsiz çalışır. Herkesin kendi telefonundan katıldığı oyunlar genelde bağlantı ya da ortak ağ ister."),
                        ("Reklamsız parti oyunu var mı?",
                         "Kıvrak Zeka'da hiç reklam yok; gruplar her şeyi tek seferlik Parti Paketi ile açar.")]),
    }),
]
EXTRA += QW_NEW + QWG.QW_GUIDES

PS_LANGS = "English, Turkish, German, French, Spanish, Italian, Portuguese (Brazil), Dutch, Swedish, Danish, Norwegian, Finnish, Polish, Russian, Japanese, Korean, Chinese (Simplified and Traditional), Indonesian, Thai, Vietnamese, Arabic and Hebrew"
PS_NEW = [
    dict(app="petshopboss", key="faq", langs={
        "en": dict(path="/petshopboss/faq/",
                   title="Pet Shop Boss FAQ: Price, Ads, Offline, iPad, iCloud, Staff and Languages",
                   desc="Plain answers about Pet Shop Boss: Store Tycoon, a 3D pet shop game for iPhone: price, ads, offline play, saves, staff, the checkout and more.",
                   intro=["Pet Shop Boss: Store Tycoon is a hands-on 3D pet shop game for iPhone. You carry the delivery boxes, stock the "
                          "shelves, set prices, work the checkout, hire a team and expand the building. Here are short answers to the "
                          "questions people ask most. If yours is missing, write to hyapps@outlook.com: the developer answers every message."],
                   sections=[("Pet Shop Boss at a glance", {"list": [
                       "Genre: 3D shop and cashier simulator with idle-arcade pacing; you do the work yourself and hire help as you grow.",
                       "Loop: order stock, carry boxes in, shelve items one by one, set prices, serve customers at the checkout, level up, expand.",
                       "Checkout: scan the items, take card or cash, give the right change.",
                       "Growth: levels and licences, cashiers, shelf stockers and porters, a warehouse, a car park, an escalator and an upper floor.",
                       "Style: decorate, paint the shop, buy outfits, pets and neon signs with gems.",
                       f"Devices: {PSB['DEVICES']['en']}, iOS 18 or later.",
                       "Offline: yes, no account needed. Ads, Game Center and iCloud need a connection.",
                       "Price model: free to play with optional rewarded ads, a few full-screen ads and optional purchases.",
                       "Languages: 23, following your iPhone language."]}),
                       ],
                   faq=[("Is Pet Shop Boss free?",
                         "Yes. You can download it and play without paying. Optional rewarded videos give bonuses, a few full-screen ads appear at quiet moments, and optional purchases (No Ads, a Starter Pack, gems and cash packs) remove ads or speed things up. You never have to pay to play."),
                        ("What kind of game is it?",
                         "A 3D pet shop store tycoon. Unlike a menu-only idle game, you walk around your own shop: carrying boxes, stocking shelves one item at a time and working the checkout yourself, then hiring staff to take over the jobs."),
                        ("How do I remove ads?",
                         "Buy No Ads (or the Starter Pack, which includes it) in the shop. It stops the full-screen ads; rewarded videos stay available if you want their bonuses. Restore Purchases brings it back on a new device."),
                        ("Does it work without internet?",
                         "Yes. You need no account and no connection to run your shop. Ads, Game Center and iCloud need a connection."),
                        ("Does the shop earn while the app is closed?",
                         "No. The shop runs while you play it; nothing is earned or lost while the app is closed, so there is no pressure to check in."),
                        ("How does the checkout work?",
                         "Customers line up at the till. You scan each item, take card or cash and, for cash, give the right change. Quick service keeps the queue short and customers patient."),
                        ("How do prices work?",
                         "You set a price for each product. Customers compare it with the market: a fair price sells well, a high price makes some of them walk away, and a low price sells faster but earns less per item."),
                        ("Can I hire staff?",
                         "Yes. A cashier can take over the checkout from level 5. The information desk (level 7) hires shelf stockers from level 8 and porters once you have the warehouse (level 13), first for cash and the last places for gems. Staff take over the jobs you did by hand."),
                        ("How do I expand the shop?",
                         "Earn XP to level up and unlock licences and new floor tiles, then add shelves, a warehouse, a car park (more and more patient customers), an escalator and an upper floor."),
                        ("Can I decorate it?",
                         "Yes. Place furniture, posters and planters, and paint the shop in your own colours. Gems buy outfits, pets and neon signs."),
                        ("Does it work on iPad?",
                         PSB["IPAD_FAQ"]["en"]),
                        ("Will my shop move to a new phone?",
                         "Yes. The save is also kept in your own iCloud and comes back when you sign in with the same Apple Account."),
                        ("Are there leaderboards?",
                         "Yes. Game Center ranks your level, days run and money earned against other players."),
                        ("Which languages does it support?",
                         "23: " + PS_LANGS + ". It follows your iPhone language."),
                        ("Does it track me?",
                         "There is no account and nothing is linked to your name. Optional ads can ask for Apple's tracking permission, and anonymous statistics and crash reports help us fix problems. The privacy policy explains everything."),
                        ("Is it suitable for children?",
                         "It has no chat and no violence. It is not directed at children under 13, and purchases follow Apple's Ask to Buy and Screen Time limits."),
                        ("How do I contact you?",
                         "Write to hyapps@outlook.com. The developer reads and answers every message.")]),
        "tr": dict(path="/petshopboss/tr/sss/",
                   title="Pet Shop Boss SSS: Fiyat, Reklam, İnternetsiz, iPad, iCloud, Eleman ve Diller",
                   desc="Pet Shop Boss hakkında sade cevaplar: iPhone için 3D evcil hayvan dükkânı oyunu. Fiyat, reklam, internetsiz oyun, kayıt, eleman, kasa ve fazlası.",
                   intro=["Pet Shop Boss: Store Tycoon, iPhone için elle oynanan 3D bir evcil hayvan dükkânı oyunu. Teslimat kolilerini taşır, "
                          "rafları dizer, fiyat belirler, kasada çalışır, ekip kurar ve binayı genişletirsin. En çok sorulan soruların "
                          "kısa cevapları burada. Seninki yoksa hyapps@outlook.com adresine yaz: geliştirici her mesaja cevap verir."],
                   sections=[("Bir bakışta Pet Shop Boss", {"list": [
                       "Tür: idle-arcade temposunda 3D dükkân ve kasiyer simülasyonu; işi kendin yaparsın, büyüdükçe yardımcı tutarsın.",
                       "Döngü: stok sipariş et, kolileri taşı, ürünleri tek tek diz, fiyat belirle, kasada müşteri karşıla, seviye atla, genişlet.",
                       "Kasa: ürünleri tara, kart ya da nakit al, para üstünü doğru ver.",
                       "Büyüme: seviyeler ve ruhsatlar, kasiyer, raf görevlisi ve taşıyıcı, depo, otopark, yürüyen merdiven ve üst kat.",
                       "Tarz: dekore et, dükkânı boya, elmasla kıyafet, evcil hayvan ve neon tabela al.",
                       f"Cihazlar: {PSB['DEVICES']['tr']}, iOS 18 ve sonrası.",
                       "İnternetsiz: evet, hesap gerekmez. Reklamlar, Game Center ve iCloud bağlantı ister.",
                       "Fiyat modeli: ücretsiz; isteğe bağlı ödüllü reklamlar, birkaç tam ekran reklam ve isteğe bağlı satın almalar.",
                       "Diller: 23, iPhone dilini izler."]}),
                       ],
                   faq=[("Pet Shop Boss ücretsiz mi?",
                         "Evet. İndirip ödeme yapmadan oynayabilirsin. İsteğe bağlı ödüllü videolar bonus verir, sakin anlarda birkaç tam ekran reklam görünür; isteğe bağlı satın almalar (Reklamsız, Başlangıç Paketi, elmas ve para paketleri) reklamları kaldırır ya da işleri hızlandırır. Oynamak için hiçbir zaman ödeme yapman gerekmez."),
                        ("Nasıl bir oyun?",
                         "3D bir evcil hayvan dükkânı oyunu. Yalnız menülerden oynanan bir idle oyununun aksine kendi dükkânında gezersin: koli taşır, rafları ürün ürün dizer, kasada kendin çalışır, sonra işleri üstlensin diye eleman tutarsın."),
                        ("Reklamları nasıl kaldırırım?",
                         "Mağazadan Reklamsız'ı (ya da onu içeren Başlangıç Paketi'ni) al. Tam ekran reklamlar durur; ödüllü videolar bonusları istersen kalır. Satın Alımları Geri Yükle yeni cihazda geri getirir."),
                        ("İnternetsiz oynanır mı?",
                         "Evet. Dükkânı yönetmek için hesap ya da bağlantı gerekmez. Reklamlar, Game Center ve iCloud bağlantı ister."),
                        ("Uygulama kapalıyken dükkân kazanır mı?",
                         "Hayır. Dükkân sen oynarken işler; uygulama kapalıyken ne kazanır ne kaybedersin, yani sürekli girme baskısı yok."),
                        ("Kasa nasıl çalışıyor?",
                         "Müşteriler kasada sıraya girer. Her ürünü tarar, kart ya da nakit alır, nakitte para üstünü doğru verirsin. Hızlı hizmet kuyruğu kısa, müşteriyi sabırlı tutar."),
                        ("Fiyatlar nasıl işliyor?",
                         "Her ürüne fiyat koyarsın. Müşteri bunu piyasayla kıyaslar: adil fiyat iyi satar, yüksek fiyat bazılarını vazgeçirir, düşük fiyat hızlı satar ama ürün başına az kazandırır."),
                        ("Eleman tutabilir miyim?",
                         "Evet. Kasayı 5. seviyeden itibaren bir kasiyer devralabilir. Danışmada (7. seviye) 8. seviyeden itibaren raf görevlisi, depo kurulunca (13. seviye) taşıyıcı tutarsın; ilkleri nakitle, son yerler elmasla. Elemanlar elle yaptığın işleri üstlenir."),
                        ("Dükkânı nasıl genişletirim?",
                         "XP kazanıp seviye atla, ruhsat ve yeni zemin karoları aç; sonra raf, depo, otopark (daha çok ve daha sabırlı müşteri), yürüyen merdiven ve üst kat ekle."),
                        ("Dekore edebilir miyim?",
                         "Evet. Mobilya, poster ve çiçeklik yerleştir, dükkânı kendi renklerine boya. Elmaslarla kıyafet, evcil hayvan ve neon tabela alınır."),
                        ("iPad'de çalışır mı?",
                         PSB["IPAD_FAQ"]["tr"]),
                        ("Dükkânım yeni telefona geçer mi?",
                         "Evet. Kayıt ayrıca kendi iCloud'unda tutulur; aynı Apple Hesabı ile giriş yapınca geri gelir."),
                        ("Sıralama var mı?",
                         "Evet. Game Center seviyeni, çalıştırdığın günleri ve kazandığın parayı diğer oyunculara göre sıralar."),
                        ("Hangi dilleri destekliyor?",
                         "23 dil: İngilizce, Türkçe, Almanca, Fransızca, İspanyolca, İtalyanca, Portekizce (Brezilya), Felemenkçe, İsveççe, Danca, Norveççe, Fince, Lehçe, Rusça, Japonca, Korece, Çince (Basit ve Geleneksel), Endonezce, Tayca, Vietnamca, Arapça ve İbranice. iPhone dilini izler."),
                        ("Beni izliyor mu?",
                         "Hesap yok, hiçbir şey adınla bağlanmaz. İsteğe bağlı reklamlar Apple'ın izleme iznini isteyebilir; anonim istatistikler ve çökme raporları sorunları düzeltmemize yardım eder. Gizlilik politikası hepsini anlatır."),
                        ("Çocuklar için uygun mu?",
                         "Sohbet ve şiddet yok. 13 yaş altı çocuklara yönelik değildir; satın almalar Apple'ın Satın Alma İzni ve Ekran Süresi sınırlarına tabidir."),
                        ("Size nasıl ulaşırım?",
                         "hyapps@outlook.com adresine yaz. Geliştirici her mesajı okur ve cevaplar.")]),
    }),
    dict(app="petshopboss", key="tips", langs={
        "en": dict(path="/petshopboss/beginners-guide/",
                   title="Pet Shop Boss Beginner's Guide: 10 Tips for Your First Days",
                   desc="Ten tips for your first days in Pet Shop Boss: stocking, prices, the checkout, staff and expansion, so your small pet shop grows into a busy store.",
                   intro=["Pet Shop Boss starts you with a tiny shop and a lot to carry. These ten tips cover the first days: what to do first, "
                          "how to price, how to keep the checkout moving and when to hire help."],
                   sections=[("Ten tips", {"list": [
                       "Keep the shelves full first. An empty shelf is a lost sale, so carry boxes from the delivery area before you do anything else.",
                       "Order in good time. Boxes arrive in the delivery area, so place the next order before a shelf runs out, not after.",
                       "Price against the market. Fair prices sell steadily; push a price up and some customers walk away, so raise it a little at a time.",
                       "Watch the queue at the checkout. Scan quickly, take the payment and give the right change; a short queue keeps customers patient.",
                       "Hire a cashier early. Staff are paid for with cash at first, so the first cashier frees your hands for stocking.",
                       "Then hire shelf stockers and porters. Let them do the carrying while you check prices and the till.",
                       "Expect peaks. Customers come in waves around lunch and in the evening, so have the shelves full before them.",
                       "Level up for licences. XP unlocks new products and floor tiles; spend the money on what sells.",
                       "Expand with purpose. A car park brings more and more patient customers, a warehouse stores stock, and the escalator opens the upper floor.",
                       "Decorate last. Furniture, paint and posters make the shop yours, but they do not replace stock, staff and good prices."]}),
                       ],
                   faq=[("What should I do first in Pet Shop Boss?",
                         "Carry the first delivery boxes to the shelves, set a fair price, then serve the first customers at the checkout. Hire a cashier as soon as you can afford one."),
                        ("Should I spend gems early?",
                         "Gems are for outfits, pets, neon signs and faster hiring. Nothing in the game is locked behind them, so spend them on what you enjoy; they do not decide whether you can progress."),
                        ("Does the shop earn while the app is closed?",
                         "No. It runs while you play, so there is no need to check in.")]),
        "tr": dict(path="/petshopboss/tr/baslangic-rehberi/",
                   title="Pet Shop Boss Başlangıç Rehberi: İlk Günler İçin 10 İpucu",
                   desc="Pet Shop Boss'taki ilk günlerin için on ipucu: stok, fiyat, kasa, eleman ve genişleme; küçük dükkânın işlek bir mağazaya dönüşsün.",
                   intro=["Pet Shop Boss seni küçük bir dükkân ve taşınacak çok işle başlatır. Bu on ipucu ilk günleri kapsar: önce ne yapılır, "
                          "fiyat nasıl konur, kasa nasıl akıcı tutulur ve ne zaman yardımcı tutulur."],
                   sections=[("On ipucu", {"list": [
                       "Önce rafları dolu tut. Boş raf kaçan satıştır; başka bir şey yapmadan önce kolileri teslimat alanından taşı.",
                       "Siparişi zamanında ver. Koliler teslimat alanına gelir; sonraki siparişi raf boşalmadan önce ver, sonra değil.",
                       "Fiyatı piyasaya göre koy. Adil fiyat düzenli satar; fiyatı çok artırırsan bazı müşteriler vazgeçer, bu yüzden azar azar yükselt.",
                       "Kasadaki kuyruğa dikkat et. Hızlı tara, ödemeyi al, para üstünü doğru ver; kısa kuyruk müşteriyi sabırlı tutar.",
                       "Erken bir kasiyer tut. Elemanlar önce nakitle alınır; ilk kasiyer ellerini stok işine boşaltır.",
                       "Sonra raf görevlisi ve taşıyıcı tut. Taşımayı onlar yapsın, sen fiyatlara ve kasaya bak.",
                       "Yoğun saatleri bekle. Müşteri öğle ve akşam dalgalar halinde gelir; rafları o saatlerden önce doldur.",
                       "Ruhsat için seviye atla. XP yeni ürün ve zemin karoları açar; parayı satanlara harca.",
                       "Amaçla genişlet. Otopark daha çok ve daha sabırlı müşteri getirir, depo stok tutar, yürüyen merdiven üst katı açar.",
                       "Dekoru en sona bırak. Mobilya, boya ve posterler dükkânı sana benzetir ama stok, eleman ve iyi fiyatın yerini tutmaz."]}),
                       ],
                   faq=[("Pet Shop Boss'ta önce ne yapmalıyım?",
                         "İlk teslimat kolilerini raflara taşı, adil bir fiyat koy, sonra ilk müşterileri kasada karşıla. Gücün yettiği an bir kasiyer tut."),
                        ("Elması erken harcamalı mıyım?",
                         "Elmas kıyafet, evcil hayvan, neon tabela ve daha hızlı işe alım içindir. Oyunda hiçbir şey elmasın arkasında kilitli değil; keyif aldığın şeye harca, ilerleyip ilerleyemeyeceğini belirlemez."),
                        ("Uygulama kapalıyken dükkân kazanır mı?",
                         "Hayır. Sen oynarken işler; sürekli girmene gerek yok.")]),
    }),
    dict(app="petshopboss", key="compare", langs={
        "en": dict(path="/petshopboss/best-shop-simulator-games-iphone/",
                   title="Best Shop and Cashier Simulator Games for iPhone: How to Choose",
                   desc="How to choose a shop, supermarket or cashier simulator for iPhone: hands-on or idle, offline play, ads, and where Pet Shop Boss fits.",
                   intro=["Shop, supermarket and cashier games on iPhone look alike in screenshots but play very differently. "
                          "Here is a short checklist for choosing one, and where our own game, Pet Shop Boss, fits."],
                   sections=[("What to check", {"list": [
                       "Hands-on or menu-only? In some games you tap upgrade buttons; in others you walk around, carry stock and work the till yourself.",
                       "Does it use a real checkout? Scanning items and giving change is a very different pace from automatic sales.",
                       "Is progress tied to the clock? Some games earn while closed and push you to check in; others only run while you play.",
                       "How are ads handled? Look for optional rewarded videos, an option to remove ads, and no ads in the middle of a task.",
                       "Does it work offline and without an account?",
                       "How does growth feel? Hiring staff, adding floors and unlocking products should feel earned, not walled off by timers.",
                       "Is the paid part optional? Check that purchases speed things up rather than block the way."]}),
                       ("Where Pet Shop Boss fits", [
                           "Pet Shop Boss is our own game, so take this as one honest option rather than a ranking. It is a hands-on 3D pet shop: you carry boxes, shelve items one at a time, set prices against the market, scan items and take card or cash at the checkout, then hire cashiers, stockers and porters and add a warehouse, car park, escalator and upper floor.",
                           "It plays offline with no account, only earns while you play, and keeps the save in iCloud. It is free to play with optional rewarded ads, a few full-screen ads and optional purchases that never block the way."]),
                       ("Who should pick something else", [
                           "If you want a game that earns while closed with a single tap-to-upgrade menu, a menu-only idle tycoon suits you better. If you want a strictly realistic supermarket simulator, a PC-style simulation will go deeper. If you want a calm building game with no ads at all, try our Brickhaven."]),
                       ],
                   faq=[("What is the best cashier simulator for iPhone?",
                         "It depends on what you like. For a hands-on 3D shop where you carry stock, set prices and work the checkout yourself, try Pet Shop Boss; for a menu-only idle tycoon, look at games built around upgrade buttons."),
                        ("Are shop simulators good offline?",
                         "Many are, but some need a connection for ads or events. Pet Shop Boss needs no account or connection to run the shop."),
                        ("Are there shop games without timers?",
                         "Yes. Pet Shop Boss runs only while you play, so nothing is lost or earned while the app is closed.")]),
        "tr": dict(path="/petshopboss/tr/en-iyi-market-simulasyonu-oyunlari/",
                   title="iPhone İçin En İyi Dükkân ve Kasiyer Simülasyonu Oyunları: Nasıl Seçilir",
                   desc="iPhone için dükkân, market ya da kasiyer simülasyonu nasıl seçilir: elle mi idle mı, internetsiz oyun, reklamlar ve Pet Shop Boss'un yeri.",
                   intro=["iPhone'daki dükkân, market ve kasiyer oyunları ekran görüntüsünde birbirine benzer ama oynanışı çok farklıdır. "
                          "İşte seçmek için kısa bir kontrol listesi ve kendi oyunumuz Pet Shop Boss'un bu listedeki yeri."],
                   sections=[("Nelere bakmalı", {"list": [
                       "Elle mi, yalnız menüyle mi? Bazı oyunlarda yükseltme düğmelerine basarsın; bazılarında gezer, stok taşır, kasada kendin çalışırsın.",
                       "Gerçek bir kasa var mı? Ürün tarayıp para üstü vermek, otomatik satıştan çok farklı bir tempodur.",
                       "İlerleme saate bağlı mı? Bazı oyunlar kapalıyken kazanır ve sürekli girmeni ister; bazıları yalnız sen oynarken işler.",
                       "Reklamlar nasıl? İsteğe bağlı ödüllü videolara, reklamları kaldırma seçeneğine ve iş ortasında reklam çıkmamasına bak.",
                       "İnternetsiz ve hesapsız çalışıyor mu?",
                       "Büyüme nasıl hissettiriyor? Eleman tutmak, kat eklemek, ürün açmak zamanlayıcıyla kilitlenmiş değil, hak edilmiş hissettirmeli.",
                       "Ücretli kısım isteğe bağlı mı? Satın almalar yolu kapatmadan işleri hızlandırmalı."]}),
                       ("Pet Shop Boss nerede duruyor", [
                           "Pet Shop Boss bizim kendi oyunumuz; bunu sıralama değil, dürüst bir seçenek olarak oku. Elle oynanan 3D bir evcil hayvan dükkânı: koli taşır, ürünleri tek tek dizer, fiyatı piyasaya göre koyar, kasada ürün tarar, kart ya da nakit alırsın; sonra kasiyer, raf görevlisi ve taşıyıcı tutar, depo, otopark, yürüyen merdiven ve üst kat eklersin.",
                           "Hesapsız ve internetsiz oynanır, yalnız sen oynarken kazanır, kaydı iCloud'da tutar. Ücretsizdir; isteğe bağlı ödüllü reklamlar, birkaç tam ekran reklam ve yolu kapatmayan isteğe bağlı satın almalar vardır."]),
                       ("Başka bir şeyi kimler seçmeli", [
                           "Kapalıyken kazanan, tek menüden yükselten bir oyun istiyorsan yalnız menülü bir idle tycoon sana daha uygun. Tam gerçekçi bir market simülasyonu istiyorsan PC tarzı simülasyonlar daha derine iner. Hiç reklamsız sakin bir inşa oyunu istiyorsan Brickhaven'ı dene."]),
                       ],
                   faq=[("iPhone için en iyi kasiyer simülasyonu hangisi?",
                         "Neyi sevdiğine bağlı. Stok taşıdığın, fiyat koyduğun, kasada kendin çalıştığın elle oynanan 3D bir dükkân için Pet Shop Boss'u dene; yalnız menülü idle tycoon için yükseltme düğmeleri etrafında kurulu oyunlara bak."),
                        ("Dükkân simülasyonları internetsiz iyi mi?",
                         "Çoğu öyle, ama bazıları reklam ya da etkinlik için bağlantı ister. Pet Shop Boss'ta dükkânı yönetmek için hesap ya da bağlantı gerekmez."),
                        ("Zamanlayıcısız dükkân oyunu var mı?",
                         "Evet. Pet Shop Boss yalnız sen oynarken işler; uygulama kapalıyken ne kazanır ne kaybedersin.")]),
    }),
]
EXTRA += PS_NEW

def _ps(path_en, path_tr, t_en, t_tr, d_en, d_tr, i_en, i_tr, s_en, s_tr, q_en, q_tr):
    return dict(app="petshopboss", key=path_en.strip("/"), langs={
        "en": dict(path=path_en, title=t_en, desc=d_en, intro=[i_en], sections=s_en, faq=q_en),
        "tr": dict(path=path_tr, title=t_tr, desc=d_tr, intro=[i_tr], sections=s_tr, faq=q_tr)})

PS_MORE = [
    _ps("/petshopboss/cashier-game-iphone/", "/petshopboss/tr/kasiyer-oyunu-iphone/",
        "A Cashier Game for iPhone: Scan, Take Payment, Give Change",
        "iPhone İçin Kasiyer Oyunu: Tara, Ödemeyi Al, Para Üstü Ver",
        "A cashier game for iPhone where you scan items, take card or cash and give change, inside your own 3D pet shop. Offline, free to play.",
        "Ürün tarayıp kart ya da nakit alıp para üstü verdiğin bir iPhone kasiyer oyunu: kendi 3D evcil hayvan dükkânında. İnternetsiz, ücretsiz.",
        "Many shop games sell items for you automatically. In Pet Shop Boss the checkout is a small game of its own: you do the till work, and it gets faster as the shop grows.",
        "Birçok dükkân oyunu ürünleri senin yerine otomatik satar. Pet Shop Boss'ta kasa başlı başına küçük bir oyundur: kasa işini sen yaparsın ve dükkân büyüdükçe hızlanır.",
        [("How the checkout works", {"list": [
            "Customers carry their goods to the till and line up.",
            "Scan each item to add it to the bill.",
            "The customer pays by card or by cash.",
            "For cash, give the right change.",
            "Quick, correct service keeps the queue short and customers patient."]}),
         ("Beyond the till", [
            "Between customers you stock shelves, set prices and plan the next order. Later you hire cashiers, shelf stockers and porters so the shop runs while you handle what matters most.",
            "It plays offline with no account, and the shop only runs while you play it."])],
        [("Nasıl çalışır", {"list": [
            "Müşteriler ürünlerini kasaya taşır ve sıraya girer.",
            "Her ürünü tarayarak faturaya ekle.",
            "Müşteri kartla ya da nakit öder.",
            "Nakitte para üstünü doğru ver.",
            "Hızlı ve doğru hizmet kuyruğu kısa, müşteriyi sabırlı tutar."]}),
         ("Kasanın ötesi", [
            "Müşteriler arasında raf dizer, fiyat koyar, sonraki siparişi planlarsın. Sonra kasiyer, raf görevlisi ve taşıyıcı tutarsın; dükkân işlerken sen en önemli işe bakarsın.",
            "Hesapsız ve internetsiz oynanır; dükkân yalnız sen oynarken işler."])],
        [("Is there a cashier game for iPhone with real change-giving?", "Yes. In Pet Shop Boss you scan the items, take card or cash and give the right change."),
         ("Can I hire a cashier?", "Yes, you can hire cashiers, shelf stockers and porters as the shop grows.")],
        [("Para üstü verdiğim bir iPhone kasiyer oyunu var mı?", "Evet. Pet Shop Boss'ta ürünleri tarar, kart ya da nakit alır ve para üstünü doğru verirsin."),
         ("Kasiyer tutabilir miyim?", "Evet. Dükkân büyüdükçe kasiyer, raf görevlisi ve taşıyıcı tutabilirsin.")]),
    _ps("/petshopboss/pet-shop-games-iphone/", "/petshopboss/tr/evcil-hayvan-dukkani-oyunlari/",
        "Pet Shop Games for iPhone: Tycoon, Care and Decorating Compared",
        "iPhone İçin Evcil Hayvan Dükkânı Oyunları: Tycoon, Bakım ve Dekorasyon",
        "Pet shop games for iPhone come in three kinds: pet care, decorating and shop tycoon. What each offers, and where Pet Shop Boss fits.",
        "iPhone'daki evcil hayvan dükkânı oyunları üç türdür: hayvan bakımı, dekorasyon ve dükkân tycoon'u. Her birinin sunduğu ve Pet Shop Boss'un yeri.",
        "Search for pet shop games and you get three different kinds. Knowing which you want saves a lot of downloads.",
        "Evcil hayvan dükkânı oyunu ararsan üç farklı tür çıkar. Hangisini istediğini bilmek çok indirme tasarrufu sağlar.",
        [("The three kinds", {"list": [
            "Pet care games: you feed, wash and play with animals. The focus is the pets.",
            "Decorating games: you design rooms and shops. The focus is the look.",
            "Shop tycoon games: you run the business, with stock, prices, customers and staff. The focus is the work."]}),
         ("Where Pet Shop Boss fits", [
            "Pet Shop Boss is a shop tycoon in a pet shop setting, our own game. You carry boxes, stock shelves, set prices, work the checkout, hire staff and expand; you can also decorate, paint the shop and buy outfits, pets and neon signs with gems. It is not a pet care game, so do not expect to feed or train animals.",
            "It plays offline with no account, and is free to play."])],
        [("Üç tür", {"list": [
            "Hayvan bakımı oyunları: hayvanları besler, yıkar, onlarla oynarsın. Odak hayvanlardır.",
            "Dekorasyon oyunları: oda ve dükkân tasarlarsın. Odak görünümdür.",
            "Dükkân tycoon oyunları: stok, fiyat, müşteri ve elemanla işi yönetirsin. Odak iştir."]}),
         ("Pet Shop Boss nerede duruyor", [
            "Pet Shop Boss, evcil hayvan dükkânı temalı bir dükkân tycoon'u ve bizim kendi oyunumuz. Koli taşır, raf dizer, fiyat koyar, kasada çalışır, eleman tutar ve genişletirsin; ayrıca dekore eder, dükkânı boyar, elmasla kıyafet, evcil hayvan ve neon tabela alırsın. Hayvan bakımı oyunu değildir, yani hayvan beslemek ya da eğitmek yok.",
            "Hesapsız ve internetsiz oynanır, ücretsizdir."])],
        [("Is Pet Shop Boss a pet care game?", "No. It is a shop tycoon set in a pet shop: stock, prices, customers and staff. Pets appear as cosmetics you can buy with gems."),
         ("Can I decorate the pet shop?", "Yes. Place furniture, posters and planters and paint the shop in your own colours.")],
        [("Pet Shop Boss bir hayvan bakımı oyunu mu?", "Hayır. Evcil hayvan dükkânı temalı bir dükkân tycoon'u: stok, fiyat, müşteri ve eleman. Evcil hayvanlar elmasla alınan kozmetik olarak görünür."),
         ("Dükkânı dekore edebilir miyim?", "Evet. Mobilya, poster ve çiçeklik yerleştirip dükkânı kendi renklerine boyayabilirsin.")]),
    _ps("/petshopboss/supermarket-simulator-alternative-iphone/", "/petshopboss/tr/market-simulatoru-alternatifi-iphone/",
        "A Supermarket Simulator Alternative for iPhone: Hands-On Shop Work",
        "iPhone İçin Market Simülatörü Alternatifi: Elle Dükkân İşi",
        "Looking for a supermarket simulator on iPhone? Pet Shop Boss gives the same hands-on loop of stocking, pricing and checkout in a pet shop.",
        "iPhone'da market simülatörü mü arıyorsun? Pet Shop Boss aynı elle yapılan döngüyü (stok, fiyat, kasa) evcil hayvan dükkânında sunar.",
        "Supermarket simulators are best known on PC and consoles. If you want that stock-price-checkout loop in short sessions on your phone, here is what to look for and what Pet Shop Boss offers.",
        "Market simülatörleri en çok PC ve konsolda bilinir. Aynı stok-fiyat-kasa döngüsünü telefonda kısa oturumlarla istiyorsan nelere bakmalı ve Pet Shop Boss ne sunuyor.",
        [("What carries over to the phone", {"list": [
            "Ordering stock and carrying the boxes in yourself.",
            "Shelving items one at a time.",
            "Setting your own prices against the market.",
            "Working the checkout and giving change.",
            "Hiring staff and expanding the building."]}),
         ("What is different", [
            "Pet Shop Boss is an arcade-style 3D game in portrait, built for short sessions, not a full realistic simulation. It sells pet supplies rather than groceries, and the shop only runs while you play. It is free to play and works offline with no account."])],
        [("Telefona geçenler", {"list": [
            "Stok sipariş etmek ve kolileri kendin taşımak.",
            "Ürünleri tek tek dizmek.",
            "Kendi fiyatını piyasaya göre koymak.",
            "Kasada çalışıp para üstü vermek.",
            "Eleman tutmak ve binayı genişletmek."]}),
         ("Farklı olanlar", [
            "Pet Shop Boss dikey oynanan, kısa oturumlar için yapılmış arcade tarzı bir 3D oyundur; tam gerçekçi bir simülasyon değildir. Market ürünü değil evcil hayvan ürünleri satar ve dükkân yalnız sen oynarken işler. Ücretsizdir, hesapsız ve internetsiz çalışır."])],
        [("Is there a supermarket simulator for iPhone?", "Pet Shop Boss is a hands-on shop simulator for iPhone with stocking, pricing and a real checkout, set in a pet shop."),
         ("Is it as realistic as the PC games?", "No. It is arcade-style and built for short sessions on a phone.")],
        [("iPhone için market simülatörü var mı?", "Pet Shop Boss, iPhone için stok, fiyat ve gerçek kasa içeren, evcil hayvan dükkânında geçen elle oynanan bir dükkân simülatörüdür."),
         ("PC oyunları kadar gerçekçi mi?", "Hayır. Arcade tarzıdır ve telefonda kısa oturumlar için yapılmıştır.")]),
    _ps("/petshopboss/offline-tycoon-games-iphone/", "/petshopboss/tr/internetsiz-tycoon-oyunlari-iphone/",
        "Offline Tycoon Games for iPhone: No Account, No Timers",
        "iPhone İçin İnternetsiz Tycoon Oyunları: Hesapsız, Zamanlayıcısız",
        "Offline tycoon games for iPhone: what to check (account, timers, ads) and how Pet Shop Boss runs a shop with no account or connection.",
        "iPhone için internetsiz tycoon oyunları: nelere bakmalı (hesap, zamanlayıcı, reklam) ve Pet Shop Boss dükkânı hesapsız, bağlantısız nasıl işletir.",
        "Plenty of tycoon games say offline but still want a connection to start, to save or to show ads. A short checklist, and how Pet Shop Boss handles each point.",
        "Birçok tycoon oyunu internetsiz der ama başlamak, kaydetmek ya da reklam göstermek için bağlantı ister. Kısa bir liste ve Pet Shop Boss'un her madde için yaptığı.",
        [("Checklist", {"list": [
            "No account to start: Pet Shop Boss needs none.",
            "Saves on the device, with optional iCloud: yes, the shop is also kept in your own iCloud.",
            "No clock pressure: the shop runs only while you play, so nothing is lost while the app is closed.",
            "Ads only where needed: rewarded videos are optional; Game Center and iCloud are the other parts that need a connection.",
            "Optional purchases: they speed things up and never block the way."]}),
         ("Good for", [
            "Planes, commutes and spotty connections. Everything but ads, Game Center and iCloud works without a connection."])],
        [("Liste", {"list": [
            "Başlamak için hesap yok: Pet Shop Boss hiçbir hesap istemez.",
            "Cihazda kayıt, isteğe bağlı iCloud: evet, dükkân ayrıca kendi iCloud'unda tutulur.",
            "Saat baskısı yok: dükkân yalnız sen oynarken işler, uygulama kapalıyken bir şey kaybetmezsin.",
            "Reklam yalnız gerektiğinde: ödüllü videolar isteğe bağlıdır; bağlantı isteyen diğer kısımlar Game Center ve iCloud.",
            "İsteğe bağlı satın almalar: işleri hızlandırır, yolu kapatmaz."]}),
         ("Şunlar için iyi", [
            "Uçak, yolculuk ve zayıf bağlantı. Reklamlar, Game Center ve iCloud dışında her şey bağlantısız çalışır."])],
        [("Can I play Pet Shop Boss without internet?", "Yes. You need no account and no connection to run the shop; ads, Game Center and iCloud need one."),
         ("Does it have timers?", "No. The shop only runs while you play it.")],
        [("Pet Shop Boss'u internetsiz oynayabilir miyim?", "Evet. Dükkânı yönetmek için hesap ya da bağlantı gerekmez; reklamlar, Game Center ve iCloud bağlantı ister."),
         ("Zamanlayıcı var mı?", "Hayır. Dükkân yalnız sen oynarken işler.")]),
]
EXTRA += PS_MORE

EXTRA += __import__("runpy").run_path(os.path.join(ROOT, "tools", "petshopboss_guides.py"))["GUIDES"]
for _t in EXTRA:
    if _t["app"] == "petshopboss":
        _t.setdefault("img", {"petshopboss/cashier-game-iphone": "kasa", "tips": "dukkan", "petshopboss/prices-staff-and-unlocks": "personel",
                              "petshopboss/products-and-unlock-levels": "seviye"}.get(_t["key"], "dukkan"))

PC_LANGS_TR = "İngilizce, Türkçe, Almanca, Fransızca, İspanyolca, İtalyanca, Portekizce (Brezilya), Felemenkçe, İsveççe, Danca, Norveççe, Fince, Lehçe, Rusça, Japonca, Korece, Çince (Basit ve Geleneksel), Endonezce, Tayca, Vietnamca, Arapça ve İbranice"
PC_NEW = [
    dict(app="pyramidcraft", key="faq", langs={
        "en": dict(path="/pyramidcraft/faq/",
                   title="Pyramid Craft FAQ: Price, Ads, Offline, iPad, Workers, Friends and Languages",
                   desc="Plain answers about Pyramid Craft: Brick Builder, an offline pyramid building game for iPhone and iPad: price, ads, offline play, workers, saves and more.",
                   intro=["Pyramid Craft: Brick Builder is a first-person pyramid building game for iPhone and iPad. You dig Nile mud, mould and "
                          "dry bricks and lay every layer of a monument yourself. Here are short answers to the questions people ask most. "
                          "If yours is missing, write to hyapps@outlook.com: the developer answers every message."],
                   sections=[("Pyramid Craft at a glance", {"list": [
                       "Genre: first-person building and automation game set in ancient Egypt.",
                       "Monuments: Mudbrick Tomb (1,240 bricks), Sky Stairway (5,456) and the Great Pyramid (26,235), then a building of your own design.",
                       "Hand work to a working site: ramps, a hand cart, workers with jobs, water wheels and conveyor belts.",
                       "Mastery tree: every brick you lay earns mastery for stronger arms, faster drying and bigger loads.",
                       "Companions: more than 20 animals walk with you; visit your Game Center friends' worlds.",
                       "Controls: one stick to walk, one big button to work; played in landscape.",
                       "Devices: iPhone and iPad, iOS 18 or later.",
                       "Offline: yes, no account needed, no timers.",
                       "Price model: free to play; the whole Mudbrick Tomb is free. Optional purchases: the full game, Deluxe and gold.",
                       "Languages: 23, following your device language."]}),
                       ],
                   faq=[("Is Pyramid Craft free?",
                         "Yes. The whole Mudbrick Tomb is free. The full game, a one-time purchase, opens the other monuments and removes ads. Deluxe adds every companion and a few extras, and gold for hiring more workers is optional."),
                        ("Does it have ads?",
                         "Without the full game, a short ad may show at a break, at most about once every ten minutes and never in the middle of an action. The full game removes them."),
                        ("What does the full game include?",
                         "It opens the Sky Stairway and the Great Pyramid and removes ads. Check the App Store page for the current price; it is a one-time purchase, not a subscription."),
                        ("Does it work without internet?",
                         "Yes. You need no account and no connection to build. Ads, Game Center (leaderboards, achievements and visiting friends) and iCloud backup need a connection."),
                        ("Does the game go on while it is closed?",
                         "No. Nothing happens while the game is closed; you carry on exactly where you left off."),
                        ("How do I play?",
                         "Walk with the stick on the left and look around by dragging on the right side of the screen. The big button does whatever you are looking at: dig mud, pour it into a mould, take dry bricks, lay them."),
                        ("How many bricks do the monuments need?",
                         "1,240 for the Mudbrick Tomb, 5,456 for the stepped Sky Stairway and 26,235 for the Great Pyramid. After that you can design a building of your own, layer by layer."),
                        ("How do workers work?",
                         "Pick workers at the market, name them and give them jobs: diggers, moulders, wheel turners and masons. Water wheels and conveyor belts later automate the mud and the moulds."),
                        ("Can I visit friends?",
                         "Yes. Walk round your Game Center friends' worlds and see what they have built."),
                        ("I got stuck. What can I do?",
                         "Jump up one brick with the Jump button. If you are boxed in by your own buildings, open Build and take one down with Remove."),
                        ("Does it work on iPad?",
                         "Yes. Pyramid Craft runs on iPhone and iPad with iOS 18 or later, in landscape."),
                        ("Will my progress move to a new phone?",
                         "Yes. The game keeps a backup in your own iCloud. Sign in with the same Apple Account on the new device."),
                        ("Which languages does it support?",
                         "23: " + PS_LANGS + "."),
                        ("Does it track me?",
                         "There is no account. Before ads start, the game shows Apple's tracking prompt once; if you say no, ads are simply less personalized and the game works the same. Anonymous statistics help us fix problems. The privacy policy explains everything."),
                        ("Is it suitable for children?",
                         "It has no violence, no chat and no account. It has optional purchases and occasional ads at breaks, which Screen Time and Ask to Buy can limit."),
                        ("Is there a game like How They Built the Pyramids for iPhone?",
                         "Pyramid Craft is a similar kind of game for iPhone and iPad: first-person brick making, laying a pyramid layer by layer and automating the work. How They Built the Pyramids is a separate PC game on Steam by Pattez Games and offers online co-op; Pyramid Craft is single-player and by a different studio."),
                        ("How do I contact you?",
                         "Write to hyapps@outlook.com. The developer reads and answers every message.")]),
        "tr": dict(path="/pyramidcraft/tr/sss/",
                   title="Pyramid Craft SSS: Fiyat, Reklam, İnternetsiz, iPad, İşçiler, Arkadaşlar ve Diller",
                   desc="Pyramid Craft hakkında sade cevaplar: iPhone ve iPad için internetsiz piramit inşa oyunu. Fiyat, reklam, internetsiz oyun, işçiler, kayıt ve fazlası.",
                   intro=["Pyramid Craft: Brick Builder, iPhone ve iPad için birinci şahıs bir piramit inşa oyunu. Nil'den çamur çıkarır, tuğlaları "
                          "kalıplayıp kurutur ve bir anıtın her katmanını kendin örersin. En çok sorulan soruların kısa cevapları burada. "
                          "Seninki yoksa hyapps@outlook.com adresine yaz: geliştirici her mesaja cevap verir."],
                   sections=[("Bir bakışta Pyramid Craft", {"list": [
                       "Tür: antik Mısır'da geçen birinci şahıs inşa ve otomasyon oyunu.",
                       "Anıtlar: Kerpiç Mezar (1.240 tuğla), Gökyüzü Merdiveni (5.456) ve Büyük Piramit (26.235); sonra kendi tasarladığın bir bina.",
                       "El işinden işleyen şantiyeye: rampalar, el arabası, görevli işçiler, su çarkları ve bantlar.",
                       "Ustalık ağacı: koyduğun her tuğla ustalık kazandırır; güçlü kollar, hızlı kuruma, büyük yükler.",
                       "Yol arkadaşları: 20'den fazla hayvan seninle yürür; Game Center arkadaşlarının dünyalarını gezebilirsin.",
                       "Kontroller: yürümek için bir çubuk, çalışmak için bir büyük düğme; yatay oynanır.",
                       "Cihazlar: iPhone ve iPad, iOS 18 ve sonrası.",
                       "İnternetsiz: evet, hesap gerekmez, zamanlayıcı yok.",
                       "Fiyat modeli: ücretsiz; Kerpiç Mezar'ın tamamı ücretsiz. İsteğe bağlı satın almalar: tam sürüm, Deluxe ve altın.",
                       "Diller: 23, cihaz dilini izler."]}),
                       ],
                   faq=[("Pyramid Craft ücretsiz mi?",
                         "Evet. Kerpiç Mezar'ın tamamı ücretsiz. Tek seferlik tam sürüm diğer anıtları açar ve reklamları kaldırır. Deluxe bütün yol arkadaşlarını ve birkaç ekstrayı ekler; daha çok işçi için altın isteğe bağlıdır."),
                        ("Reklam var mı?",
                         "Tam sürüm olmadan bir molada en fazla yaklaşık on dakikada bir kısa bir reklam çıkabilir; asla bir işin ortasında değil. Tam sürüm reklamları kaldırır."),
                        ("Tam sürümde ne var?",
                         "Gökyüzü Merdiveni'ni ve Büyük Piramit'i açar, reklamları kaldırır. Güncel fiyat için App Store sayfasına bak; tek seferlik bir satın almadır, abonelik değil."),
                        ("İnternetsiz oynanır mı?",
                         "Evet. İnşa etmek için hesap ya da bağlantı gerekmez. Reklamlar, Game Center (sıralamalar, başarımlar ve arkadaş ziyareti) ve iCloud yedeği bağlantı ister."),
                        ("Oyun kapalıyken devam eder mi?",
                         "Hayır. Oyun kapalıyken hiçbir şey ilerlemez; bıraktığın yerden aynen devam edersin."),
                        ("Nasıl oynanır?",
                         "Soldaki çubukla yürü, ekranın sağ tarafını sürükleyerek etrafına bak. Büyük düğme baktığın şeyle ilgili işi yapar: çamur al, kalıba dök, kuru tuğlayı al, yerine koy."),
                        ("Anıtlar kaç tuğla istiyor?",
                         "Kerpiç Mezar 1.240, basamaklı Gökyüzü Merdiveni 5.456, Büyük Piramit 26.235. Sonra katman katman kendi binanı tasarlayabilirsin."),
                        ("İşçiler nasıl çalışır?",
                         "Pazarda işçi seç, adlandır ve görev ver: çamurcu, kalıpçı, çark döndürücü, duvarcı. Su çarkları ve bantlar sonra çamuru ve kalıpları otomatikleştirir."),
                        ("Arkadaşlarımı ziyaret edebilir miyim?",
                         "Evet. Game Center arkadaşlarının dünyalarını gezip yaptıklarını görebilirsin."),
                        ("Bir yerde sıkıştım, ne yapabilirim?",
                         "Zıpla düğmesiyle bir tuğla yukarı çıkabilirsin. Kendi binaların arasında kaldıysan Kur'u aç ve Sök ile birini kaldır."),
                        ("iPad'de çalışır mı?",
                         "Evet. Pyramid Craft, iOS 18 ve sonrasıyla iPhone ve iPad'de yatay çalışır."),
                        ("İlerlemem yeni telefonuma geçer mi?",
                         "Evet. Oyun kendi iCloud'unda bir yedek tutar. Yeni cihazda aynı Apple Hesabı ile giriş yap."),
                        ("Hangi dilleri destekliyor?",
                         "23 dil: " + PC_LANGS_TR + "."),
                        ("Beni izliyor mu?",
                         "Hesap yok. Reklamlar başlamadan önce oyun Apple'ın izleme penceresini bir kez gösterir; hayır dersen reklamlar yalnız daha az kişiselleştirilir, oyun aynı çalışır. Anonim istatistikler sorunları düzeltmemize yardım eder. Gizlilik politikası hepsini anlatır."),
                        ("Çocuklar için uygun mu?",
                         "Şiddet, sohbet ve hesap yok. Ekran Süresi ve Satın Alma İzni ile sınırlanabilen isteğe bağlı satın almalar ve molalarda ara sıra reklam var."),
                        ("iPhone'da How They Built the Pyramids benzeri bir oyun var mı?",
                         "Pyramid Craft, iPhone ve iPad için benzer türde bir oyun: birinci şahıs tuğla yapımı, katman katman piramit ve işi otomatikleştirme. How They Built the Pyramids, Pattez Games'in Steam'deki ayrı bir PC oyunu ve çevrimiçi birlikte oynanır; Pyramid Craft tek kişiliktir ve başka bir stüdyonundur."),
                        ("Size nasıl ulaşırım?",
                         "hyapps@outlook.com adresine yaz. Geliştirici her mesajı okur ve cevaplar.")]),
    }),
    dict(app="pyramidcraft", key="compare", langs={
        "en": dict(path="/pyramidcraft/best-pyramid-building-games-iphone/",
                   title="Best Pyramid and Building Games for iPhone: How to Choose",
                   desc="How to choose a pyramid or building game for iPhone and iPad: hands-on or idle, offline play, ads, and where Pyramid Craft fits.",
                   intro=["Ancient Egypt and construction games on iPhone range from quick tap-and-wait builders to slow first-person craft. "
                          "Here is a short checklist, and where our own game, Pyramid Craft, fits."],
                   sections=[("What to check", {"list": [
                       "Do you do the building yourself? In some games you tap a build button; in others you carry every brick and place it.",
                       "Is there real automation? Workers, water wheels and conveyor belts should replace hand work step by step.",
                       "Does it need an account or a connection?",
                       "Are there timers? Waiting for a build to finish is different from a game that only moves when you do.",
                       "How are ads handled? Look for a one-time purchase that removes them and no ads in the middle of an action.",
                       "Is there an ending? Check what the final monument is and whether you can build something of your own afterwards."]}),
                       ("Where Pyramid Craft fits", [
                           "Pyramid Craft is our own game, so take this as one honest option, not a ranking. It is a first-person pyramid builder: you dig Nile mud, mould and sun-dry bricks and lay three monuments layer by layer, from a mudbrick tomb to the Great Pyramid, then design a building of your own.",
                           "It grows from hand work into a site with ramps, a hand cart, workers with jobs, water wheels and conveyor belts, plus a mastery tree. It plays offline with no account and no timers, on iPhone and iPad. The Mudbrick Tomb is free; the full game is a one-time purchase that opens the other monuments and removes ads."]),
                       ("Who should pick something else", [
                           "If you want a city builder with a map of buildings and citizens, look at city-building games. If you want a strict historical simulation, a PC game will go deeper. For a calm brick-laying game with a story, try our Brickhaven."]),
                       ],
                   faq=[("What is the best pyramid building game for iPhone?",
                         "It depends on what you like. For a hands-on, first-person build with automation and no timers, try Pyramid Craft."),
                        ("Are there pyramid building games that work offline?",
                         "Yes. Pyramid Craft needs no account and no connection to build."),
                        ("Is there a building game with automation?",
                         "Yes. In Pyramid Craft workers, water wheels and conveyor belts take over the digging and moulding as your site grows.")]),
        "tr": dict(path="/pyramidcraft/tr/en-iyi-piramit-insa-oyunlari-iphone/",
                   title="iPhone İçin En İyi Piramit ve İnşa Oyunları: Nasıl Seçilir",
                   desc="iPhone ve iPad için piramit ya da inşa oyunu nasıl seçilir: elle mi idle mı, internetsiz oyun, reklamlar ve Pyramid Craft'ın yeri.",
                   intro=["iPhone'daki antik Mısır ve inşa oyunları hızlı dokun-bekle yapıcılardan yavaş birinci şahıs işçiliğe kadar değişir. "
                          "İşte kısa bir kontrol listesi ve kendi oyunumuz Pyramid Craft'ın bu listedeki yeri."],
                   sections=[("Nelere bakmalı", {"list": [
                       "İnşayı kendin mi yapıyorsun? Bazı oyunlarda bir kur düğmesine basarsın; bazılarında her tuğlayı taşır ve yerleştirirsin.",
                       "Gerçek otomasyon var mı? İşçiler, su çarkları ve bantlar el işinin yerini adım adım almalı.",
                       "Hesap ya da bağlantı gerekiyor mu?",
                       "Zamanlayıcı var mı? İnşaatın bitmesini beklemek, yalnız sen hareket edince ilerleyen bir oyundan farklıdır.",
                       "Reklamlar nasıl? Onları kaldıran tek seferlik bir satın almaya ve iş ortasında reklam çıkmamasına bak.",
                       "Bir sonu var mı? Son anıtın ne olduğuna ve sonra kendi bir şeyini kurup kuramadığına bak."]}),
                       ("Pyramid Craft nerede duruyor", [
                           "Pyramid Craft bizim kendi oyunumuz; bunu sıralama değil, dürüst bir seçenek olarak oku. Birinci şahıs bir piramit yapıcısı: Nil'den çamur çıkarır, tuğlayı kalıplayıp güneşte kurutur ve kerpiç mezardan Büyük Piramit'e üç anıtı katman katman örersin; sonra kendi binanı tasarlarsın.",
                           "El işinden rampalı, el arabalı, görevli işçili, su çarklı ve bantlı bir şantiyeye, bir de ustalık ağacına dönüşür. iPhone ve iPad'de hesapsız, internetsiz ve zamanlayıcısız oynanır. Kerpiç Mezar ücretsiz; tam sürüm diğer anıtları açan ve reklamları kaldıran tek seferlik bir satın almadır."]),
                       ("Başka bir şeyi kimler seçmeli", [
                           "Bina ve vatandaş haritalı bir şehir kurucu istiyorsan şehir kurma oyunlarına bak. Sıkı bir tarihî simülasyon istiyorsan PC oyunları daha derine iner. Hikâyeli sakin bir tuğla örme oyunu için Brickhaven'ı dene."]),
                       ],
                   faq=[("iPhone için en iyi piramit inşa oyunu hangisi?",
                         "Neyi sevdiğine bağlı. Elle yapılan, birinci şahıs, otomasyonlu ve zamanlayıcısız bir inşa için Pyramid Craft'ı dene."),
                        ("İnternetsiz piramit inşa oyunu var mı?",
                         "Evet. Pyramid Craft'ta inşa etmek için hesap ya da bağlantı gerekmez."),
                        ("Otomasyonlu bir inşa oyunu var mı?",
                         "Evet. Pyramid Craft'ta şantiye büyüdükçe işçiler, su çarkları ve bantlar kazı ve kalıplamayı devralır.")]),
    }),
]
PC_STEAM = "https://store.steampowered.com/app/5458210/"
PC_NEW += [  # people who look for the PC game on a phone (2026-12-21); facts from its Steam page and the App Store
    dict(app="pyramidcraft", key="similar", img="anit", langs={
        "en": dict(path="/pyramidcraft/games-like-how-they-built-the-pyramids/",
                   alt="Laying the Mudbrick Tomb in Pyramid Craft on iPhone",
                   title="Games Like How They Built the Pyramids for iPhone and iPad",
                   desc="How They Built the Pyramids is a Windows game on Steam. Here is what to play on iPhone and iPad instead, and how Pyramid Craft compares.",
                   intro=["How They Built the Pyramids is a co-op building game by Pattez Games, released on Steam for Windows in November 2026. "
                          "Its Steam page lists no iPhone, iPad, Android or Mac version (checked in December 2026).",
                          "If you want that kind of game on a phone or tablet, the closest match we know is Pyramid Craft: Brick Builder. It is our own game, "
                          "so read this as a comparison by its developer. It is a separate game by a different studio: not a port, and not connected to Pattez Games."],
                   sections=[("The two games side by side", {"table": [
                       ["", "How They Built the Pyramids", "Pyramid Craft: Brick Builder"],
                       ["Made by", "Pattez Games", "HY Apps"],
                       ["Plays on", "Windows PC (Steam)", "iPhone and iPad, iOS 18 or later (App Store)"],
                       ["Players", "1 to 8, online co-op", "Single-player; you can visit Game Center friends' worlds"],
                       ["Core loop", "Make bricks from Nile clay, get them up the pyramid, automate", "Dig Nile mud, mould and sun-dry bricks, lay them by hand, automate"],
                       ["What you build", "One giant pyramid of 23,426 blocks in 26 layers, then monuments", "Three monuments of 1,240, 5,456 and 26,235 bricks, then a building of your own design"],
                       ["Helpers", "Shabti you hire, machines", "Workers with jobs, water wheels, conveyor belts, ramps, a hand cart"],
                       ["Mood", "Chaotic and silly with friends", "Calm, no timers"],
                       ["Offline", "Has a single-player mode", "Yes, with no account"],
                       ["Price model", "Paid game", "Free to start; one-time purchase for the other monuments"]]}),
                       ("Pick the PC game if", {"list": [
                           "You have a Windows PC and want to play together with friends in the same world.",
                           "You enjoy physics chaos: throwing bricks and launching each other."]}),
                       ("Pick Pyramid Craft if", {"list": [
                           "You want to build a pyramid brick by brick in first person on an iPhone or iPad.",
                           "You like going from hand work to an automated site, at your own pace and without a connection.",
                           "You want to design your own building once the pyramids are done."]}),
                       ("Other ancient Egypt games on iPhone", {"list": [
                           "Egypt: Old Kingdom: a turn from building to strategy. You develop Memphis, manage resources and neighbours and raise the Great Pyramids; plays offline.",
                           "Tiny Pharaoh: Pixel Strategy: a small real-time strategy game where you build a town and work towards pyramids and the Sphinx.",
                           "Brickhaven: Cozy Brick Builder: also ours. No Egypt here, but the same hands-on brick laying in a seaside town."]}),
                       ("Where to find them", {"html": f'<p>The PC game: <a href="{PC_STEAM}" rel="noopener">How They Built the Pyramids on Steam</a>. '
                           'The iPhone and iPad game: <a href="/pyramidcraft/">Pyramid Craft</a>.</p>'}),
                       ],
                   faq=[("Is How They Built the Pyramids on iPhone or iPad?",
                         "Its Steam page lists Windows only, and we know of no iPhone or iPad version as of December 2026. A similar game on the App Store is Pyramid Craft: Brick Builder, made by a different studio."),
                        ("What is the closest game to How They Built the Pyramids on mobile?",
                         "On iPhone and iPad, Pyramid Craft: Brick Builder has a very similar loop: first-person brick making by the Nile, laying a pyramid layer by layer, then workers, water wheels and conveyor belts. It is single-player. We make it, so we are not neutral."),
                        ("Is Pyramid Craft made by the same developer?",
                         "No. Pyramid Craft is by HY Apps, How They Built the Pyramids is by Pattez Games. The two are not connected."),
                        ("Can I play Pyramid Craft in co-op?",
                         "No. You build alone, with hired workers, and can visit your Game Center friends' worlds. For real co-op, choose the PC game."),
                        ("Is Pyramid Craft on Android?",
                         "No. It is for iPhone and iPad only.")]),
        "tr": dict(path="/pyramidcraft/tr/how-they-built-the-pyramids-benzeri-oyunlar/",
                   alt="Pyramid Craft'ta Kerpiç Mezar'ı örmek (iPhone)",
                   title="How They Built the Pyramids Benzeri Oyunlar (iPhone ve iPad)",
                   desc="How They Built the Pyramids, Steam'de bir Windows oyunu. iPhone ve iPad'de yerine ne oynanır, Pyramid Craft ile farkları neler?",
                   intro=["How They Built the Pyramids, Pattez Games'in Kasım 2026'da Steam'de Windows için çıkardığı, arkadaşlarla oynanan bir piramit yapma oyunu. "
                          "Steam sayfasında iPhone, iPad, Android ya da Mac sürümü görünmüyor (Aralık 2026'da bakıldı).",
                          "Bu tarz bir oyunu telefonda ya da tablette arıyorsan bildiğimiz en yakın seçenek Pyramid Craft: Brick Builder. Bu bizim kendi oyunumuz, "
                          "yani karşılaştırmayı geliştiricisinden okuyorsun. Başka bir stüdyonun ayrı bir oyunu: o oyunun mobil sürümü değil ve Pattez Games ile bağlantısı yok."],
                   sections=[("İki oyun yan yana", {"table": [
                       ["", "How They Built the Pyramids", "Pyramid Craft: Brick Builder"],
                       ["Yapan", "Pattez Games", "HY Apps"],
                       ["Nerede oynanır", "Windows PC (Steam)", "iPhone ve iPad, iOS 18 ve üstü (App Store)"],
                       ["Oyuncu sayısı", "1–8 kişi, çevrimiçi birlikte", "Tek kişilik; Game Center arkadaşlarının dünyasını gezebilirsin"],
                       ["Oynanış", "Nil kilinden tuğla yap, piramide çıkar, otomatikleştir", "Nil çamurunu kaz, tuğlayı kalıpla ve güneşte kurut, elle ör, otomatikleştir"],
                       ["Ne inşa edilir", "26 katmanlı, 23.426 blokluk dev bir piramit, sonra anıtlar", "1.240, 5.456 ve 26.235 tuğlalık üç anıt, sonra kendi tasarladığın bina"],
                       ["Yardımcılar", "Kiralanan Şabtiler, makineler", "Görevli işçiler, su çarkları, bantlar, rampalar, el arabası"],
                       ["Hava", "Arkadaşlarla kaotik ve komik", "Sakin, zamanlayıcı yok"],
                       ["İnternetsiz", "Tek kişilik modu var", "Evet, hesap da gerekmez"],
                       ["Ücret", "Ücretli oyun", "Ücretsiz başlanır; diğer anıtlar tek seferlik satın alma"]]}),
                       ("PC oyununu seç", {"list": [
                           "Windows bilgisayarın varsa ve arkadaşlarınla aynı dünyada oynamak istiyorsan.",
                           "Tuğla fırlatmak, birbirini havaya uçurmak gibi fizik karmaşasını seviyorsan."]}),
                       ("Pyramid Craft'ı seç", {"list": [
                           "iPhone ya da iPad'de birinci şahıs gözünden, tuğla tuğla piramit yapmak istiyorsan.",
                           "El işinden otomatik bir şantiyeye kendi hızında ve internetsiz geçmeyi seviyorsan.",
                           "Piramitler bitince kendi binanı tasarlamak istiyorsan."]}),
                       ("iPhone'daki diğer antik Mısır oyunları", {"list": [
                           "Egypt: Old Kingdom: inşadan çok strateji. Memfis'i geliştirir, kaynakları ve komşuları yönetir, Büyük Piramitleri yükseltirsin; internetsiz oynanır.",
                           "Tiny Pharaoh: Pixel Strategy: kasaba kurup piramitlere ve Sfenks'e doğru ilerlediğin küçük bir gerçek zamanlı strateji oyunu.",
                           "Brickhaven: Cozy Brick Builder: bu da bizim. Mısır yok, ama aynı elle tuğla örme işi bir sahil kasabasında."]}),
                       ("Nereden bulunur", {"html": f'<p>PC oyunu: <a href="{PC_STEAM}" rel="noopener">Steam\'de How They Built the Pyramids</a>. '
                           'iPhone ve iPad oyunu: <a href="/pyramidcraft/tr/">Pyramid Craft</a>.</p>'}),
                       ],
                   faq=[("How They Built the Pyramids telefonda var mı?",
                         "Steam sayfasında yalnız Windows görünüyor; Aralık 2026 itibarıyla bildiğimiz bir iPhone ya da iPad sürümü yok. App Store'da benzer bir oyun, başka bir stüdyonun yaptığı Pyramid Craft: Brick Builder."),
                        ("How They Built the Pyramids'e en çok benzeyen mobil oyun hangisi?",
                         "iPhone ve iPad'de Pyramid Craft: Brick Builder çok benzer bir oynanış sunar: Nil kıyısında birinci şahıs tuğla yapımı, katman katman piramit, sonra işçiler, su çarkları ve bantlar. Tek kişiliktir. Oyunu biz yapıyoruz, yani tarafsız değiliz."),
                        ("Pyramid Craft'ı aynı geliştirici mi yaptı?",
                         "Hayır. Pyramid Craft HY Apps'in, How They Built the Pyramids Pattez Games'in oyunu. Aralarında bağlantı yok."),
                        ("Pyramid Craft arkadaşlarla birlikte oynanır mı?",
                         "Hayır. Kiraladığın işçilerle tek başına inşa eder, Game Center arkadaşlarının dünyasını gezebilirsin. Birlikte oynamak için PC oyununu seç."),
                        ("Pyramid Craft Android'de var mı?",
                         "Hayır. Yalnız iPhone ve iPad için.")]),
    }),
]
EXTRA += PC_NEW
EXTRA += __import__("runpy").run_path(os.path.join(ROOT, "tools", "millionlemons_guides.py"))["GUIDES"]
EXTRA += __import__("runpy").run_path(os.path.join(ROOT, "tools", "antvale_guides.py"))["GUIDES"]
EXTRA += __import__("runpy").run_path(os.path.join(ROOT, "tools", "untanglethecables_guides.py"))["GUIDES"]

EXTRA_RELATED = {  # existing guides of each app, shown under the new pages
    "brickhaven": {lang: [(BG[lang][k][1].split(":")[0], BG[lang][k][0]) for k in ("cozy", "tips", "buildings", "design")] for lang in ("en", "tr")},
    "glowfly": {lang: [(GG[lang][k][1].split(":")[0], GG[lang][k][0]) for k in ("idle", "offline", "tips")] for lang in ("en", "tr")},
    "birbdoku": {lang: [(BIRB_PLAY[lang][1].split(":")[0], BIRB_PLAY[lang][0])] + [(BDG[lang][k][1].split(":")[0], BDG[lang][k][0]) for k in ("rules", "strategy", "alt")] for lang in ("en", "tr")},
    "pyramidcraft": {"en": [("An offline pyramid building game for iPhone", "/pyramidcraft/pyramid-building-game/"), ("Pyramid Craft beginner's guide", "/pyramidcraft/beginners-guide/"),
                            ("How were the pyramids built?", "/pyramidcraft/how-were-the-pyramids-built/")],
                     "tr": [("iPhone için internetsiz piramit yapma oyunu", "/pyramidcraft/tr/piramit-yapma-oyunu/"), ("Pyramid Craft başlangıç rehberi", "/pyramidcraft/tr/baslangic-rehberi/"),
                            ("Piramitler nasıl yapıldı?", "/pyramidcraft/tr/piramitler-nasil-yapildi/")]},
    "untanglethecables": {"en": [("Untangle the Cables home", "/untanglethecables/")], "tr": [("Untangle the Cables ana sayfa", "/untanglethecables/tr/")]},
    "antvale": {"en": [("Antvale home", "/antvale/")], "tr": [("Antvale ana sayfa", "/antvale/tr/")]},
    "millionlemons": {"en": [("Million Lemons home", "/millionlemons/")], "tr": [("Million Lemons ana sayfa", "/millionlemons/tr/")]},
    "petshopboss": {"en": [("Pet Shop Boss home", "/petshopboss/")], "tr": [("Pet Shop Boss ana sayfa", "/petshopboss/tr/")]},
    "piecefully": {"en": [("Piecefully home", "/piecefully/")], "tr": [("Piecefully ana sayfa", "/piecefully/tr/")]},
    "quickwits": {lang: [(QG[lang][k][1].split(":")[0], QG[lang][k][0]) for k in ("phone", "reaction", "group")] for lang in ("en", "tr")},
    "besmele": {"en": [("How prayer times are calculated", "/besmele/en/how-prayer-times-are-calculated/"),
                       ("How to find the Qibla direction", "/besmele/en/how-to-find-qibla/")],
                "tr": [("Namaz vakitleri nasıl hesaplanır?", "/besmele/namaz-vakitleri-nasil-hesaplanir/"),
                       ("Kıble yönü nasıl bulunur?", "/besmele/kible-nasil-bulunur/")]},
}
EXTRA_IMG = {"untanglethecables": lambda lang, name: (f"/untanglethecables/img/{name}.jpg", 1200, 552),
             "antvale": lambda lang, name: (f"/antvale/img/{name}.jpg", 603, 1311),
             "millionlemons": lambda lang, name: (f"/millionlemons/img/{name}.jpg", 1200, 552),
             "petshopboss": lambda lang, name: (f"/petshopboss/img/{lang}-shot-{name}.jpg", 460, 1000),
             "pyramidcraft": lambda lang, name: (f"/pyramidcraft/img/{lang}-{name}.jpg", 1200, 552),
             "brickhaven": lambda lang, name: (f"/brickhaven/img/{lang}-{name}.jpg", 720, 480),
             "glowfly": lambda lang, name: (f"/glowfly/img/{name}.jpg", 600, 900),
             "birbdoku": lambda lang, name: (f"/birbdoku/img/shots/{lang}-{name}.jpg", 540, 1173),
             "piecefully": lambda lang, name: (f"/piecefully/img/{lang}-{name}.jpg", 600, 1303),
             "quickwits": lambda lang, name: (f"/quickwits/img/{lang}-{name}.jpg", 500, 1086)}
EXTRA_HOME = {"brickhaven": BG, "glowfly": GG, "birbdoku": BDG, "quickwits": QG}
EXTRA_MORE = {"en": "More guides", "tr": "Diğer rehberler"}
EXTRA_Q = {"en": "Questions", "tr": "Sorular"}


def compare_table(rows):
    """First row = column heads, first column = row heads. Scrolls sideways on a narrow phone."""
    cell = 'style="text-align:left;vertical-align:top;padding:8px 10px;border-bottom:1px solid rgba(128,128,128,.35)"'
    head = "".join(f'<th scope="col" {cell}>{ESC(c)}</th>' for c in rows[0])
    body = "".join(f'<tr><th scope="row" {cell}>{ESC(r[0])}</th>' + "".join(f"<td {cell}>{ESC(c)}</td>" for c in r[1:]) + "</tr>" for r in rows[1:])
    return ('  <div style="overflow-x:auto"><table style="border-collapse:collapse;min-width:520px;font-size:.95em">'
            f"<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>\n")


def build_extra_guides():
    for t in EXTRA:
        app = t["app"]
        for lang, g in t["langs"].items():
            alts = {l: x["path"] for l, x in t["langs"].items()}
            body = f'  <h1>{ESC(g["title"])}</h1>\n  <p class="intro">{ESC(g["desc"])}</p>\n'
            body += paras(*[ESC(p) for p in g["intro"]]) + "\n"
            if t.get("img") and app in EXTRA_IMG:
                src, w, h = EXTRA_IMG[app](lang, t["img"])
                body += f'  <img class="shot" src="{src}" alt="{ESC(g.get("alt", g["title"]))}" width="{w}" height="{h}" loading="lazy">\n'
            for head, content in g["sections"]:
                body += f"  <h2>{ESC(head)}</h2>\n"
                if isinstance(content, dict) and "html" in content:
                    body += f"  {content['html']}\n"
                elif isinstance(content, dict) and "table" in content:
                    body += compare_table(content["table"])
                elif isinstance(content, dict):
                    body += "  <ul>" + "".join(f"<li>{ESC(x)}</li>" for x in content["list"]) + "</ul>\n"
                else:
                    body += paras(*[ESC(p) for p in content]) + "\n"
            body += f"  <h2>{EXTRA_Q[lang]}</h2>\n" + "".join(f"  <h3>{ESC(q)}</h3>\n  <p>{ESC(a)}</p>\n" for q, a in g["faq"])
            siblings = [(x["langs"][lang]["title"].split(":")[0], x["langs"][lang]["path"]) for x in EXTRA if x["app"] == app and x is not t]
            body += related(EXTRA_MORE[lang], siblings + EXTRA_RELATED[app][lang])
            schema = [{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faq"]]}]
            if g.get("items"):
                schema.append({"@context": "https://schema.org", "@type": "ItemList", "name": g["title"], "itemListElement": [
                    {"@type": "ListItem", "position": i + 1, "name": n} for i, n in enumerate(g["items"])]})
            home = EXTRA_HOME[app][lang]["home"] if app in EXTRA_HOME else (APPS[app]["name"][lang], APPS[app]["home"][lang])
            html_ = page(app, lang, g["path"], alts, g["title"], g["desc"], body, [home, (g["title"], g["path"])], schema=schema[0])
            if len(schema) > 1:  # page() takes one extra schema; add the ItemList next to it
                html_ = html_.replace("</script>\n  " + ANALYTICS, "</script>\n  " + f'<script type="application/ld+json">{json.dumps(schema[1], ensure_ascii=False)}</script>\n  ' + ANALYTICS, 1)
            write(g["path"], html_)



# ---------------------------------------------------------------- Pyramid Craft guides (2026-11-21)

PG = {
    "en": dict(home=("Pyramid Craft", "/pyramidcraft/"), related="More about Pyramid Craft",
               game=("/pyramidcraft/pyramid-building-game/", "An offline pyramid building game for iPhone",
                     "Pyramid Craft lets you build the pyramids of ancient Egypt yourself: dig Nile mud, mould and dry bricks, carry them up and lay three monuments layer by layer. Fully offline."),
               tips=("/pyramidcraft/beginners-guide/", "Pyramid Craft beginner's guide: 10 tips",
                     "Ten tips for your first hour in Pyramid Craft: from the first mud brick to ramps, stores, workers and water wheels."),
               history=("/pyramidcraft/how-were-the-pyramids-built/", "How were the pyramids built? Bricks, ramps and workers",
                        "What we know about how the Egyptians built their pyramids: mud brick and stone, ramps, sledges, the Nile and the paid workers who did it, and how Pyramid Craft turns it into a game.")),
    "tr": dict(home=("Pyramid Craft", "/pyramidcraft/tr/"), related="Pyramid Craft hakkında daha fazlası",
               game=("/pyramidcraft/tr/piramit-yapma-oyunu/", "iPhone için internetsiz piramit yapma oyunu",
                     "Pyramid Craft'ta antik Mısır piramitlerini kendin inşa edersin: Nil'den çamur çıkar, tuğlaları kalıpla ve kurut, yukarı taşı ve üç anıtı katman katman ör. Tamamen internetsiz."),
               tips=("/pyramidcraft/tr/baslangic-rehberi/", "Pyramid Craft başlangıç rehberi: 10 ipucu",
                     "Pyramid Craft'taki ilk saatin için on ipucu: ilk kerpiçten rampalara, depolara, işçilere ve su çarklarına."),
               history=("/pyramidcraft/tr/piramitler-nasil-yapildi/", "Piramitler nasıl yapıldı? Tuğla, rampa ve işçiler",
                        "Mısırlıların piramitleri nasıl yaptığına dair bildiklerimiz: kerpiç ve taş, rampalar, kızaklar, Nil ve bu işi yapan ücretli işçiler; Pyramid Craft bunu nasıl oyuna çeviriyor.")),
}


def build_pyramidcraft_guides():
    for lang in ("en", "tr"):
        g, other = PG[lang], PG["tr" if lang == "en" else "en"]
        en = lang == "en"
        alts = lambda key: {lang: g[key][0], ("tr" if en else "en"): other[key][0]}
        rel = lambda skip: related(g["related"], [(g[k][1].split(":")[0].split("?")[0], g[k][0]) for k in ("game", "tips", "history") if k != skip]
                                   + [(("Pyramid Craft home" if en else "Pyramid Craft ana sayfa"), g["home"][1])])
        shot = lambda b, alt: f'  <img class="shot" src="/pyramidcraft/img/{lang}-{b}.jpg" alt="{ESC(alt)}" width="1200" height="552" loading="lazy">\n'

        # The game
        path, title, desc = g["game"]
        body = f'  <h1>{ESC(title)}</h1>\n  <p class="intro">{ESC(desc)}</p>\n'
        body += shot("anit", "Laying the Mudbrick Tomb in Pyramid Craft" if en else "Pyramid Craft'ta Kerpiç Mezar'ı örmek")
        body += paras(ESC("Most pyramid games let you place a finished pyramid with one tap. Pyramid Craft goes the other way: you walk the "
                          "building site in first person and every brick passes through your hands, from the mud of the Nile to its square in the layer."
                          if en else
                          "Çoğu piramit oyununda bitmiş piramidi tek dokunuşla yerine koyarsın. Pyramid Craft tersini yapar: inşaat alanında birinci "
                          "şahıs yürürsün ve her tuğla Nil'in çamurundan katmandaki karesine kadar senin elinden geçer.")) + "\n"
        body += defs("What you do" if en else "Ne yaparsın", (
            [("Make the bricks", "Dig mud on the river bank, pour it into a wooden mould and let the sun dry it. Dry bricks turn pale; take them off the table."),
             ("Lay the monument", "Carry the bricks to the monument and lay them on the marked squares. Each layer sits one square inside the one below, so the monument steps up as you go."),
             ("Grow the workshop", "Build a store, bigger mould tables, ramps and a hand cart. Later, water wheels on the Nile turn conveyor belts that carry mud and bricks for you."),
             ("Lead a crew", "Workers join you and take jobs: digging mud, moulding, carrying and laying. Each needs a hut of their own.")] if en else
            [("Tuğlayı yap", "Nehir kıyısında çamur kaz, tahta kalıba dök ve güneşte kurumaya bırak. Kuruyan tuğla açık renge döner; tezgâhtan al."),
             ("Anıtı ör", "Tuğlaları anıta taşı ve işaretli karelere koy. Her katman alttakinin bir kare içinden başlar; anıt sen ördükçe basamak basamak yükselir."),
             ("Atölyeyi büyüt", "Depo, daha büyük kalıp tezgâhları, rampalar ve el arabası kur. Sonra Nil'deki su çarkları çamuru ve tuğlaları senin yerine taşıyan bantları döndürür."),
             ("Ekibini yönet", "İşçiler sana katılır ve görev alır: çamur kazmak, kalıplamak, taşımak ve örmek. Her birine kendi kulübesi gerekir.")]))
        body += defs("Three monuments" if en else "Üç anıt", (
            [("Mudbrick Tomb", "A mastaba-like tomb of 1,240 mud bricks in five layers: the place to learn every step."),
             ("Sky Stairway", "A stepped pyramid of 5,456 bricks in sixteen layers, in pale grey limestone."),
             ("The Great Pyramid", "26,235 bricks in twenty-seven layers, finished with a smooth white casing and a gilded capstone.")] if en else
            [("Kerpiç Mezar", "Beş katmanda 1.240 kerpiçlik, mastaba benzeri bir mezar: her adımı öğrendiğin yer."),
             ("Gök Merdiveni", "On altı katmanda 5.456 tuğlalık, açık gri kireçtaşından basamaklı piramit."),
             ("Büyük Piramit", "Yirmi yedi katmanda 26.235 tuğla; sonunda pürüzsüz beyaz kaplama ve altın tepe taşı.")]))
        body += shot("otomasyon", "Water wheel, belts and workers in Pyramid Craft" if en else "Pyramid Craft'ta su çarkı, bantlar ve işçiler")
        body += steps("Why it stays calm" if en else "Neden sakin kalır", (
            ["Fully offline: no account, no internet needed.",
             "No timers or energy bars: play five minutes or an hour.",
             "A slow sunset over the dunes and the Nile, with soft desert music.",
             "Your site is saved in your own iCloud and follows you to a new iPhone."] if en else
            ["Tamamen internetsiz: hesap yok, internet gerekmez.",
             "Zamanlayıcı ya da enerji çubuğu yok: beş dakika ya da bir saat oyna.",
             "Kumulların ve Nil'in üstünde ağır bir gün batımı, yumuşak bir çöl müziği.",
             "İnşaat alanın kendi iCloud'unda saklanır ve yeni iPhone'una seninle gelir."]), ordered=False)
        body += rel("game")
        write(path, page("pyramidcraft", lang, path, alts("game"), title, desc, body, [g["home"], (title, path)]))

        # Beginner's guide
        path, title, desc = g["tips"]
        body = f'  <h1>{ESC(title)}</h1>\n  <p class="intro">{ESC(desc)}</p>\n'
        tips = ([("Look around first", "Drag on the empty right side of the screen to look up, down and around; the stick on the left walks."),
                 ("Follow the gold arrow", "At the start a gold arrow and a task line show the next step: the mud, the mould table, the dry bricks, the next white square."),
                 ("Keep the table busy", "While bricks dry, fetch the next load of mud. A full table and full hands are the fastest rhythm."),
                 ("Lay from the middle out", "Fill the inner squares of a layer before the edges, so you can always reach the open ones."),
                 ("Jump up one step", "With bricks in hand you climb only low steps; the Jump button takes you up one brick."),
                 ("Fill the store", "Bricks kept in the store pay for every building, from ramps to bigger tables, and come back in full if you take a building down."),
                 ("Upgrade the mould table", "A bigger table dries more bricks at once: one of the best uses of your first stored bricks."),
                 ("Spend mastery on Strong Arms", "Laying bricks earns mastery points. Strong Arms lets you carry more on every trip."),
                 ("Ramps for the high layers", "Ramps let you walk up loaded and push the hand cart to the top of the monument."),
                 ("Give your workers jobs", "Look at a worker and give a job. A digger, a moulder and a mason together keep bricks coming while you build.")] if en else
                [("Önce etrafına bak", "Ekranın sağındaki boş alanı sürükleyerek yukarı, aşağı ve etrafına bak; soldaki çubuk yürütür."),
                 ("Altın oku takip et", "Başta altın bir ok ve görev satırı sıradaki adımı gösterir: çamur, kalıp tezgâhı, kuru tuğlalar, sıradaki beyaz kare."),
                 ("Tezgâhı boş bırakma", "Tuğlalar kururken bir sonraki çamuru getir. Dolu tezgâh ve dolu eller en hızlı ritimdir."),
                 ("Ortadan dışa doğru ör", "Katmanın iç karelerini kenarlardan önce doldur; böylece açık karelere hep ulaşırsın."),
                 ("Bir basamak zıpla", "Elin doluyken yalnız alçak basamaklara çıkarsın; Zıpla düğmesi seni bir tuğla yukarı taşır."),
                 ("Depoyu doldur", "Depoda biriken tuğlalar rampadan büyük tezgâhlara kadar her binanın parasıdır; bir binayı sökersen tamamı geri gelir."),
                 ("Kalıp tezgâhını geliştir", "Büyük tezgâh aynı anda daha çok tuğla kurutur: ilk biriktirdiğin tuğlaların en iyi kullanımlarından biri."),
                 ("Ustalığı Güçlü Kollar'a ver", "Tuğla koymak ustalık puanı kazandırır. Güçlü Kollar her gidişte daha çok taşımanı sağlar."),
                 ("Yüksek katmanlara rampa", "Rampalar yüklüyken yürüyerek çıkmanı ve el arabasını anıtın tepesine itmeni sağlar."),
                 ("İşçilerine görev ver", "Bir işçiye bak ve görev ver. Bir çamurcu, bir kalıpçı ve bir duvarcı birlikte sen inşa ederken tuğlayı akıtır.")])
        body += shot("isciler", "Workers at the Mudbrick Tomb in Pyramid Craft" if en else "Pyramid Craft'ta Kerpiç Mezar'da işçiler")
        body += "".join(f"  <h2>{i + 1}. {ESC(h)}</h2>\n  <p>{ESC(t)}</p>\n" for i, (h, t) in enumerate(tips))
        body += shot("ustalik", "The mastery tree in Pyramid Craft" if en else "Pyramid Craft'ta ustalık ağacı")
        body += rel("tips")
        howto = {"@context": "https://schema.org", "@type": "HowTo", "name": title, "description": desc, "inLanguage": lang,
                 "step": [{"@type": "HowToStep", "position": i + 1, "name": h, "text": t} for i, (h, t) in enumerate(tips)]}
        write(path, page("pyramidcraft", lang, path, alts("tips"), title, desc, body, [g["home"], (title, path)], schema=howto))

        # How the pyramids were built
        path, title, desc = g["history"]
        body = f'  <h1>{ESC(title)}</h1>\n  <p class="intro">{ESC(desc)}</p>\n'
        body += defs("Mud brick first, then stone" if en else "Önce kerpiç, sonra taş", (
            [("Mastabas", "The first royal tombs in Egypt were mastabas: flat, rectangular buildings of sun-dried mud brick over a burial shaft. Mud from the Nile, mixed with straw or sand, was pressed into wooden moulds and dried in the sun, much as it still is in villages along the river."),
             ("The step pyramid", "Around 2670 BC the architect Imhotep stacked ever smaller mastaba-like layers for King Djoser at Saqqara, in stone. The result, the Step Pyramid, is the oldest large stone building in Egypt, and it stood inside a long panelled enclosure wall."),
             ("The true pyramids", "About a century later the pyramids at Dahshur and Giza got smooth sides. The Great Pyramid of Khufu was built of some 2.3 million limestone blocks and cased in fine white Tura limestone that once made it shine. Later, in the Middle Kingdom, many pyramids went back to a mud-brick core under a stone casing.")] if en else
            [("Mastabalar", "Mısır'daki ilk kraliyet mezarları mastabalardı: bir mezar kuyusunun üstünde güneşte kurutulmuş kerpiçten düz, dikdörtgen yapılar. Nil çamuru saman ya da kumla karıştırılır, tahta kalıplara basılır ve güneşte kurutulurdu; nehir boyundaki köylerde bugün hâlâ böyle yapılır."),
             ("Basamaklı piramit", "MÖ 2670 civarında mimar İmhotep, Saqqara'da Kral Djoser için gittikçe küçülen mastaba benzeri katmanları taştan üst üste koydu. Ortaya çıkan Basamaklı Piramit Mısır'ın en eski büyük taş yapısıdır ve uzun, panelli bir çevre duvarının içinde durur."),
             ("Gerçek piramitler", "Yaklaşık bir yüzyıl sonra Dahşur ve Gize'deki piramitler düz yüzlere kavuştu. Khufu'nun Büyük Piramidi yaklaşık 2,3 milyon kireçtaşı bloktan yapıldı ve bir zamanlar parlamasını sağlayan ince beyaz Tura kireçtaşıyla kaplandı. Sonra, Orta Krallık'ta, birçok piramit taş kaplamanın altında yeniden kerpiç çekirdeğe döndü.")]))
        body += defs("Ramps, sledges and the Nile" if en else "Rampalar, kızaklar ve Nil", (
            [("Ramps", "Nobody left a manual, so how blocks went up is still argued: straight ramps, ramps zigzagging up one face, or ramps wrapping around the pyramid. In 2018 archaeologists found a steep ancient ramp with post holes and stairs at the Hatnub alabaster quarry, a hint of how heavy loads were hauled up slopes."),
             ("Sledges and wet sand", "Blocks were dragged on wooden sledges. A wall painting in the tomb of Djehutihotep shows a man pouring water in front of a sledge, and lab tests have shown that wet sand roughly halves the pull needed."),
             ("The river", "Stone from far quarries came by boat, and papyri found at Wadi al-Jarf (the diary of an official called Merer) describe shipping Tura limestone to Giza along canals from the Nile.")] if en else
            [("Rampalar", "Kimse bir kullanım kılavuzu bırakmadı; blokların nasıl yukarı çıktığı hâlâ tartışılıyor: düz rampalar, bir yüzde zikzak çizen rampalar ya da piramidin çevresine sarılan rampalar. 2018'de arkeologlar Hatnub kaymaktaşı ocağında direk delikleri ve basamakları olan dik, eski bir rampa buldu; ağır yüklerin yokuştan nasıl çekildiğine dair bir ipucu."),
             ("Kızaklar ve ıslak kum", "Bloklar tahta kızaklarla sürüklenirdi. Djehutihotep'in mezarındaki bir duvar resmi, kızağın önüne su döken bir adamı gösterir; laboratuvar deneyleri ıslak kumun gereken çekme gücünü yaklaşık yarıya indirdiğini gösterdi."),
             ("Nehir", "Uzak ocaklardan gelen taşlar teknelerle taşındı; Wadi al-Jarf'ta bulunan papirüsler (Merer adlı bir memurun günlüğü), Tura kireçtaşının Nil'den açılan kanallarla Gize'ye taşınmasını anlatır.")]))
        body += defs("Who built them" if en else "Onları kim yaptı", (
            [("Paid crews, not slaves", "Excavations of the workers' town south of the Giza plateau found bakeries, breweries, barracks and the workers' own tombs, some with notes of their crew names. The builders were organised, fed and paid Egyptians, many of them farmers working during the Nile flood, when the fields were under water.")] if en else
            [("Köleler değil, ücretli ekipler", "Gize platosunun güneyindeki işçi kasabasında yapılan kazılar fırınlar, bira imalathaneleri, koğuşlar ve işçilerin kendi mezarlarını ortaya çıkardı; bazılarında ekip adları yazılıdır. Yapımcılar örgütlü, doyurulan ve ücret alan Mısırlılardı; birçoğu tarlaların su altında kaldığı Nil taşkını döneminde çalışan çiftçilerdi.")]))
        body += shot("ufo", "The finished monuments in Pyramid Craft" if en else "Pyramid Craft'ta biten anıtlar")
        body += defs("How Pyramid Craft turns it into a game" if en else "Pyramid Craft bunu nasıl oyuna çeviriyor", (
            [("Everything is brick", "To keep one simple loop, every monument in the game is laid in bricks you make yourself, even the stone ones. The Mudbrick Tomb is mud brick, the Sky Stairway pale limestone, the Great Pyramid white Tura limestone."),
             ("The order of history", "You build in the same order Egypt did: a mastaba-like tomb, then a stepped pyramid, then a smooth-sided great pyramid with a white casing and a gilded capstone."),
             ("Ramps, carts and crews", "Ramps, a hand cart, water wheels and workers with jobs stand in for the real ramps, sledges, boats and crews. It is a game, not a reconstruction, but every part has its root in the real story.")] if en else
            [("Her şey tuğla", "Tek ve basit bir döngü olsun diye oyundaki her anıt, taş olanlar bile, kendi yaptığın tuğlalarla örülür. Kerpiç Mezar kerpiç, Gök Merdiveni açık renk kireçtaşı, Büyük Piramit beyaz Tura kireçtaşıdır."),
             ("Tarihin sırası", "Mısır'ın yaptığı sırayla inşa edersin: önce mastaba benzeri bir mezar, sonra basamaklı bir piramit, sonra beyaz kaplamalı ve altın tepe taşlı, düz yüzlü büyük bir piramit."),
             ("Rampalar, arabalar ve ekipler", "Rampalar, el arabası, su çarkları ve görevli işçiler gerçek rampaların, kızakların, teknelerin ve ekiplerin yerini tutar. Bu bir oyun, bir yeniden yapım değil; ama her parçanın kökü gerçek hikâyede.")]))
        body += rel("history")
        write(path, page("pyramidcraft", lang, path, alts("history"), title, desc, body, [g["home"], (title, path)]))


# ---------------------------------------------------------------- Crownly redirects (2026-11-25)
# Crownly was taken off the App Store on 2026-11-23. Its guide URLs become stubs that send people (and search engines,
# via canonical + instant refresh) to the matching Birbdoku page. /crownly/ itself, privacy.html and duel/ stay for
# existing players (build_crownly.py writes the notice page).

CROWNLY_MOVED = {
    "/crownly/queens-puzzle-rules/": "/birbdoku/queens-puzzle-rules/",
    "/crownly/queens-strategy/": "/birbdoku/queens-strategy/",
    "/crownly/linkedin-queens-alternative/": "/birbdoku/linkedin-queens-alternative/",
    "/crownly/daily-queens-puzzle/": "/birbdoku/daily-queens-puzzle/",
    "/crownly/games-like-sudoku/": "/birbdoku/games-like-sudoku/",
    "/crownly/daily-puzzle-games-like-wordle/": "/birbdoku/daily-puzzle-games-like-wordle/",
    "/crownly/one-line-path-puzzle-rules/": "/birbdoku/daily-puzzle-games-like-wordle/",
    "/crownly/how-to-play-shikaku/": "/birbdoku/games-like-sudoku/",
    "/crownly/linkedin-zip-alternative/": "/birbdoku/daily-puzzle-games-like-wordle/",
    "/crownly/linkedin-patches-alternative/": "/birbdoku/daily-puzzle-games-like-wordle/",
    "/crownly/linkedin-games-alternatives/": "/birbdoku/linkedin-queens-alternative/",
    "/crownly/tr/queens-nasil-oynanir/": "/birbdoku/tr/queens-nasil-oynanir/",
    "/crownly/tr/queens-stratejileri/": "/birbdoku/tr/queens-stratejileri/",
    "/crownly/tr/linkedin-queens-alternatifi/": "/birbdoku/tr/linkedin-queens-alternatifi/",
    "/crownly/tr/gunluk-queens-bulmacasi/": "/birbdoku/tr/gunluk-queens-bulmacasi/",
    "/crownly/tr/sudoku-benzeri-oyunlar/": "/birbdoku/tr/sudoku-benzeri-oyunlar/",
    "/crownly/tr/wordle-gibi-gunluk-bulmaca-oyunlari/": "/birbdoku/tr/wordle-gibi-gunluk-bulmaca-oyunlari/",
    "/crownly/tr/tek-cizgi-yol-bulmacasi-kurallari/": "/birbdoku/tr/wordle-gibi-gunluk-bulmaca-oyunlari/",
    "/crownly/tr/shikaku-nasil-oynanir/": "/birbdoku/tr/sudoku-benzeri-oyunlar/",
    "/crownly/tr/linkedin-zip-alternatifi/": "/birbdoku/tr/wordle-gibi-gunluk-bulmaca-oyunlari/",
    "/crownly/tr/linkedin-patches-alternatifi/": "/birbdoku/tr/wordle-gibi-gunluk-bulmaca-oyunlari/",
    "/crownly/tr/linkedin-oyunlari-alternatifleri/": "/birbdoku/tr/linkedin-queens-alternatifi/",
}


def build_crownly_redirects():
    for old, new in CROWNLY_MOVED.items():
        url = SITE + new
        write(old, f'''<!doctype html>
<html lang="{"tr" if "/tr/" in old else "en"}">
<head>
  <meta charset="utf-8">
  <title>Birbdoku</title>
  <meta name="robots" content="noindex, follow">
  <link rel="canonical" href="{url}">
  <meta http-equiv="refresh" content="0; url={new}">
</head>
<body><p><a href="{new}">{url}</a></p></body>
</html>
''')


# ---------------------------------------------------------------- sitemap

STATIC = [("/", {"en": "/", "tr": "/tr/"}), ("/tr/", {"en": "/", "tr": "/tr/"}),
          *[(p, QWL.PATHS) for p in QWL.PATHS.values()],
          ("/quickwits/privacy.html", {}),
          ("/brickhaven/", {"en": "/brickhaven/", "tr": "/brickhaven/tr/"}), ("/brickhaven/tr/", {"en": "/brickhaven/", "tr": "/brickhaven/tr/"}),
          ("/brickhaven/privacy.html", {}),
          ("/glowfly/", {"en": "/glowfly/", "tr": "/glowfly/tr/"}), ("/glowfly/tr/", {"en": "/glowfly/", "tr": "/glowfly/tr/"}),
          ("/glowfly/privacy.html", {}),
          ("/pyramidcraft/", {"en": "/pyramidcraft/", "tr": "/pyramidcraft/tr/"}), ("/pyramidcraft/tr/", {"en": "/pyramidcraft/", "tr": "/pyramidcraft/tr/"}),
          ("/pyramidcraft/privacy.html", {}),
          ("/petshopboss/", {"en": "/petshopboss/", "tr": "/petshopboss/tr/"}), ("/petshopboss/tr/", {"en": "/petshopboss/", "tr": "/petshopboss/tr/"}),
          ("/petshopboss/privacy.html", {}),
          ("/antvale/", {"en": "/antvale/", "tr": "/antvale/tr/"}), ("/antvale/tr/", {"en": "/antvale/", "tr": "/antvale/tr/"}),
          ("/antvale/privacy.html", {}),
          ("/millionlemons/", {"en": "/millionlemons/", "tr": "/millionlemons/tr/"}), ("/millionlemons/tr/", {"en": "/millionlemons/", "tr": "/millionlemons/tr/"}),
          ("/millionlemons/privacy.html", {}),
          ("/untanglethecables/", {"en": "/untanglethecables/", "tr": "/untanglethecables/tr/"}), ("/untanglethecables/tr/", {"en": "/untanglethecables/", "tr": "/untanglethecables/tr/"}),
          ("/untanglethecables/privacy.html", {}),
          ("/crushcan/", {"en": "/crushcan/", "tr": "/crushcan/tr/"}), ("/crushcan/tr/", {"en": "/crushcan/", "tr": "/crushcan/tr/"}),
          ("/crushcan/privacy.html", {}),
          ("/outspin/", {"en": "/outspin/", "tr": "/outspin/tr/"}), ("/outspin/tr/", {"en": "/outspin/", "tr": "/outspin/tr/"}),
          ("/outspin/privacy.html", {}),
          ("/piecefully/", {"en": "/piecefully/", "tr": "/piecefully/tr/"}), ("/piecefully/tr/", {"en": "/piecefully/", "tr": "/piecefully/tr/"}),
          ("/piecefully/privacy.html", {}),
          ("/birbdoku/", {"en": "/birbdoku/", "tr": "/birbdoku/tr/"}), ("/birbdoku/tr/", {"en": "/birbdoku/", "tr": "/birbdoku/tr/"}),
          ("/birbdoku/privacy.html", {}),
          ("/press/", {"en": "/press/", "tr": "/tr/press/"}), ("/tr/press/", {"en": "/press/", "tr": "/tr/press/"}),
          ("/besmele/", {"tr": "/besmele/", "en": "/besmele/en/"}), ("/besmele/en/", {"tr": "/besmele/", "en": "/besmele/en/"}),
          ("/besmele/destek.html", {}), ("/besmele/en/destek.html", {}), ("/besmele/gizlilik.html", {}), ("/besmele/en/gizlilik.html", {})]


def build_sitemap():
    rows = []
    for path, alts in STATIC + PAGES:
        if path not in DATES or not any(path == p for p, _ in PAGES):
            f = os.path.join(ROOT, path.lstrip("/"), "index.html") if path.endswith("/") else os.path.join(ROOT, path.lstrip("/"))
            if os.path.exists(f):
                stamp(path, open(f).read())
        mod = DATES.get(path, {}).get("modified", TODAY)
        links = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{p}"/>' for l, p in alts.items())
        rows.append(f"  <url><loc>{SITE}{path}</loc><lastmod>{mod}</lastmod>{links}</url>")
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
                'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n")
    print(f"sitemap: {len(rows)} urls")
    with open(DATES_FILE, "w") as f:
        json.dump(DATES, f, ensure_ascii=False, indent=0, sort_keys=True)


def build_feeds():
    """RSS 2.0 feeds of the guides, newest first: /feed.xml (English) and /tr/feed.xml (Turkish)."""
    for lang, out, home, title in (("en", "feed.xml", "/", "HY Apps guides"), ("tr", "tr/feed.xml", "/tr/", "HY Apps rehberleri")):
        items = sorted((x for x in FEED if x[0] == lang), key=lambda x: (x[4], x[1]), reverse=True)[:60]
        def rfc(d):
            return datetime.datetime.strptime(d, "%Y-%m-%d").strftime("%a, %d %b %Y 08:00:00 +0000")
        body = "".join(f"\n  <item><title>{ESC(t)}</title><link>{SITE}{p}</link><guid>{SITE}{p}</guid>"
                       f"<pubDate>{rfc(pub)}</pubDate><description>{ESC(d)}</description></item>" for _, p, t, d, pub in items)
        last = rfc(max((x[4] for x in items), default=TODAY))
        with open(os.path.join(ROOT, out), "w") as f:
            f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
                    f'\n  <title>{title}</title><link>{SITE}{home}</link><language>{lang}</language>'
                    f'\n  <description>{"Guides for calm iPhone games and apps by HY Apps." if lang == "en" else "HY Apps oyunları ve uygulamaları için rehberler."}</description>'
                    f'\n  <atom:link href="{SITE}/{out}" rel="self" type="application/rss+xml"/><lastBuildDate>{last}</lastBuildDate>{body}\n</channel></rss>\n')
    print(f"feeds: {len(FEED)} items")


build_esma()
build_besmele_guides()
build_besmele_collections()
build_birbdoku_guides()
build_birbdoku_like()
build_birbdoku_play()
build_quickwits_guides()
build_brickhaven_guides()
build_glowfly_guides()
build_extra_guides()
build_pyramidcraft_guides()
build_crownly_redirects()
build_sitemap()
build_feeds()
print(f"guide pages: {len(PAGES)}")
