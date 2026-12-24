#!/usr/bin/env python3
"""Landing pages of Quick Wits in the 23 App Store languages other than English and Turkish: /quickwits/<lang>/.
Texts are the app's own store texts (tools/quickwits_data.json); only the button, the version note and the labels live here.
Called by build_quickwits.py.
"""
import html
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = json.load(open(os.path.join(ROOT, "tools", "quickwits_data.json"), encoding="utf-8"))
SITE = "https://hyapps.app"
ESC = html.escape

# language: (own name, store button, note while 1.2 is in review, support, privacy, guides in English)
UI = {
    "ar": ("العربية", "تنزيل من App Store", "الإصدار 1.2، مع لعبة البطاقة واللغة العربية، قيد مراجعة Apple وسيصل قريبًا.", "الدعم", "سياسة الخصوصية", "أدلة الألعاب (بالإنجليزية)"),
    "da": ("Dansk", "Hent i App Store", "Version 1.2 med kortspillet og dansk er til godkendelse hos Apple og kommer snart.", "Support", "Privatlivspolitik", "Spilguides (på engelsk)"),
    "de": ("Deutsch", "Im App Store laden", "Version 1.2 mit dem Kartenspiel und deutscher Sprache wird gerade von Apple geprüft und erscheint bald.", "Support", "Datenschutz", "Spielanleitungen (Englisch)"),
    "es": ("Español", "Descargar en el App Store", "La versión 1.2, con el juego de cartas y en español, está en revisión en Apple y llegará pronto.", "Soporte", "Política de privacidad", "Guías de juegos (en inglés)"),
    "fi": ("Suomi", "Lataa App Storesta", "Versio 1.2, jossa on korttipeli ja suomen kieli, on Applen tarkastettavana ja tulee pian.", "Tuki", "Tietosuojakäytäntö", "Peliohjeet (englanniksi)"),
    "fr": ("Français", "Télécharger dans l'App Store", "La version 1.2, avec le jeu de cartes et en français, est en cours de validation chez Apple et arrive bientôt.", "Assistance", "Politique de confidentialité", "Guides de jeux (en anglais)"),
    "he": ("עברית", "הורדה מ-App Store", "גרסה 1.2, עם משחק הקלפים ובעברית, נמצאת בבדיקה של Apple ותגיע בקרוב.", "תמיכה", "מדיניות פרטיות", "מדריכי משחקים (באנגלית)"),
    "hi": ("हिन्दी", "App Store से डाउनलोड करें", "कार्ड गेम और हिन्दी वाला संस्करण 1.2 अभी Apple की समीक्षा में है और जल्द आएगा।", "सहायता", "गोपनीयता नीति", "गेम गाइड (अंग्रेज़ी में)"),
    "id": ("Bahasa Indonesia", "Unduh di App Store", "Versi 1.2 dengan permainan kartu dan bahasa Indonesia sedang ditinjau Apple dan segera hadir.", "Dukungan", "Kebijakan privasi", "Panduan permainan (bahasa Inggris)"),
    "it": ("Italiano", "Scarica su App Store", "La versione 1.2, con il gioco di carte e in italiano, è in revisione da Apple e arriverà presto.", "Supporto", "Informativa sulla privacy", "Guide ai giochi (in inglese)"),
    "ja": ("日本語", "App Storeからダウンロード", "カードゲームと日本語に対応したバージョン1.2は現在Appleの審査中で、まもなく公開されます。", "サポート", "プライバシーポリシー", "ゲームガイド(英語)"),
    "ko": ("한국어", "App Store에서 다운로드", "카드 게임과 한국어를 지원하는 1.2 버전은 현재 Apple 심사 중이며 곧 출시됩니다.", "지원", "개인정보 처리방침", "게임 가이드(영어)"),
    "nb": ("Norsk", "Last ned i App Store", "Versjon 1.2 med kortspillet og norsk er til gjennomgang hos Apple og kommer snart.", "Støtte", "Personvern", "Spillguider (på engelsk)"),
    "nl": ("Nederlands", "Download in de App Store", "Versie 1.2 met het kaartspel en in het Nederlands wordt nu door Apple beoordeeld en verschijnt binnenkort.", "Ondersteuning", "Privacybeleid", "Spelgidsen (Engels)"),
    "pl": ("Polski", "Pobierz z App Store", "Wersja 1.2 z grą w karty i językiem polskim jest sprawdzana przez Apple i pojawi się wkrótce.", "Pomoc", "Polityka prywatności", "Poradniki o grach (po angielsku)"),
    "pt-BR": ("Português (Brasil)", "Baixar na App Store", "A versão 1.2, com o jogo de cartas e em português, está em análise na Apple e chega em breve.", "Suporte", "Política de privacidade", "Guias de jogos (em inglês)"),
    "ru": ("Русский", "Загрузить в App Store", "Версия 1.2 с карточной игрой и русским языком проходит проверку Apple и скоро выйдет.", "Поддержка", "Политика конфиденциальности", "Гиды по играм (на английском)"),
    "sv": ("Svenska", "Hämta i App Store", "Version 1.2 med kortspelet och svenska granskas just nu av Apple och kommer snart.", "Support", "Integritetspolicy", "Spelguider (på engelska)"),
    "th": ("ไทย", "ดาวน์โหลดจาก App Store", "เวอร์ชัน 1.2 ที่มีเกมการ์ดและภาษาไทยกำลังอยู่ระหว่างการตรวจสอบของ Apple และจะมาเร็วๆ นี้", "ช่วยเหลือ", "นโยบายความเป็นส่วนตัว", "คู่มือเกม (ภาษาอังกฤษ)"),
    "uk": ("Українська", "Завантажити в App Store", "Версія 1.2 з картковою грою та українською мовою проходить перевірку Apple і скоро вийде.", "Підтримка", "Політика конфіденційності", "Путівники іграми (англійською)"),
    "vi": ("Tiếng Việt", "Tải về từ App Store", "Phiên bản 1.2 có trò chơi thẻ và tiếng Việt đang được Apple xét duyệt và sẽ sớm ra mắt.", "Hỗ trợ", "Chính sách quyền riêng tư", "Hướng dẫn trò chơi (tiếng Anh)"),
    "zh-Hans": ("简体中文", "在 App Store 下载", "支持卡牌玩法和简体中文的 1.2 版正在接受 Apple 审核，即将推出。", "支持", "隐私政策", "游戏指南（英文）"),
    "zh-Hant": ("繁體中文", "在 App Store 下載", "支援卡牌玩法和繁體中文的 1.2 版正在接受 Apple 審查，即將推出。", "支援", "隱私權政策", "遊戲指南（英文）"),
}
RTL = {"ar", "he"}
PATHS = {"en": "/quickwits/", "tr": "/quickwits/tr/", **{l: f"/quickwits/{l.lower()}/" for l in UI}}
NAMES = {"en": "English", "tr": "Türkçe", **{l: u[0] for l, u in UI.items()}}
GUIDES = [("Who Am I game + word generator", "/quickwits/who-am-i-game/"), ("Games to play on FaceTime", "/quickwits/games-to-play-on-facetime/"),
          ("Party games by number of players", "/quickwits/party-games-by-number-of-players/"), ("All 87 mini games", "/quickwits/all-mini-games/")]


def hreflang():
    rows = [f'<link rel="alternate" hreflang="{l}" href="{SITE}{p}">' for l, p in PATHS.items()]
    return "\n  ".join(rows + [f'<link rel="alternate" hreflang="x-default" href="{SITE}/quickwits/">'])


def language_links(current):
    return " ".join(f'<a href="{p}" style="display:inline-block" hreflang="{l}" lang="{l}">{ESC(NAMES[l])}</a>' for l, p in PATHS.items() if l != current)


def sections(text):
    """Store description → [(heading, [paragraphs], [bullets])]; the first line of a section in capitals is its heading."""
    out = []
    for block in text.split("\n\n")[:-1]:  # the last block is the e-mail address
        lines = [x.strip() for x in block.split("\n") if x.strip()]
        head = lines.pop(0) if len(lines) > 1 else ""  # a one-line block is a plain paragraph
        out.append((head, [x for x in lines if not x.startswith("•")], [x.lstrip("• ") for x in lines if x.startswith("•")]))
    return out


def page(lang, store, v12, version, released, analytics):
    own, cta, note, support, privacy, guides = UI[lang]
    d = DATA["store"][lang]
    url = SITE + PATHS[lang]
    title = f'{d["name"]} · {d["subtitle"]}'
    secs = sections(d["description"])
    intro = secs[0][1][0] if secs[0][1] else d["description"].split("\n\n")[0]
    body = ""
    for i, (head, ps, items) in enumerate(secs):
        if not head and ps == [intro]:
            continue
        body += (f"  <h2>{ESC(head)}</h2>\n" if head else "") + "".join(f"  <p>{ESC(p)}</p>\n" for p in ps)
        body += ("  <ul>" + "".join(f"<li>{ESC(x)}</li>" for x in items) + "</ul>\n") if items else ""
        if i in (1, 2):
            shot, alt = (("lobby", d["shots"][5]), ("cards", d["shots"][1]))[i - 1]
            alt = "".join(alt["headline"]).replace("\n", " ")
            body += f'  <img class="shot" src="/quickwits/img/en-{shot}.jpg" alt="{ESC(alt)}" width="500" height="1086" loading="lazy" style="display:block;margin:20px auto;max-width:280px;height:auto;border-radius:24px">\n'
    ld = {"@context": "https://schema.org", "@type": ["VideoGame", "MobileApplication"], "name": d["name"], "alternateName": ["Quick Wits", "Kıvrak Zeka"],
          "description": intro, "url": url, "inLanguage": lang, "operatingSystem": "iOS 17 or later", "softwareVersion": version, "datePublished": released,
          "contentRating": "9+", "applicationCategory": "GameApplication", "applicationSubCategory": "Party game", "gamePlatform": ["iPhone", "iPad"],
          "playMode": ["SinglePlayer", "MultiPlayer"], "numberOfPlayers": {"@type": "QuantitativeValue", "minValue": 1, "maxValue": 12},
          "image": f"{SITE}/quickwits/img/icon.png", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "installUrl": store,
          "sameAs": ["https://apps.apple.com/app/id6826451513"],
          "publisher": {"@type": "Organization", "name": "HY Apps", "url": SITE + "/", "email": "hyapps@outlook.com"}}
    note_html = "" if v12 else f'  <p class="note">{ESC(note)}</p>\n'
    glinks = "".join(f'<a href="{h}" hreflang="en" lang="en" dir="ltr">{ESC(t)} →</a>' for t, h in GUIDES)
    return f'''<!doctype html>
<html lang="{lang}"{' dir="rtl"' if lang in RTL else ""}>
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{ESC(title)}</title>
  <meta name="description" content="{ESC(d["promo"][:160])}">
  <meta name="theme-color" content="#17123a">
  <link rel="canonical" href="{url}">
  {hreflang()}
  <meta name="apple-itunes-app" content="app-id=6826451513">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{ESC(title)}">
  <meta property="og:description" content="{ESC(d["promo"])}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}/assets/og/quickwits-en.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="/quickwits/img/icon.png">
  <link rel="apple-touch-icon" href="/quickwits/img/icon.png">
  <link rel="stylesheet" href="/assets/app.css">
  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
  {analytics}
</head>
<body>
<header class="bar">
  <a class="brand" href="{PATHS[lang]}"><img src="/quickwits/img/icon.png" alt="" width="28" height="28">Quick Wits</a>
</header>
<article class="article">
  <h1>{ESC(d["name"])}</h1>
  <p class="intro">{ESC(intro)}</p>
{note_html}{body}
  <div class="cta-card">
    <img src="/quickwits/img/icon.png" alt="" width="72" height="72">
    <h2>{ESC(d["subtitle"])}</h2>
    <a class="store" href="{ESC(store)}">{ESC(cta)}</a>
  </div>
  <h2>{ESC(guides)}</h2>
  <div class="guides-links">{glinks}</div>
</article>
<footer class="foot">
  <a href="/">HY Apps</a><a href="/quickwits/privacy.html" hreflang="en">{ESC(privacy)}</a><a href="mailto:hyapps@outlook.com">{ESC(support)}: hyapps@outlook.com</a>
  <p>{language_links(lang)}</p>
  <p>© 2026 HY Apps</p>
</footer>
</body>
</html>
'''


def build(store, v12, version, released, analytics):
    for lang in UI:
        out = os.path.join(ROOT, PATHS[lang].strip("/"), "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(page(lang, store, v12, version, released, analytics))
    print("wrote", len(UI), "language pages")
