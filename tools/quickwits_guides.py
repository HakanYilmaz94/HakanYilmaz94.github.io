#!/usr/bin/env python3
"""Party game guides of Quick Wits (EN + TR), added 2026-12-24; build_guides.py appends QW_GUIDES to its EXTRA list.
Topics come from search suggestions: who am I / forehead games, yes or no questions, games like Heads Up, FaceTime games, number of
players, no equipment, New Year's Eve, icebreakers. Words, questions and game rules come from tools/quickwits_data.json.
V12 (tools/quickwits_release.json) is false until version 1.2 is on the App Store: pages then say the card mode is on its way.
"""
import html
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open(os.path.join(HERE, "quickwits_data.json"), encoding="utf-8"))
V12 = json.load(open(os.path.join(HERE, "quickwits_release.json")))["v12_live"]
ESC = html.escape
SOON = {"en": "" if V12 else " Card on My Head arrives with version 1.2, which is in App Review now; the 87 mini games are on the App Store today.",
        "tr": "" if V12 else " Alnımda Ne Var? 1.2 sürümüyle geliyor (şu an App Store incelemesinde); 87 mini oyun ise bugün App Store'da."}
PACK = {"animals": ("Animals", "Hayvanlar"), "food": ("Food", "Yiyecekler"), "jobs": ("Jobs", "Meslekler"), "home": ("Things at home", "Evdeki eşyalar"),
        "countries": ("Countries", "Ülkeler"), "history": ("Famous people from history", "Tarihî ünlüler")}


def words(pack, lang):
    return [c[lang] for c in DATA["packs"][pack]["cards"]]


def word_lists(lang):
    i = 0 if lang == "en" else 1
    return "".join(f"<h3>{ESC(n[i])} ({len(words(p, lang))})</h3><p>{ESC(', '.join(words(p, lang)))}.</p>" for p, n in PACK.items())


def split(pack, lang):
    """The pack's questions, best first: how many of its cards get a yes. A question near half removes the most cards."""
    cards = DATA["packs"][pack]["cards"]
    n = len(cards)
    rows = [(q[lang], sum(q["id"] in c["yes"] for c in cards)) for q in DATA["packs"][pack]["questions"]]
    rows.sort(key=lambda r: abs(r[1] - n / 2))
    head = ("Question", f"Yes, out of {n} cards") if lang == "en" else ("Soru", f"{n} karttan kaçı evet")
    return {"table": [head] + [(q, str(y)) for q, y in rows]}


WT = {"en": dict(start="Tap to start", sub="Pick a category, hold the phone to your forehead with the screen facing your friends.", next="Next word",
                 over="Time!", got="Words shown: {n}. Tap to play again.", cat="Category", all="Everything", tap="Tap for the next word", sec="60 seconds"),
      "tr": dict(start="Başlamak için dokun", sub="Kategori seç, ekran arkadaşlarına bakacak şekilde telefonu alnına tut.", next="Sıradaki kelime",
                 over="Süre doldu!", got="Gösterilen kelime: {n}. Yeniden oynamak için dokun.", cat="Kategori", all="Hepsi", tap="Sıradaki kelime için dokun", sec="60 saniye")}


def widget(lang):
    t, i = WT[lang], 0 if lang == "en" else 1
    data = {p: words(p, lang) for p in PACK}
    opts = f'<option value="">{t["all"]}</option>' + "".join(f'<option value="{p}">{ESC(n[i])}</option>' for p, n in PACK.items())
    js = """
  <script>
  (function () {
    var T = %s, W = %s, b = document.getElementById("fw"), s = document.getElementById("fw-cat");
    var big = b.querySelector("strong"), small = b.querySelector("span"), pool = [], timer = 0, end = 0, shown = 0;
    function fill() {
      pool = s.value ? W[s.value].slice() : [].concat.apply([], Object.keys(W).map(function (k) { return W[k]; }));
      for (var i = pool.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), x = pool[i]; pool[i] = pool[j]; pool[j] = x; }
    }
    function next() { if (!pool.length) fill(); big.textContent = pool.pop(); shown++; }
    function tick() {
      var left = Math.ceil((end - Date.now()) / 1000);
      if (left <= 0) { clearInterval(timer); timer = 0; big.textContent = T.over; small.textContent = T.got.replace("{n}", shown); b.className = "fw"; return; }
      small.textContent = left + " · " + T.tap;
    }
    b.addEventListener("click", function () {
      if (timer) { next(); return; }
      if (Date.now() - end < 800) return;
      fill(); shown = 0; next(); end = Date.now() + 60000; b.className = "fw on"; timer = setInterval(tick, 250); tick();
    });
    s.addEventListener("change", function () { fill(); if (timer) next(); });
  })();
  </script>""" % (json.dumps(t, ensure_ascii=False), json.dumps(data, ensure_ascii=False))
    return f'''<style>
    .fw {{ display: flex; flex-direction: column; justify-content: center; align-items: center; gap: 10px; width: 100%; min-height: 260px; margin: 12px 0 8px;
          padding: 24px 16px; border: 0; border-radius: 24px; cursor: pointer; font: inherit; color: #fff; background: #3d2660; touch-action: manipulation; }}
    .fw.on {{ background: #1f6f8b; }}
    .fw strong {{ font-family: var(--serif); font-size: clamp(36px, 9vw, 72px); line-height: 1.1; text-align: center; overflow-wrap: anywhere; }}
    .fw span {{ font-size: 17px; opacity: .9; text-align: center; }}
    .fw:focus-visible {{ outline: 3px solid var(--gold); outline-offset: 3px; }}
    .fw-cat {{ font: inherit; font-size: 17px; padding: 10px 12px; border-radius: 12px; border: 1px solid var(--line); background: var(--card); color: var(--ink); }}
  </style>
  <label>{t["cat"]}: <select id="fw-cat" class="fw-cat">{opts}</select></label>
  <button type="button" class="fw" id="fw"><strong>{t["start"]}</strong><span>{t["sub"]}</span></button>{js}'''


KINDS = [("reflex", "Reflex games", "Refleks oyunları"), ("visual", "Visual games", "Görsel oyunlar"), ("prediction", "Prediction games", "Tahmin oyunları"),
         ("memory", "Memory games", "Hafıza oyunları"), ("rhythm", "Rhythm, sound and touch games", "Ritim, ses ve dokunma oyunları"),
         ("scenario", "Scenario and logic games", "Senaryo ve mantık oyunları"), ("social", "Group games (3+ players)", "Grup oyunları (3+ oyuncu)")]


def game_sections(lang):
    out = []
    for kind, en, tr in KINDS:
        games = sorted((g for g in DATA["games"] if g["kind"] == kind), key=lambda g: g[lang])
        out.append((f"{en if lang == 'en' else tr} ({len(games)})", {"html": "<ul>" + "".join(
            f"<li><strong>{ESC(g[lang])}</strong>: {ESC(g['rules_' + lang])}</li>" for g in games) + "</ul>"}))
    return out


ALT = {"cards": {"en": "Card on My Head in Quick Wits: the other players' cards on top, a board of animal cards below",
                 "tr": "Kıvrak Zeka'da Alnımda Ne Var?: üstte diğer oyuncuların kartları, altta hayvan kartları tahtası"},
       "lobby": {"en": "An online room in Quick Wits with its room code and players", "tr": "Kıvrak Zeka'da oda kodu ve oyuncularıyla online oda"},
       "scores": {"en": "Scores after a group game in Quick Wits", "tr": "Kıvrak Zeka'da grup oyunundan sonra puan tablosu"},
       "turn": {"en": "Quick Wits asks to pass the phone to the next player", "tr": "Kıvrak Zeka telefonu sıradaki oyuncuya vermeni istiyor"},
       "game": {"en": "A Higher or Lower round in Quick Wits", "tr": "Kıvrak Zeka'da bir Hangisi Büyük? turu"}}


def guide(key, img, en, tr):
    """en / tr = (path, title, desc, intro, sections, faq[, items])."""
    f = lambda t: dict(zip(("path", "title", "desc", "intro", "sections", "faq", "items"), t + (None,) * (7 - len(t))))
    out = dict(app="quickwits", key=key, img=img, langs={"en": f(en), "tr": f(tr)})
    for lang, g in out["langs"].items():
        if img:
            g["alt"] = ALT[img][lang]
        if g["items"] is None:
            del g["items"]
    return out


L = lambda *x: {"list": list(x)}

QW_GUIDES = [
    # ------------------------------------------------------------ Who am I
    guide("whoami", None,
          ("/quickwits/who-am-i-game/", "Who Am I Game: Rules, 360 Words and a Free Online Word Generator",
           "How to play the Who Am I forehead game, a free word generator that runs in your browser, and 360 words: animals, food, jobs, countries, famous people.",
           ["In the Who Am I game, everyone has a card on their forehead that they can't see. You ask yes or no questions about yourself, the others "
            "answer, and the first to work out their own card wins. It needs 2 or more players and no board: sticky notes, or one phone, are enough.",
            "Play right here: pick a category below and tap. There is nothing to install."],
           [("Free Who Am I word generator", {"html": widget("en")}),
            ("Two ways to use it", L("Who Am I: hold the phone to your forehead and ask yes or no questions until you know the word.",
                                     "Charades style: friends describe the word or act it out without saying it. Tap for the next one; see how many you get in 60 seconds.")),
            ("Who Am I rules, step by step", L("Write one person, animal or thing on a sticky note for each player. Choose words everyone at the table knows.",
                                               "Stick the note on the forehead of the player on your left. They must not see it.",
                                               "Take turns. On your turn, ask one question that can be answered with yes or no.",
                                               "In the classic version a yes lets you ask again and a no ends your turn. For a fairer game, give everyone one question a turn.",
                                               "When you think you know, guess instead of asking. A wrong guess costs your turn, or puts you out if you play the strict rule.",
                                               "Play on until one player is left, so nobody waits long.")),
            ("360 words for Who Am I", {"html": word_lists("en")}),
            ("Tips for picking good words", L("Mix easy and hard: a cat for the youngest, Confucius for the history fan.",
                                              "Agree on one category per round. A known category makes the first questions much better.",
                                              "Avoid words that need an argument to answer. If the table can't agree on yes or no, the word is too vague.",
                                              "With adults, use people from your own circle; with children, use animals, food and jobs.")),
            ("Playing it on everyone's own phone", ["Card on My Head, a mode in our party game Quick Wits for iPhone and iPad, deals the cards for you. Everyone in the room gets a "
                                                    "card, you see all of them except yours, and a board of 12 to 24 cards shows what you could be. Ask, fold the cards that don't "
                                                    "fit, and guess before the others. There are 15 packs with 900 illustrated cards for 2 to 8 players, each on their own phone, "
                                                    "in the same room or on a call. Five packs and practice against the computer are free." + SOON["en"]])],
           [("What is the game called where you put a card on your forehead?", "It is usually called Who Am I?, and also Headbands, the forehead game or the sticky note game. In the Turkish version it is Ben Kimim. Players ask yes or no questions to find out what is on their own card."),
            ("How many players do you need for Who Am I?", "Two is enough, and 3 to 6 is best. With more than 8 people, split into groups or play in teams so nobody waits long for a turn."),
            ("Can I play Who Am I online for free?", "Yes. The word generator on this page is free and runs in the browser. Hold the phone to your forehead, or point your screen at the camera on a video call."),
            ("What are good categories for Who Am I?", "Animals, food, jobs, things at home, countries and famous people from history all work. Animals are the easiest start because everyone can answer questions about them."),
            ("How do you play Who Am I on a video call?", "Send each player's word privately to everyone else, or use an app where every player joins from their own phone and sees all cards but their own, such as Card on My Head in Quick Wits.")]),
          ("/quickwits/tr/ben-kimim-oyunu/", "Ben Kimim Oyunu: Kurallar, 360 Kelime ve Ücretsiz Online Kart Çekme",
           "Ben Kimim oyunu nasıl oynanır, tarayıcıda çalışan ücretsiz online kelime kartları ve 360 hazır kelime: ünlüler, hayvanlar, yiyecekler, meslekler, ülkeler.",
           ["Ben Kimim oyununda herkesin alnında kendisinin göremediği bir kart olur. Kendin hakkında evet/hayır soruları sorarsın, diğerleri cevaplar; kartını "
            "ilk bulan kazanır. 2 kişi yeter, kutu oyunu gerekmez: yapışkan not kâğıdı ya da tek telefonla oynanır.",
            "Hemen burada oyna: aşağıdan kategori seç ve dokun. İndirmen gereken bir şey yok."],
           [("Ücretsiz online Ben Kimim kartları", {"html": widget("tr")}),
            ("İki şekilde oynanır", L("Ben Kimim: telefonu alnına tut, kelimeyi bulana kadar evet/hayır soruları sor.",
                                      "Anlatmalı: arkadaşların kelimeyi söylemeden anlatır ya da canlandırır. Dokun, sıradaki gelsin; 60 saniyede kaç tane bileceksin?")),
            ("Ben Kimim nasıl oynanır, adım adım", L("Her oyuncu için bir kâğıda bir kişi, hayvan ya da eşya yazın. Masadaki herkesin bildiği şeyler olsun.",
                                                     "Kâğıdı solundaki oyuncunun alnına yapıştır; kendisi görmesin.",
                                                     "Sırayla oynayın. Sıran gelince cevabı evet ya da hayır olan tek bir soru sor.",
                                                     "Klasik kuralda evet alan bir soru daha sorar, hayır alanın sırası geçer. Daha adil olsun isterseniz herkes turda bir soru sorsun.",
                                                     "Bildiğini düşünüyorsan soru yerine tahmin et. Yanlış tahmin sıranı yakar; sıkı kuralda oyundan çıkarsın.",
                                                     "Tek kişi kalana kadar sürdürün; böylece kimse uzun beklemez.")),
            ("Ben Kimim için 360 kelime", {"html": word_lists("tr")}),
            ("Kelime seçerken", L("Kolayla zoru karıştır: en küçüğe kedi, tarih meraklısına Piri Reis.",
                                  "Her tur için tek kategoride anlaşın. Kategori bilinince ilk sorular çok daha iyi olur.",
                                  "Cevabı tartışma çıkaran kelimelerden kaçının; masa evet mi hayır mı karar veremiyorsa kelime fazla belirsizdir.",
                                  "Yetişkinlerle ortak tanıdıklarınızı, çocuklarla hayvan, yiyecek ve meslekleri kullanın.")),
            ("Herkesin kendi telefonunda oynamak", ["iPhone ve iPad oyunumuz Kıvrak Zeka'daki Alnımda Ne Var? modu kartları senin yerine dağıtır. Odadaki herkese bir kart gelir, seninki dışında "
                                                    "hepsini görürsün; 12–24 kartlık tahta ne olabileceğini gösterir. Sor, uymayan kartları kapat, diğerlerinden önce bil. 15 pakette "
                                                    "900 çizimli kart var; 2–8 kişi, herkes kendi telefonunda, aynı odada ya da görüntülü konuşurken oynar. Beş paket ve bilgisayara karşı "
                                                    "alıştırma ücretsiz." + SOON["tr"]])],
           [("Alnına kart yapıştırılan oyunun adı ne?", "Türkiye'de en çok Ben Kimim diye bilinir; İngilizcesi Who Am I? ya da Headbands. Oyuncular evet/hayır soruları sorarak alnındaki kartı bulur."),
            ("Ben Kimim kaç kişiyle oynanır?", "2 kişi yeter, en iyisi 3–6 kişi. 8 kişiden kalabalıksanız gruplara ya da takımlara bölünün; kimse sırasını uzun beklemesin."),
            ("Ben Kimim online ve ücretsiz oynanır mı?", "Evet. Bu sayfadaki kelime kartları ücretsiz ve tarayıcıda çalışır. Telefonu alnına tut ya da görüntülü konuşmada ekranı kameraya çevir."),
            ("Ben Kimim oyununda kimler sorulur?", "Herkesin tanıdığı kişiler: Mimar Sinan, Nasreddin Hoca, Kleopatra, Mozart, Einstein gibi. Bu sayfada tarihten 60 ünlü isim ve hayvan, yiyecek, meslek, eşya, ülke listeleri var."),
            ("Görüntülü konuşurken Ben Kimim nasıl oynanır?", "Her oyuncunun kelimesini diğerlerine özelden yazın ya da herkesin kendi telefonundan katılıp kendi kartı dışında hepsini gördüğü bir uygulama kullanın; Kıvrak Zeka'daki Alnımda Ne Var? böyle çalışır.")])),

    # ------------------------------------------------------------ Yes or no questions
    guide("questions", "cards",
          ("/quickwits/yes-or-no-questions-who-am-i/", "Yes or No Questions for Who Am I: The Best Ones, Ranked",
           "The best yes or no questions to guess a person, animal, object, food, job or country, ranked by how well they split 60 real cards in each category.",
           ["The best yes or no question is one that about half the possible answers say yes to: whatever the reply, you drop half of them. Good openers are "
            "'Am I a mammal?' for animals, 'Am I in Europe?' for countries and 'Did I rule a country?' for famous people from history.",
            "To rank the questions below we counted real cards: our party game Quick Wits has 60 cards in each pack, and the answer to every question is known for "
            "every card. A number close to 30 is a strong question; a number close to 0 or 60 is a gamble."],
           [("The halving trick", ["With 20 cards on the table, a perfect question leaves 10, then 5, then 2 or 3. That is four or five questions to the answer. "
                                   "Asking 'Am I a tiger?' straight away removes one card if you are wrong.",
                                   "Save narrow questions for the end, when few cards are left."]),
            ("Questions to guess an animal", split("animals", "en")), ("Questions to guess a person from history", split("history", "en")),
            ("Questions to guess an object at home", split("home", "en")), ("Questions to guess a food", split("food", "en")),
            ("Questions to guess a job", split("jobs", "en")), ("Questions to guess a country", split("countries", "en")),
            ("Questions for any living celebrity", L("Am I alive today?", "Am I a woman?", "Am I an actor?", "Do I sing?", "Am I an athlete?", "Am I older than 40?",
                                                    "Am I from this country?", "Have I been on television this year?", "Would my grandmother know me?")),
            ("Common mistakes", L("Asking two things at once: 'Am I big and dangerous?' If the answer is no, you don't know which part failed.",
                                  "Asking about taste: 'Am I beautiful?' starts an argument, not an answer.",
                                  "Forgetting the no: a no tells you as much as a yes. Keep both in your head, or fold cards on a board.",
                                  "Not listening: the questions of the others often rule out cards for you too.")),
            ("Try them out", ["In Card on My Head, a mode of Quick Wits, the phone shows the board and you fold the cards that don't fit. When you are stuck, the Idea "
                              "button suggests a question, and you can practise alone against the computer." + SOON["en"]])],
           [("What is the best first question in Who Am I?", "One that splits the options in half. If you know nothing at all, ask 'Am I alive?' or 'Am I a person?'. If the category is animals, 'Am I a mammal?' or 'Do I walk on four legs?' are strong: 38 and 36 of our 60 animal cards say yes."),
            ("How many yes or no questions do you need to guess something?", "In theory, 5 good questions separate 32 options and 20 questions separate about a million, because each one can halve what is left. In practice people need a few more."),
            ("What yes or no questions help guess a person?", "Start with alive or dead, man or woman, and what they are known for: ruling, science, books, sport, music. Then ask about the continent and the century.")]),
          ("/quickwits/tr/ben-kimim-oyunu-sorulari/", "Ben Kimim Oyunu Soruları: En İyi Evet/Hayır Soruları",
           "Ben Kimim oyununda sorulacak en iyi evet/hayır soruları: ünlü, hayvan, eşya, yiyecek, meslek ve ülke için, 60'ar gerçek kartla ölçülüp sıralandı.",
           ["En iyi evet/hayır sorusu, olası cevapların yaklaşık yarısının evet dediği sorudur: cevap ne olursa olsun yarısını elersin. İyi başlangıçlar: hayvanlarda "
            "'Memeli miyim?', ülkelerde 'Avrupa'da mıyım?', tarihî kişilerde 'Bir ülke yönettim mi?'.",
            "Aşağıdaki sıralama tahmin değil, sayım: parti oyunumuz Kıvrak Zeka'da her pakette 60 kart var ve her kartın her soruya cevabı belli. 30'a yakın sayı güçlü "
            "soru, 0'a ya da 60'a yakın sayı kumar demek."],
           [("Yarıya bölme taktiği", ["Masada 20 kart varken kusursuz bir soru 10 kart bırakır, sonra 5, sonra 2–3. Yani dört beş soruda cevap. Hemen 'Kaplan mıyım?' diye "
                                      "sorarsan yanıldığında yalnız bir kart elersin.", "Dar soruları az kart kalınca, sona sakla."]),
            ("Hayvan bulmak için sorular", split("animals", "tr")), ("Tarihî bir ünlüyü bulmak için sorular", split("history", "tr")),
            ("Evdeki bir eşyayı bulmak için sorular", split("home", "tr")), ("Yiyecek bulmak için sorular", split("food", "tr")),
            ("Meslek bulmak için sorular", split("jobs", "tr")), ("Ülke bulmak için sorular", split("countries", "tr")),
            ("Yaşayan ünlüler için sorular", L("Hayatta mıyım?", "Kadın mıyım?", "Oyuncu muyum?", "Şarkı söylüyor muyum?", "Sporcu muyum?", "40 yaşından büyük müyüm?",
                                               "Türk müyüm?", "Bu yıl televizyona çıktım mı?", "Anneannem beni tanır mı?")),
            ("Sık yapılan hatalar", L("Tek soruda iki şey sormak: 'Büyük ve tehlikeli miyim?' Cevap hayırsa hangisi yanlış, bilemezsin.",
                                      "Zevk sormak: 'Güzel miyim?' cevap değil tartışma çıkarır.",
                                      "Hayırı unutmak: hayır da evet kadar bilgi verir. İkisini de aklında tut ya da tahtada kart kapat.",
                                      "Dinlememek: başkalarının soruları da çoğu zaman senin için kart eler.")),
            ("Denemek istersen", ["Kıvrak Zeka'daki Alnımda Ne Var? modunda tahta telefonda durur, uymayan kartları kapatırsın. Takılınca Fikir düğmesi soru önerir; tek başına "
                                  "bilgisayara karşı da alıştırma yapabilirsin." + SOON["tr"]])],
           [("Ben Kimim oyununda ilk soru ne olmalı?", "Seçenekleri ortadan bölen bir soru. Hiçbir şey bilmiyorsan 'İnsan mıyım?' ya da 'Hayatta mıyım?' diye sor. Kategori hayvansa 'Memeli miyim?' ve 'Dört ayak üstünde mi yürürüm?' güçlüdür: 60 hayvan kartımızın 38'i ve 36'sı evet der."),
            ("Kaç soruda bulunur?", "Kuramsal olarak 5 iyi soru 32 seçeneği, 20 soru yaklaşık bir milyon seçeneği ayırır; çünkü her soru kalanı yarıya indirebilir. Gerçekte birkaç soru fazla gerekir."),
            ("Bir ünlüyü bulmak için ne sorulur?", "Önce hayatta mı, kadın mı erkek mi, neyle tanınıyor: yönetim, bilim, kitap, spor, müzik. Sonra kıta ve yüzyıl.")])),

    # ------------------------------------------------------------ Games like Heads Up
    guide("headsup", "cards",
          ("/quickwits/games-like-heads-up/", "Games Like Heads Up!: 7 Alternatives for iPhone and for No Phone at All",
           "Games like Heads Up! to play with friends: forehead guessing games, charades, bluffing and quick skill games, with who needs a phone and how many can play.",
           ["The closest games to Heads Up! are the classic Who Am I?, charades and Taboo-style word games; they need no app. If you liked the forehead idea but want everyone "
            "to play at the same time, look for a game where each player has their own phone and sees every card but their own.",
            "One of the games here, Quick Wits, is ours. The rest are described only with widely known facts; check their App Store pages for current prices."],
           [("Side by side", {"table": [("Game", "What you do", "Phones", "Players"),
                                        ("Heads Up!", "Hold the phone to your forehead, friends give clues", "One", "2 or more"),
                                        ("Who Am I? (paper)", "Ask yes or no questions about the card on your head", "None", "2 to 8"),
                                        ("Card on My Head in Quick Wits (ours)", "Ask yes or no questions, fold cards on your board, guess first", "One each", "2 to 8"),
                                        ("Charades", "Act out a word without speaking", "None", "4 or more"),
                                        ("Taboo-style word games", "Describe a word without the forbidden words", "None", "4 or more"),
                                        ("Psych!", "Write fake answers and spot the true one", "One each", "2 or more"),
                                        ("Quick Wits mini games (ours)", "87 quick skill rounds: reflex, memory, guessing", "One, or one each", "1 to 12")]}),
            ("If you want the same loud fun without an app", ["Play charades with a word list. Our free word generator for the Who Am I game runs in the browser, shows a word full size and counts "
                                                              "down 60 seconds: hyapps.app/quickwits/who-am-i-game/."]),
            ("If one person always ends up giving clues", ["Pick a game where everybody has something to find. In Who Am I? each player is a guesser and a clue giver at once, so quiet people "
                                                           "take part too. Card on My Head works like this on phones: 15 packs, 900 cards, one question a turn." + SOON["en"]]),
            ("If you are only two", ["Heads Up! works with two, but one player only gives clues. Reflex duels, Who Am I? with a shared board of 12 to 24 cards, and drawing games feel more even."]),
            ("If you want something without words", ["Guessing words needs a shared language. Skill games don't: tapping, counting, keeping a beat and guessing if a tower will fall work for "
                                                    "grandparents, children and guests from abroad at the same table."]),
            ("How we would choose", L("Big, loud group and one phone: Heads Up! or charades.", "Everyone has a phone: Card on My Head or Psych!.",
                                      "Mixed ages or languages: Quick Wits mini games.", "No phones at the table: Who Am I? with sticky notes."))],
           [("What is a free alternative to Heads Up!?", "Who Am I? and charades cost nothing. In a browser you can use our free word generator at hyapps.app/quickwits/who-am-i-game/. Quick Wits is free to download with all 87 mini games in solo play and 25 a week with friends."),
            ("What games are like Heads Up! for 2 people?", "Who Am I? with yes or no questions, reflex duels and drawing games work well for two, because both players are busy at the same time."),
            ("Is there a game like Heads Up! where everyone uses their own phone?", "Yes. In Card on My Head, a mode in Quick Wits, each player joins a room from their own iPhone or iPad and sees everyone's card except their own." + SOON["en"]),
            ("Is Quick Wits connected to Heads Up!?", "No. Quick Wits is made by HY Apps, an independent developer. Heads Up! is a separate game by another company.")],
           ["Heads Up!", "Who Am I?", "Card on My Head (Quick Wits)", "Charades", "Taboo-style word games", "Psych!", "Quick Wits"]),
          ("/quickwits/tr/heads-up-nebuu-benzeri-oyunlar/", "Heads Up ve Nebuu Benzeri Oyunlar: Arkadaşlarla Oynanacak 7 Seçenek",
           "Heads Up! ve Nebuu benzeri, arkadaşlarla oynanacak oyunlar: alında tahmin, sessiz sinema, blöf ve kısa yetenek oyunları; kaç telefon, kaç kişi gerekir.",
           ["Heads Up! ve Nebuu'ya en çok benzeyen oyunlar klasik Ben Kimim, sessiz sinema ve yasak kelimeli anlatma oyunlarıdır; uygulama bile gerekmez. Alında kart fikrini "
            "sevip herkesin aynı anda oynamasını istiyorsan, her oyuncunun kendi telefonunda kendi kartı dışında hepsini gördüğü bir oyun ara.",
            "Buradaki oyunlardan Kıvrak Zeka bizim. Diğerleri yalnız herkesçe bilinen bilgilerle anlatıldı; güncel fiyat için App Store sayfalarına bak."],
           [("Yan yana", {"table": [("Oyun", "Ne yapılır", "Telefon", "Oyuncu"),
                                    ("Heads Up! / Nebuu", "Telefonu alnına tutarsın, arkadaşların anlatır", "Bir", "2 ve üstü"),
                                    ("Ben Kimim (kâğıtla)", "Alnındaki kart için evet/hayır soruları sorarsın", "Yok", "2–8"),
                                    ("Kıvrak Zeka: Alnımda Ne Var? (bizim)", "Soru sorar, tahtadan kart kapatır, ilk sen bilmeye çalışırsın", "Herkeste", "2–8"),
                                    ("Sessiz sinema", "Kelimeyi konuşmadan canlandırırsın", "Yok", "4 ve üstü"),
                                    ("Yasak kelimeli anlatma oyunları", "Kelimeyi yasaklı sözleri kullanmadan anlatırsın", "Yok", "4 ve üstü"),
                                    ("Psych!", "Sahte cevap yazar, doğrusunu ararsın", "Herkeste", "2 ve üstü"),
                                    ("Kıvrak Zeka mini oyunları (bizim)", "87 kısa yetenek turu: refleks, hafıza, tahmin", "Bir ya da herkeste", "1–12")]}),
            ("Uygulamasız aynı eğlence", ["Kelime listesiyle sessiz sinema oynayın. Ben Kimim sayfamızdaki ücretsiz kelime kartları tarayıcıda çalışır, kelimeyi büyük gösterir ve 60 saniye sayar: "
                                          "hyapps.app/quickwits/tr/ben-kimim-oyunu/."]),
            ("Hep aynı kişi anlatıyorsa", ["Herkesin bulacak bir şeyi olan bir oyun seçin. Ben Kimim'de herkes hem sorar hem cevaplar; sessiz kalanlar da oyuna girer. Alnımda Ne Var? bunu telefonda yapar: "
                                           "15 paket, 900 kart, turda bir soru." + SOON["tr"]]),
            ("Yalnız iki kişiyseniz", ["Anlatmalı oyunlar iki kişiyle de olur ama biri hep anlatır. Refleks düelloları, 12–24 kartlık ortak tahtayla Ben Kimim ve çizim oyunları daha dengelidir."]),
            ("Kelimesiz bir şey istiyorsanız", ["Kelime oyunu ortak dil ister; yetenek oyunu istemez. Dokunmak, saymak, ritim tutmak ve kulenin devrilip devrilmeyeceğini tahmin etmek dede, torun ve yabancı "
                                                "misafir için aynı masada çalışır."]),
            ("Biz olsak nasıl seçerdik", L("Kalabalık, gürültülü grup ve tek telefon: Heads Up!, Nebuu ya da sessiz sinema.", "Herkeste telefon var: Alnımda Ne Var? ya da Psych!.",
                                           "Yaşlar ya da diller karışık: Kıvrak Zeka mini oyunları.", "Masada telefon istemiyorsunuz: not kâğıdıyla Ben Kimim."))],
           [("Heads Up! yerine ücretsiz ne oynanır?", "Ben Kimim ve sessiz sinema bedava. Tarayıcıda ücretsiz kelime kartlarımızı kullanabilirsin: hyapps.app/quickwits/tr/ben-kimim-oyunu/. Kıvrak Zeka'yı indirmek ücretsiz; tek başına 87 oyunun hepsi, arkadaşlarla haftada 25 oyun açık."),
            ("İki kişiyle Heads Up! benzeri ne oynanır?", "Evet/hayır sorulu Ben Kimim, refleks düelloları ve çizim oyunları; çünkü iki oyuncu da aynı anda meşgul olur."),
            ("Herkesin kendi telefonundan oynadığı alın kartı oyunu var mı?", "Evet. Kıvrak Zeka'daki Alnımda Ne Var? modunda her oyuncu odaya kendi iPhone ya da iPad'inden katılır ve kendi kartı dışında herkesinkini görür." + SOON["tr"]),
            ("Kıvrak Zeka'nın Heads Up! ya da Nebuu ile ilgisi var mı?", "Hayır. Kıvrak Zeka'yı bağımsız geliştirici HY Apps yapıyor; diğerleri başka şirketlerin oyunları.")],
           ["Heads Up!", "Nebuu", "Ben Kimim", "Kıvrak Zeka: Alnımda Ne Var?", "Sessiz sinema", "Psych!", "Kıvrak Zeka"])),

    # ------------------------------------------------------------ Stuck On Me (facts from its Steam page, checked 2026-12-25)
    guide("stuckonme", "cards",
          ("/quickwits/games-like-stuck-on-me/", "Games Like Stuck On Me for iPhone and iPad: Forehead Card Games",
           "Looking for Stuck On Me on a phone? It is a Windows game on Steam. What to play on iPhone and iPad instead, and how Card on My Head in Quick Wits compares.",
           ["Stuck On Me is a party game for Windows PCs on Steam: a card is stuck to your forehead, everyone can see it but you, and you ask yes or no questions to work it out. "
            "Its Steam page lists no iPhone, iPad, Android or Mac version (checked in December 2026).",
            "The closest thing we know on iPhone and iPad is Card on My Head, a mode in our own game Quick Wits. It uses the same classic idea: you see every card except yours, ask one yes or no question a "
            "turn, fold the cards it can't be and try to guess first. Quick Wits is made by HY Apps and is not connected to Stuck On Me or its developer, Flintfeather."],
           [("Stuck On Me and Quick Wits side by side", {"table": [
               ("", "Stuck On Me", "Card on My Head in Quick Wits (ours)"),
               ("Plays on", "Windows PC, through Steam", "iPhone and iPad, iOS 17 or later"),
               ("Players", "2 to 8 online", "2 to 8, in the same room or online; practice against the computer"),
               ("Joining", "Room code", "4-letter room code or invite link"),
               ("Asking questions", "Out loud in built-in voice chat", "Out loud, or in writing; no built-in voice chat, so use a call if you are apart"),
               ("Board", "24 cards, knock down the wrong ones", "12 to 24 cards, fold the wrong ones"),
               ("Cards", "20 themed packs, more than 700 cards, plus decks made by players", "15 packs, 900 cards"),
               ("Look", "3D felt puppets around a table", "Illustrated cards on your phone"),
               ("Also included", "Table jokes such as paper balls and a whistle", "87 quick mini games: reflex, memory, prediction, group games")]}),
            ("Which one should you pick?", L("Everyone has a Windows PC and you want voice chat and puppets: Stuck On Me.",
                                             "Everyone has an iPhone or iPad, on the sofa or on a call: Card on My Head in Quick Wits." + SOON["en"],
                                             "Some of you are on Android or a Mac: play Who Am I? with our free word generator, which runs in any browser: hyapps.app/quickwits/who-am-i-game/.",
                                             "No screens at all: sticky notes, a pen and the Who Am I? rules.")),
            ("How to play it on iPhone in a minute", L("Everyone installs Quick Wits. It is free to download.",
                                                       "One player opens a Card on My Head room, picks a card pack and shares the 4-letter code or the link.",
                                                       "You see the other players' cards at the top and a board of possible cards below.",
                                                       "On your turn ask one yes or no question, such as \"Am I an animal?\", then fold the cards that no longer fit.",
                                                       "Guess when you are sure. A right guess in the first lap is worth 1,000 points; a wrong one puts you out until the next cards, unless the host turns that off.")),
            ("What is free", ["Animals, Food, Jobs, At home and Countries are free for up to 4 players, and so is practice against the computer. The Party Pack, a one-time purchase, opens all 15 packs and up to "
                              "8 players; in a room the host's pack is enough. There are no ads and no subscription."])],
           [("Is Stuck On Me on iPhone or iPad?", "Its Steam page lists only Windows (checked in December 2026). For a similar forehead card game on iPhone and iPad, try Card on My Head in Quick Wits." + SOON["en"]),
            ("Is Stuck On Me on Android or Mac?", "Steam lists only Windows (checked in December 2026). Quick Wits is not on Android either; our free Who Am I? word generator works in any browser."),
            ("What game is like Stuck On Me?", "Card on My Head in Quick Wits on iPhone and iPad, the classic Who Am I? with sticky notes, and Heads Up!, where you hold one phone to your forehead."),
            ("Can we play a game like Stuck On Me while we are apart?", "Yes. In Quick Wits, open an online room and send the link. Talk over FaceTime or another call, or write your questions and the others tap Yes or No."),
            ("Can Stuck On Me and Quick Wits players join the same room?", "No. They are two separate games by different developers.")],
           ["Card on My Head (Quick Wits)", "Stuck On Me", "Who Am I?", "Heads Up!"]),
          ("/quickwits/tr/stuck-on-me-benzeri-oyunlar/", "Stuck On Me Benzeri Oyunlar: iPhone ve iPad İçin Alın Kartı Oyunu",
           "Stuck On Me telefonda var mı? Oyun Steam'de, Windows için. iPhone ve iPad'de yerine ne oynanır, Kıvrak Zeka'daki Alnımda Ne Var? ile farkı ne?",
           ["Stuck On Me, Steam'de Windows bilgisayarlar için bir parti oyunu: alnına bir kart yapışır, herkes görür, bir sen görmezsin; evet/hayır soruları sorarak kartını bulursun. "
            "Steam sayfasında iPhone, iPad, Android ya da Mac sürümü görünmüyor (Aralık 2026'da bakıldı).",
            "iPhone ve iPad'de bildiğimiz en yakın oyun, kendi oyunumuz Kıvrak Zeka'daki Alnımda Ne Var? modu. Aynı klasik fikre dayanır: kendi kartın dışında herkesinkini görürsün, turda bir evet/hayır "
            "sorusu sorarsın, olamayacak kartları kapatır, ilk sen bilmeye çalışırsın. Kıvrak Zeka'yı HY Apps yapıyor; Stuck On Me ve geliştiricisi Flintfeather ile bir bağlantısı yok."],
           [("Stuck On Me ve Kıvrak Zeka yan yana", {"table": [
               ("", "Stuck On Me", "Kıvrak Zeka: Alnımda Ne Var? (bizim)"),
               ("Nerede oynanır", "Windows bilgisayar, Steam üzerinden", "iPhone ve iPad, iOS 17 ve üstü"),
               ("Oyuncu", "Online 2–8", "Aynı odada ya da online 2–8; bilgisayara karşı alıştırma"),
               ("Katılma", "Oda kodu", "4 harfli oda kodu ya da davet bağlantısı"),
               ("Soru sorma", "Oyunun içindeki sesli sohbette", "Sesli ya da yazılı; içinde sesli sohbet yok, uzaktaysanız görüşme açın"),
               ("Tahta", "24 kart, olamayacakları devirirsin", "12–24 kart, olamayacakları kapatırsın"),
               ("Kartlar", "20 temalı paket, 700'den fazla kart ve oyuncuların yaptığı desteler", "15 paket, 900 kart"),
               ("Görünüm", "Masa etrafında 3B keçe kuklalar", "Telefonunda resimli kartlar"),
               ("Yanında", "Kâğıt top, düdük gibi masa şakaları", "87 kısa mini oyun: refleks, hafıza, tahmin, grup oyunları")]}),
            ("Hangisini seçmeli?", L("Herkeste Windows bilgisayar var, sesli sohbet ve kuklalar istiyorsunuz: Stuck On Me.",
                                     "Herkeste iPhone ya da iPad var, koltukta ya da görüşmedesiniz: Kıvrak Zeka'da Alnımda Ne Var?." + SOON["tr"],
                                     "Aranızda Android ya da Mac kullanan var: her tarayıcıda çalışan ücretsiz kelime kartlarımızla Ben Kimim oynayın: hyapps.app/quickwits/tr/ben-kimim-oyunu/.",
                                     "Ekran istemiyorsunuz: not kâğıdı, kalem ve Ben Kimim kuralları yeter.")),
            ("iPhone'da bir dakikada nasıl oynanır?", L("Herkes Kıvrak Zeka'yı yükler; indirmek ücretsiz.",
                                                        "Bir kişi Alnımda Ne Var? odası açar, kart paketini seçer, 4 harfli kodu ya da bağlantıyı paylaşır.",
                                                        "Üstte diğer oyuncuların kartlarını, altta olabileceğin kartların tahtasını görürsün.",
                                                        "Sıran gelince \"Ben bir hayvan mıyım?\" gibi bir evet/hayır sorusu sorar, uymayan kartları kapatırsın.",
                                                        "Emin olunca tahmin et. İlk turda doğru tahmin 1.000 puan; yanlış tahmin, ev sahibi kapatmadıysa, sonraki kartlara kadar oyun dışı bırakır.")),
            ("Neler ücretsiz?", ["Hayvanlar, Yiyecekler, Meslekler, Evdekiler ve Ülkeler 4 kişiye kadar ücretsiz; bilgisayara karşı alıştırma da. Tek seferlik satın alınan Parti Paketi 15 paketin hepsini ve 8 oyuncuyu "
                                 "açar; odada ev sahibinin paketi yeter. Reklam ve abonelik yok."])],
           [("Stuck On Me iPhone ya da iPad'de var mı?", "Steam sayfasında yalnız Windows yazıyor (Aralık 2026'da bakıldı). iPhone ve iPad'de benzer bir alın kartı oyunu için Kıvrak Zeka'daki Alnımda Ne Var? modunu dene." + SOON["tr"]),
            ("Stuck On Me Android ya da Mac'te var mı?", "Steam'de yalnız Windows görünüyor (Aralık 2026'da bakıldı). Kıvrak Zeka da Android'de yok; ücretsiz Ben Kimim kelime kartlarımız ise her tarayıcıda çalışır."),
            ("Stuck On Me'ye benzeyen oyunlar hangileri?", "iPhone ve iPad'de Kıvrak Zeka'daki Alnımda Ne Var?, not kâğıdıyla klasik Ben Kimim ve tek telefonu alnına tuttuğun Heads Up!."),
            ("Uzaktayken Stuck On Me benzeri bir oyun oynayabilir miyiz?", "Evet. Kıvrak Zeka'da online oda aç, bağlantıyı gönder. FaceTime'da ya da başka bir görüşmede konuşun; istersen sorunu yaz, diğerleri Evet ya da Hayır'a bassın."),
            ("Stuck On Me ile Kıvrak Zeka oyuncuları aynı odaya girebilir mi?", "Hayır. Farklı geliştiricilerin iki ayrı oyunu.")],
           ["Kıvrak Zeka: Alnımda Ne Var?", "Stuck On Me", "Ben Kimim", "Heads Up!"])),

    # ------------------------------------------------------------ FaceTime / video call
    guide("facetime", "lobby",
          ("/quickwits/games-to-play-on-facetime/", "Games to Play on FaceTime: 12 Ideas for Friends, Couples and Family",
           "12 games to play on FaceTime or any video call: no-app games, games for two, long-distance couples and groups, and how to keep it fair with lag.",
           ["The easiest games to play on FaceTime need only your voices: 20 Questions, Who Am I?, Two Truths and a Lie, and a scavenger hunt at home. If everyone has an "
            "iPhone, open a game with a room code: the call stays on in a small window while you all play the same round.",
            "The list works for any call: FaceTime, WhatsApp, Zoom or a plain phone call where noted."],
           [("No app needed", L("20 Questions: think of a thing, the others have 20 yes or no questions. Works on a phone call.",
                                "Who Am I?: message everyone's secret identity to all the others, then ask yes or no questions.",
                                "Two Truths and a Lie: say three things about yourself; the others find the false one. Works on a phone call.",
                                "Scavenger hunt: name something ('something older than you'); the first to show it to the camera gets a point.",
                                "Would You Rather: guess what your partner will pick before they answer. Works on a phone call.",
                                "Draw what I say: one describes a picture, the other draws it without seeing it. Compare at the end.",
                                "Freeze frame: act out a film scene and hold still; the others guess it.")),
            ("With an app on every phone", L("Card on My Head (Quick Wits): everyone sees the others' cards, asks out loud on the call and folds the cards that don't fit. For 2 to 8." + SOON["en"],
                                             "Quick reflex duels (Quick Wits): the screen turns green, the fastest tap wins. Each phone measures its own time, so lag costs nothing.",
                                             "Same Wavelength (Quick Wits, 3+ players): place a clue between two extremes and land near the group's middle.",
                                             "GamePigeon: pool, word games and more inside Messages, taking turns.",
                                             "Chess or another board game app: slow enough to talk through.")),
            ("How to play a room game during a call", L("Start the FaceTime call and then open the game. The call shrinks to a small window.",
                                                        "The host opens an online room and shares the 4-letter code or the invite link.",
                                                        "Everyone joins and the rounds start at the same moment on each phone.",
                                                        "Leave out games that use the microphone or sound while you are on a call.")),
            ("For couples far apart", ["Short and often beats long and rare. A daily challenge gives you something to compare every evening without finding a free hour: in Quick Wits both of you "
                                       "get the same five games each day. For a longer evening, mix a talking game with a quick one."]),
            ("For children and grandparents", ["Choose games with something to show: the scavenger hunt, drawing, animal charades. Keep it to 15 minutes and let the child be the quizmaster."])],
           [("What games can 2 people play on FaceTime?", "20 Questions, Would You Rather, Draw what I say and Who Am I? need no app. With an app, reflex duels and turn-based games such as pool or chess work well for two."),
            ("Can you play games on FaceTime without SharePlay?", "Yes. Any game with a room code works: start the call, open the game on each phone and join the same room. Quick Wits works this way and does not need SharePlay."),
            ("Does lag make online games unfair?", "It can in games where the server decides who was first. Quick Wits measures reaction time on each player's own phone and sends only the result, so a slow connection doesn't cost points."),
            ("What can long-distance couples play every day?", "Pick something short that repeats: a daily puzzle, a daily five-game challenge or one round of 20 Questions before bed.")]),
          ("/quickwits/tr/goruntulu-konusurken-oynanacak-oyunlar/", "Görüntülü Konuşurken Oynanacak Oyunlar: Sevgili, Arkadaş ve Aile İçin 12 Fikir",
           "Görüntülü konuşurken oynanacak 12 oyun: uygulamasız, 2 kişilik, sevgiliyle ya da arkadaş grubuyla; WhatsApp, FaceTime ve Zoom için, gecikme olsa bile adil.",
           ["Görüntülü konuşurken en kolay oyunlar yalnız sesinizi ister: 20 Soru, Ben Kimim, İki Doğru Bir Yalan ve evde eşya avı. Herkeste iPhone varsa oda koduyla açılan bir oyun kurun: "
            "siz aynı turu oynarken görüşme küçük pencerede sürer.",
            "Liste WhatsApp, FaceTime, Zoom için geçerli; bazıları düz telefon görüşmesinde de olur."],
           [("Uygulama gerektirmeyenler", L("20 Soru: bir şey tut, diğerleri 20 evet/hayır sorusuyla bulsun. Telefonda da oynanır.",
                                             "Ben Kimim: herkesin gizli kimliğini diğerlerine mesajla yazın, sonra evet/hayır soruları sorun.",
                                             "İki Doğru Bir Yalan: kendin hakkında üç şey söyle, diğerleri yalanı bulsun. Telefonda da oynanır.",
                                             "Eşya avı: 'senden yaşlı bir şey' gibi bir görev söyle; kameraya ilk getiren puanı alır.",
                                             "Hangisini seçerdin: cevaplamadan önce karşındakinin seçimini tahmin et. Telefonda da oynanır.",
                                             "Anlat çizeyim: biri resmi anlatır, öteki görmeden çizer. Sonunda karşılaştırın.",
                                             "Donmuş sahne: bir film sahnesini canlandırıp don, diğerleri bilsin.")),
            ("Her telefonda uygulamayla", L("Alnımda Ne Var? (Kıvrak Zeka): herkes diğerlerinin kartını görür, soruyu görüşmede sesli sorar, uymayan kartları kapatır. 2–8 kişi." + SOON["tr"],
                                            "Refleks düellosu (Kıvrak Zeka): ekran yeşile döner, en hızlı dokunan kazanır. Süreyi her telefon kendi ölçer; gecikme puan kaybettirmez.",
                                            "Aynı Frekans (Kıvrak Zeka, 3+ kişi): ipucunu iki uç arasına koy, grubun ortasına yakın düş.",
                                            "GamePigeon: Mesajlar içinde sırayla bilardo, kelime oyunu ve başkaları.",
                                            "Satranç ya da başka bir masa oyunu uygulaması: konuşmaya yer bırakacak kadar yavaş.")),
            ("Görüşme sırasında odalı oyun nasıl oynanır", L("Önce görüntülü görüşmeyi başlat, sonra oyunu aç. Görüşme küçük pencereye iner.",
                                                             "Ev sahibi online oda açar, 4 harfli kodu ya da davet bağlantısını paylaşır.",
                                                             "Herkes katılır; turlar bütün telefonlarda aynı anda başlar.",
                                                             "Görüşmedeyken mikrofon ya da ses kullanan oyunları seçmeyin.")),
            ("Uzaktaki sevgililer için", ["Kısa ve sık, uzun ve seyrekten iyidir. Günlük meydan okuma, boş saat aramadan her akşam karşılaştıracak bir şey verir: Kıvrak Zeka'da ikinize de her gün aynı beş "
                                          "oyun gelir. Uzun bir akşam için bir konuşma oyunuyla bir hız oyununu karıştırın."]),
            ("Çocuklar, dedeler ve nineler için", ["Kameraya gösterilecek bir şey olan oyunları seçin: eşya avı, çizim, hayvan taklidi. 15 dakikayı geçmeyin, sunucu çocuk olsun."])],
           [("Görüntülü konuşurken 2 kişilik ne oynanır?", "20 Soru, Hangisini seçerdin, Anlat çizeyim ve Ben Kimim uygulamasız oynanır. Uygulamayla refleks düellosu ya da sırayla oynanan bilardo ve satranç iki kişi için uygundur."),
            ("Sevgiliyle telefonda ne oynanır?", "Yalnız sesle 20 Soru, İki Doğru Bir Yalan ve Hangisini seçerdin oynanır. Görüntü varsa eşya avı ve çizim ekleyin; her gün için kısa bir günlük oyun seçin."),
            ("Gecikme oyunu haksız yapar mı?", "Kimin önce bastığına sunucunun karar verdiği oyunlarda yapabilir. Kıvrak Zeka tepki süresini her oyuncunun kendi telefonunda ölçer, yalnız sonucu gönderir; yavaş bağlantı puan kaybettirmez."),
            ("Aynı uygulamayı herkesin indirmesi gerekir mi?", "Odalı oyunlarda evet, herkes kendi telefonundan katılır. İndirmek istemeyen varsa uygulamasız oyunlardan başlayın.")])),

    # ------------------------------------------------------------ Number of players
    guide("players", "scores",
          ("/quickwits/party-games-by-number-of-players/", "Party Games for 2, 3, 4, 5, 6 and Large Groups: What Works at Each Size",
           "Which party games fit your group: games for 2, 3, 4, 5 to 8 and 10 or more people, with and without a phone, and how to stop people waiting.",
           ["Choose by group size first. Two people want duels, three or four want games where everyone plays each round, five to eight want group guessing, and ten or more "
            "need teams or a game that everybody plays at the same moment.",
            "The usual reason a party game dies is waiting. If each turn takes a minute, eight players wait seven minutes between turns."],
           [("At a glance", {"table": [("Players", "Without a phone", "In Quick Wits"),
                                       ("2", "20 Questions, Battleship on paper, word chains", "Quick Draw and other reflex duels, Memory Match, Code Breaker"),
                                       ("3", "Who Am I?, Two Truths and a Lie", "Two Thirds, Same Wavelength, any solo-style game in turns"),
                                       ("4", "Charades in pairs, card games", "A 5-game match: about 15 minutes with 3 rounds each"),
                                       ("5 to 8", "Mafia or Werewolf, Fishbowl, Who Am I?", "Crowd Mind, Dilemma, Place Your Bets, Card on My Head"),
                                       ("9 to 12", "Two teams of charades, Fishbowl", "An online room: everyone plays at once"),
                                       ("13 or more", "Team quiz, human bingo, Fishbowl in teams", "Split into two rooms and compare winners")]}),
            ("Party games for 2 people", ["Look for games where both play at the same time. Reflex duels, memory games and guessing numbers are even and quick. Bluffing and voting games fall flat with two."]),
            ("Party games for 3 people", ["Three is the smallest group with a majority, so opinion games start to work: who agrees with whom? Avoid games that need two even teams."]),
            ("Party games for 4 people", ["The easiest size. Pairs work, turns are short and one phone passed around is enough."]),
            ("Party games for 5 to 8 people", ["Switch to games where all answer at once and results are shown together. If you do pass one phone, keep rounds to a few seconds."]),
            ("Party games for large groups", ["Above eight, use teams or let everyone play on their own phone. Give one person the job of host: they pick the games, read the rules and keep the pace."]),
            ("Player limits in Quick Wits", ["Free: up to 4 players. With the one-time Party Pack: up to 8 on one phone and 12 in an online room, where the host's pack is enough for everybody. "
                                             "Group games need at least 3. Card on My Head takes 2 to 8." + SOON["en"]])],
           [("What party games can 2 people play?", "Reflex duels, 20 Questions, memory games, drawing games and Who Am I? all work for two, because nobody sits out."),
            ("What is a good party game for 10 people?", "Fishbowl or team charades without phones; with phones, a game everyone plays at the same moment. A Quick Wits online room takes up to 12 players with the Party Pack."),
            ("What party games work for large groups without equipment?", "Two Truths and a Lie, Would You Rather with people walking to one side of the room, and team charades need nothing but people."),
            ("How long should a party game last?", "Aim for 15 to 20 minutes, then switch. It is better to stop while people want one more round.")]),
          ("/quickwits/tr/evde-oynanacak-oyunlar-kac-kisilik/", "Evde Oynanacak Oyunlar: 2, 3, 4, 5 Kişilik ve Kalabalık Gruplar İçin",
           "Evde oynanacak oyunlar kişi sayısına göre: 2, 3, 4, 5–8 kişilik ve kalabalık arkadaş grubu için, malzemesiz ve telefonla oynanan seçenekler.",
           ["Önce kişi sayısına bak. İki kişi düello ister, üç dört kişi herkesin her tur oynadığı oyunları, beş–sekiz kişi grup tahminini; on kişi ve üstü takım ya da herkesin aynı anda "
            "oynadığı bir oyun ister.",
            "Parti oyununu çoğu zaman bekleme öldürür. Bir sıra bir dakika sürüyorsa sekiz kişilik masada herkes yedi dakika bekler."],
           [("Bir bakışta", {"table": [("Kişi", "Telefonsuz", "Kıvrak Zeka'da"),
                                       ("2", "20 Soru, kâğıtta amiral battı, kelime türetmece", "Silahşor ve diğer refleks düelloları, Hafıza Kartları, Şifre Kırıcı"),
                                       ("3", "Ben Kimim, İki Doğru Bir Yalan", "Üçte İki, Aynı Frekans ya da sırayla oynanan her oyun"),
                                       ("4", "İkişerli sessiz sinema, kâğıt oyunları", "5 oyunluk maç: 3'er turla yaklaşık 15 dakika"),
                                       ("5–8", "Vampir Köylü, isim şehir, Ben Kimim", "Çoğunluk, İkilem, Bahisler Açıldı, Alnımda Ne Var?"),
                                       ("9–12", "İki takım sessiz sinema", "Online oda: herkes aynı anda oynar"),
                                       ("13 ve üstü", "Takımlı bilgi yarışması, tanışma tombalası", "İki odaya bölünüp birincileri karşılaştırın")]}),
            ("2 kişilik oyunlar", ["İkinizin de aynı anda oynadığı oyunları seçin. Refleks düellosu, hafıza oyunu ve sayı tahmini dengeli ve hızlıdır. Blöf ve oylama oyunları iki kişiyle olmaz."]),
            ("3 kişilik oyunlar", ["Üç, çoğunluğun oluştuğu en küçük gruptur; fikir oyunları burada başlar: kim kiminle aynı düşünüyor? Eşit iki takım isteyen oyunlardan kaçının."]),
            ("4 kişilik oyunlar", ["En kolay sayı. İkili takımlar olur, sıra çabuk gelir, elden ele dolaşan tek telefon yeter."]),
            ("5–8 kişilik oyunlar", ["Herkesin aynı anda cevap verdiği, sonucun birlikte açıklandığı oyunlara geçin. Tek telefon dolaştırıyorsanız turlar birkaç saniyeyi geçmesin."]),
            ("Kalabalık grupla oynanacak oyunlar", ["Sekiz kişiden sonra takım kurun ya da herkes kendi telefonunda oynasın. Bir kişi sunucu olsun: oyunu seçsin, kuralı okusun, tempoyu tutsun."]),
            ("Kıvrak Zeka'da oyuncu sınırı", ["Ücretsiz 4 kişiye kadar. Tek seferlik Parti Paketi ile tek telefonda 8, online odada 12 kişi; odada ev sahibinin paketi herkese yeter. Grup oyunları en az "
                                              "3 kişi ister. Alnımda Ne Var? 2–8 kişiliktir." + SOON["tr"]])],
           [("Evde 2 kişiyle ne oynanır?", "Refleks düellosu, 20 Soru, hafıza oyunları, çizim oyunları ve Ben Kimim iki kişiyle iyi gider; kimse kenarda beklemez."),
            ("10 kişiyle ne oynanır?", "Telefonsuz takımlı sessiz sinema ya da Vampir Köylü; telefonla herkesin aynı anda oynadığı bir oyun. Kıvrak Zeka'nın online odası Parti Paketi ile 12 kişi alır."),
            ("Kalabalıkta malzemesiz ne oynanır?", "İki Doğru Bir Yalan, odanın iki yanına geçerek Hangisini seçerdin ve takımlı sessiz sinema; insandan başka bir şey gerekmez."),
            ("Bir parti oyunu ne kadar sürmeli?", "15–20 dakika, sonra değiştirin. Herkes bir tur daha isterken bırakmak en iyisidir.")])),

    # ------------------------------------------------------------ No equipment, offline
    guide("noequipment", "turn",
          ("/quickwits/party-games-no-equipment/", "Party Games With No Equipment: 15 Games, Offline and Easy to Start",
           "15 party games that need no equipment, for adults, families and trips, plus offline group games for one iPhone when there is no internet.",
           ["Party games with no equipment start in a minute: Two Truths and a Lie, Would You Rather, charades, 20 Questions, Mafia. No cards, no board, no internet.",
            "If one phone is allowed at the table, you get a referee, a timer and a scoreboard as well."],
           [("Talking games", L("Two Truths and a Lie: three claims, one false. The table votes. 3 or more players.",
                                "20 Questions: one secret thing, 20 yes or no questions. 2 or more.",
                                "Would You Rather: ask, count to three, everyone points to one side. 3 or more.",
                                "The Alphabet Game: pick a topic; each player names something with the next letter. 2 or more.",
                                "Story chain: each player adds one sentence. The story must end after three laps. 3 or more.",
                                "Contact: guess a secret word from its first letter by giving each other clues. 3 or more.")),
            ("Moving games", L("Charades: act out a word without speaking. 4 or more.",
                               "Mirror: one leads, the other copies; the rest guess who leads. 3 or more.",
                               "Wink murder: one secret killer winks people out; a detective looks for them. 6 or more.",
                               "Rock paper scissors tournament: losers cheer for whoever beat them, until two crowds meet in the final. 8 or more.",
                               "Human knot: join hands across a circle and untangle without letting go. 6 or more.")),
            ("Thinking games", L("Two Thirds: everyone holds up a number from 0 to 10; closest to two thirds of the average wins. 3 or more.",
                                 "Counting to 20: the group counts out loud, one voice at a time, with no signs. Two voices together: start again. 4 or more.",
                                 "Feel the minute: eyes closed, raise your hand when you think 60 seconds have passed. 2 or more.",
                                 "Mafia: secret roles, a night phase and a lot of accusing. 7 or more.")),
            ("Offline group games on one phone", ["On a plane, in a cabin or on a beach without signal, a pass-the-phone game works if it runs offline. Quick Wits does: 87 mini games of a few seconds each, "
                                                  "everyone gets the same round in turn, and the phone keeps score. Only Map Pin and online rooms need the internet. It is free for up to 4 players with "
                                                  "25 games a week, without ads."]),
            ("How to start without awkwardness", L("Begin with a game where everyone does the same thing at the same moment.", "Explain the rules in two sentences and play a practice round.",
                                                   "Nobody has to perform. Let people pass.", "Change the game before the energy drops."))],
           [("What party game needs nothing at all?", "Two Truths and a Lie, 20 Questions, Would You Rather, charades and Mafia need only people."),
            ("What group games work offline on an iPhone?", "Pass-the-phone games that don't need a server. In Quick Wits, solo play, pass the phone and the daily challenge work offline, except Map Pin."),
            ("What can adults play without drinking?", "Any of these. Reflex duels, bluffing games and Mafia are competitive enough on their own; let the loser pick the next song instead."),
            ("What can we play in the car?", "20 Questions, the Alphabet Game, Story chain and Contact need no hands and no screen, so the driver can join in by voice.")]),
          ("/quickwits/tr/malzemesiz-parti-oyunlari/", "Malzemesiz Parti Oyunları: Arkadaş Ortamında Sözlü Oynanacak 15 Oyun",
           "Arkadaş ortamında oynanacak 15 malzemesiz oyun: sözlü, hareketli ve zekâ oyunları; ayrıca internetsiz, tek telefonla oynanan grup oyunları.",
           ["Malzemesiz parti oyunları bir dakikada başlar: İki Doğru Bir Yalan, Hangisini Seçerdin, sessiz sinema, 20 Soru, Vampir Köylü. Kart, tahta, internet gerekmez.",
            "Masada bir telefona izin varsa hakeminiz, süreniz ve puan tablonuz da olur."],
           [("Sözlü oyunlar", L("İki Doğru Bir Yalan: üç iddia, biri uydurma. Masa oylar. 3 ve üstü kişi.",
                                "20 Soru: gizli bir şey, 20 evet/hayır sorusu. 2 ve üstü.",
                                "Hangisini Seçerdin: sor, üçe kadar say, herkes bir tarafı göstersin. 3 ve üstü.",
                                "Alfabe oyunu: bir konu seçin; herkes sıradaki harfle bir şey söylesin. 2 ve üstü.",
                                "Zincir hikâye: herkes bir cümle ekler. Hikâye üç turda bitmek zorunda. 3 ve üstü.",
                                "Kelime türetmece: son harfle ya da son heceyle yeni kelime. 2 ve üstü.")),
            ("Hareketli oyunlar", L("Sessiz sinema: kelimeyi konuşmadan anlat. 4 ve üstü.",
                                    "Ayna: biri yönetir, öteki taklit eder; diğerleri kimin yönettiğini bulur. 3 ve üstü.",
                                    "Göz kırpan katil: gizli katil göz kırparak eler, dedektif onu arar. 6 ve üstü.",
                                    "Taş kâğıt makas turnuvası: kaybeden kendisini yeneni destekler, finalde iki tribün karşılaşır. 8 ve üstü.",
                                    "İnsan düğümü: çemberde karşılıklı el tutuşun, bırakmadan çözülün. 6 ve üstü.")),
            ("Zekâ oyunları", L("Üçte İki: herkes parmakla 0–10 arası sayı gösterir; ortalamanın üçte ikisine en yakın olan kazanır. 3 ve üstü.",
                                "20'ye kadar say: grup işaretleşmeden, her seferinde tek ses olacak şekilde sayar. İki kişi aynı anda söylerse baştan. 4 ve üstü.",
                                "Bir dakikayı hisset: gözler kapalı, 60 saniye doldu diyen elini kaldırır. 2 ve üstü.",
                                "Vampir Köylü: gizli roller, gece ve bolca suçlama. 7 ve üstü.")),
            ("İnternetsiz, tek telefonla grup oyunları", ["Uçakta, yaylada, çekmeyen sahilde telefonu paslayarak oynanan oyun ancak internetsiz çalışırsa işe yarar. Kıvrak Zeka çalışır: birkaç saniyelik 87 "
                                                          "mini oyun, herkese sırayla aynı tur, puanı telefon tutar. Yalnız Haritada Bul ve online odalar internet ister. 4 kişiye kadar haftada 25 oyun "
                                                          "ücretsiz, reklamsız."]),
            ("Buzları kırarak başlamak", L("Herkesin aynı anda aynı şeyi yaptığı bir oyunla başlayın.", "Kuralı iki cümlede anlatıp bir deneme turu oynayın.",
                                           "Kimse sahneye çıkmak zorunda değil; pas hakkı olsun.", "Enerji düşmeden oyunu değiştirin."))],
           [("Hiçbir şey olmadan ne oynanır?", "İki Doğru Bir Yalan, 20 Soru, Hangisini Seçerdin, sessiz sinema ve Vampir Köylü yalnız insan ister."),
            ("İnternetsiz arkadaşlarla telefonda ne oynanır?", "Sunucu gerektirmeyen telefonu pasla oyunları. Kıvrak Zeka'da tek başına, telefonu pasla ve günlük meydan okuma internetsiz çalışır; yalnız Haritada Bul internet ister."),
            ("Arkadaş ortamında sözlü hangi oyunlar oynanır?", "20 Soru, İki Doğru Bir Yalan, Hangisini Seçerdin, alfabe oyunu, zincir hikâye ve kelime türetmece."),
            ("Arabada ne oynanır?", "20 Soru, alfabe oyunu, zincir hikâye ve kelime türetmece el ve ekran istemez; sürücü de sesiyle katılır.")])),

    # ------------------------------------------------------------ New Year's Eve
    guide("newyear", "scores",
          ("/quickwits/new-years-eve-party-games/", "New Year's Eve Party Games: 12 Ideas and a Plan Until Midnight",
           "12 New Year's Eve party games for adults, kids, families and couples, most with no equipment, and an hour-by-hour plan from dinner to the countdown.",
           ["The best New Year's Eve games are short, easy to join late and tied to the night: guess the year, predictions for next year, a blind countdown. Plan three blocks of "
            "20 minutes instead of one long game, and leave the last ten minutes free.",
            "Most of these need nothing or a pen and paper."],
           [("Games about the year", L("What year was it?: read out events from the past decades; closest guess gets the point.",
                                       "Photo of the year: everyone shows one photo from this year; the others guess the month.",
                                       "Prediction envelope: write three predictions each for next year, seal them and open them next New Year's Eve.",
                                       "Resolution match: write resolutions anonymously, mix them, guess who wrote which.",
                                       "Two truths and a lie, this year only: things that happened to you in the past 12 months.")),
            ("Games about the countdown", L("Blind countdown: eyes closed, raise your hand after exactly 10 seconds. Closest wins.",
                                            "Midnight sweepstake: guess the exact minute of the first firework, the first yawn and the first phone call.",
                                            "Sixty-second challenges: one person, one minute: stack coins, name 20 countries, balance a spoon.")),
            ("Games for any party", L("Who Am I? with famous people from history.", "Team charades with film genres and songs of the year.",
                                      "Pass the phone: a match of five mini games; the winner picks the next song.",
                                      "Crowd vote: one question, everyone answers in secret, the most popular answer wins.")),
            ("A plan for the evening", {"table": [("Time", "What to play", "Why"),
                                                  ("20:30", "Photo of the year, over dessert", "Everyone has something to tell"),
                                                  ("21:30", "Team charades or Who Am I?", "People are awake and loud"),
                                                  ("22:30", "Pass the phone or an online room", "Short rounds; latecomers can join the next match"),
                                                  ("23:15", "Prediction envelope", "A quiet game before the noise"),
                                                  ("23:45", "Blind countdown", "Practice for the real one"),
                                                  ("00:10", "Open last year's envelope", "If you started this last year")]}),
            ("With children", ["Hold a fake midnight at 20:00 or 21:00 with a countdown and juice. Good games: animal charades, the 10-second countdown and a treasure hunt with 12 clues, one for each month."]),
            ("Just the two of you", ["Swap prediction envelopes, play the photo game with the shared album and finish with a best-of-five of reflex duels. The loser makes breakfast on 1 January."]),
            ("If you use a phone", ["Quick Wits fits the 22:30 slot: Time Sense is a blind countdown, What Year? asks for the year of an event, and Crowd Mind is the crowd vote. One phone is enough and "
                                    "it works offline when the network is busy at midnight. Up to 4 play free; the Party Pack takes it to 8 on one phone and 12 in an online room."])],
           [("What games do adults play on New Year's Eve?", "Predictions for next year, guess the year, charades, Who Am I? and quick phone games. Pick short games people can join late."),
            ("What New Year's Eve games need no equipment?", "The blind countdown, two truths and a lie about the past year, charades and the midnight sweepstake."),
            ("What can a large group play on New Year's Eve?", "Resolution match, team charades and the crowd vote work with 10 or more people because everyone takes part at once."),
            ("What can a family with kids play at New Year?", "Animal charades, a 12-clue treasure hunt and an early countdown. Keep each game under 15 minutes.")]),
          ("/quickwits/tr/yilbasinda-oynanacak-oyunlar/", "Yılbaşında Oynanacak Oyunlar: 12 Fikir ve Gece Yarısına Kadar Plan",
           "Yılbaşında evde oynanacak 12 eğlenceli oyun: arkadaşlarla, ailecek, 2 kişilik ve çocuklu; çoğu malzemesiz, akşam yemeğinden geri sayıma saat saat plan.",
           ["En iyi yılbaşı oyunları kısa, geç gelenin de katılabildiği ve geceyle ilgili olanlardır: yılı tahmin et, yeni yıl kehanetleri, gözü kapalı geri sayım. Tek uzun oyun yerine "
            "20'şer dakikalık üç bölüm planla, son on dakikayı boş bırak.",
            "Çoğu için hiçbir şey ya da yalnız kâğıt kalem yeter."],
           [("Yılla ilgili oyunlar", L("Hangi yıldı?: geçmişten olaylar okuyun; en yakın tahmin puanı alır.",
                                       "Yılın fotoğrafı: herkes bu yıldan bir fotoğraf gösterir, diğerleri hangi ay olduğunu tahmin eder.",
                                       "Kehanet zarfı: herkes gelecek yıl için üç tahmin yazsın, zarfı kapatın, seneye yılbaşında açın.",
                                       "Bu karar kimin?: yeni yıl kararlarını isimsiz yazıp karıştırın, kimin yazdığını bulun.",
                                       "İki doğru bir yalan, yalnız bu yıl: son 12 ayda başına gelenler.")),
            ("Geri sayım oyunları", L("Gözü kapalı geri sayım: tam 10 saniye dolunca el kaldır. En yakın olan kazanır.",
                                      "Gece yarısı bahsi: ilk havai fişeğin, ilk esnemenin, ilk telefonun dakikasını tahmin edin.",
                                      "Altmış saniye: bir kişi, bir dakika: bozuk para diz, 20 ülke say, kaşığı dengede tut.")),
            ("Her partiye uyan oyunlar", L("Tarihî ünlülerle Ben Kimim.", "Takımlı sessiz sinema: film türleri ve yılın şarkıları.",
                                           "Telefonu pasla: beş mini oyunluk maç; kazanan sıradaki şarkıyı seçer.",
                                           "Tombala: yılbaşı klasiği; her çinkoda küçük bir hediye ya da komik bir görev.")),
            ("Gecenin planı", {"table": [("Saat", "Ne oynanır", "Neden"),
                                         ("20.30", "Tatlıyla birlikte yılın fotoğrafı", "Herkesin anlatacak bir şeyi olur"),
                                         ("21.30", "Sessiz sinema ya da Ben Kimim", "Herkes uyanık ve gürültülü"),
                                         ("22.30", "Telefonu pasla ya da online oda", "Turlar kısa; geç gelen sıradaki maça girer"),
                                         ("23.15", "Kehanet zarfı", "Gürültüden önce sakin bir oyun"),
                                         ("23.45", "Gözü kapalı geri sayım", "Asıl geri sayımın provası"),
                                         ("00.10", "Geçen yılın zarfını açmak", "Geçen yıl başladıysanız")]}),
            ("Çocuklarla", ["Saat 20.00 ya da 21.00'de geri sayımlı, meyve sulu erken bir gece yarısı yapın. Uygun oyunlar: hayvan taklidi, 10 saniyelik geri sayım ve her ay için bir ipucuyla 12 ipuçlu hazine avı."]),
            ("Yılbaşında 2 kişilik", ["Kehanet zarflarını değiş tokuş edin, ortak albümle fotoğraf oyununu oynayın, beş turluk refleks düellosuyla bitirin. Kaybeden 1 Ocak kahvaltısını hazırlar."]),
            ("Telefon kullanacaksanız", ["Kıvrak Zeka 22.30'a uyar: İç Saat gözü kapalı geri sayımdır, Hangi Yıl? bir olayın yılını sorar, Çoğunluk en çok seçilen cevabı arar. Tek telefon yeter, gece yarısı "
                                         "şebeke tıkansa da internetsiz çalışır. 4 kişiye kadar ücretsiz; Parti Paketi ile tek telefonda 8, online odada 12 kişi."])],
           [("Yılbaşında evde ne oynanır?", "Tombala, sessiz sinema, Ben Kimim, yıl tahmini, kehanet zarfı ve kısa telefon oyunları. Geç gelenin katılabileceği kısa oyunları seçin."),
            ("Yılbaşında malzemesiz ne oynanır?", "Gözü kapalı geri sayım, bu yıla özel İki Doğru Bir Yalan, sessiz sinema ve gece yarısı bahsi."),
            ("Yılbaşında 2 kişi ne oynar?", "Kehanet zarfı, fotoğraf oyunu ve refleks düellosu iki kişiyle iyi gider."),
            ("Yılbaşında ailecek ne oynanır?", "Tombala, hayvan taklidi, 12 ipuçlu hazine avı ve telefonu pasla. Her oyunu 15 dakikadan kısa tutun.")])),

    # ------------------------------------------------------------ Icebreakers
    guide("icebreakers", "scores",
          ("/quickwits/icebreaker-games-for-small-groups/", "Icebreaker Games for Small Groups, Work and Online Meetings",
           "12 quick icebreaker games for small groups, teams at work, students and online meetings, sorted by time, with tips for shy people.",
           ["A good icebreaker takes under ten minutes, gives everyone the same small task and doesn't force anyone to perform. For a small group, start with Two Truths and a Lie, "
            "Same or Different, or a quick guessing round.",
            "Below are 12 that work with 3 to 12 people, in a room or on a call."],
           [("Under 5 minutes", L("One word: describe your week in one word; the group may ask one question about it.",
                                  "Guess the number: ask something about the room ('how many keys do we carry together?'), everyone writes a guess, then count.",
                                  "Counting to 20: count out loud as a group, one voice at a time, with no order agreed.",
                                  "Stand on the line: name two ends ('early bird' and 'night owl'); people place themselves between them.")),
            ("5 to 10 minutes", L("Two Truths and a Lie: three statements, one false; vote.",
                                  "Same or Different: in pairs, find three unusual things you share.",
                                  "Desk story: show one object from your bag or desk and tell where it came from.",
                                  "Would You Rather: guess how many people will choose the first option before they vote.")),
            ("10 to 15 minutes", L("Who Am I?: famous people on sticky notes, yes or no questions.",
                                   "Human bingo: a grid of facts ('has met a camel'); find a name for each square.",
                                   "Stranded: choose the five most useful items after a crash landing, first alone, then as a team.",
                                   "Mini tournament: five quick skill games on one phone; ranks change every few seconds, so nobody is stuck as last.")),
            ("For online meetings", ["Choose games where all answer at the same time: type in chat on the count of three, or join a game room by code. Turn-taking on a call feels twice as long as in a room."]),
            ("For shy people", ["Start in pairs, give everyone the option to pass, and prefer guesses over confessions: guessing the number of dots on a screen is easier than sharing a fun fact."]),
            ("Playing Quick Wits as an icebreaker", ["Several of its games are classic icebreakers with a scoreboard: Dilemma asks what share of the group picks A, Same Wavelength places a clue between two "
                                                     "extremes, Stranded ranks survival items. No account is needed: type a name and join with a 4-letter code. Up to 4 play free; with the host's Party Pack "
                                                     "up to 12 can join a room."])],
           [("What is a good 5-minute icebreaker?", "Guess the number: everyone writes an estimate of something in the room, then you count together. It is quick, funny and needs no personal story."),
            ("What icebreakers work for adults at work?", "Stand on the line, Would You Rather with a prediction, and Stranded. They show how people think without asking for private details."),
            ("What icebreakers work on Zoom or Teams?", "Games with simultaneous answers: chat guesses on the count of three, desk story, or a room-code game each person joins from their phone.")]),
          ("/quickwits/tr/tanisma-oyunlari/", "Tanışma Oyunları: Yetişkinler, Ekipler ve Öğrenciler İçin 12 Kısa Oyun",
           "Yetişkinler, iş ekipleri, lise ve üniversite grupları için 12 kısa tanışma ve buz kırma oyunu; süreye göre sıralı, online toplantıya uygun olanlarla.",
           ["İyi bir tanışma oyunu on dakikayı geçmez, herkese aynı küçük görevi verir ve kimseyi sahneye çıkmaya zorlamaz. Küçük grupta İki Doğru Bir Yalan, Ortak Üç Şey ya da kısa bir tahmin turuyla başlayın.",
            "Aşağıdaki 12 oyun 3–12 kişiyle, aynı odada ya da görüntülü toplantıda oynanır."],
           [("5 dakikadan kısa", L("Tek kelime: haftanı tek kelimeyle anlat; grup bir soru sorabilir.",
                                    "Sayıyı tahmin et: odayla ilgili bir şey sor ('hepimizde toplam kaç anahtar var?'), herkes yazsın, sonra sayın.",
                                    "20'ye kadar say: sıra belirlemeden, her seferinde tek ses olacak şekilde grupça sayın.",
                                    "Çizgide dur: iki uç söyle ('sabahçı' ve 'gececi'); herkes arada yerini alsın.")),
            ("5–10 dakika", L("İki Doğru Bir Yalan: üç cümle, biri uydurma; oylayın.",
                              "Ortak Üç Şey: ikişerli, sıra dışı üç ortak nokta bulun.",
                              "Eşyanın hikâyesi: çantandan ya da masandan bir şey göster, nereden geldiğini anlat.",
                              "Hangisini Seçerdin: oylamadan önce kaç kişinin ilk seçeneği seçeceğini tahmin et.")),
            ("10–15 dakika", L("Ben Kimim: not kâğıdında ünlüler, evet/hayır soruları.",
                               "Tanışma tombalası: kutularda bilgiler ('deveye binmiş'); her kutuya bir isim bulun.",
                               "Mahsur kaldık: kazadan sonra en yararlı beş eşyayı önce tek başına, sonra ekipçe seçin.",
                               "Mini turnuva: tek telefonda beş kısa yetenek oyunu; sıralama birkaç saniyede bir değişir, kimse sonda kalmaz.")),
            ("Online toplantıda", ["Herkesin aynı anda cevap verdiği oyunları seçin: üçe kadar sayıp sohbete yazmak ya da kodla oyun odasına girmek. Görüşmede sıra beklemek odadakinin iki katı uzun gelir."]),
            ("Çekingen olanlar için", ["İkişerli başlayın, pas hakkı verin, itiraf yerine tahmin isteyin: ekrandaki nokta sayısını tahmin etmek, kendinden ilginç bir şey anlatmaktan kolaydır."]),
            ("Kıvrak Zeka ile tanışma oyunu", ["Oyunların birkaçı puan tablolu tanışma oyunudur: İkilem grubun yüzde kaçının A'yı seçeceğini sorar, Aynı Frekans ipucunu iki uç arasına koyar, Mahsur hayatta kalma "
                                               "eşyalarını sıralatır. Hesap gerekmez: adını yaz, 4 harfli kodla katıl. 4 kişiye kadar ücretsiz; ev sahibinin Parti Paketi ile odaya 12 kişi girer."])],
           [("5 dakikalık tanışma oyunu ne olabilir?", "Sayıyı tahmin et: odadaki bir şeyin sayısını herkes yazar, sonra birlikte sayarsınız. Hızlı ve komiktir, kişisel bir şey anlatmak gerekmez."),
            ("Yetişkinler için hangi tanışma oyunları uygun?", "Çizgide dur, tahminli Hangisini Seçerdin ve Mahsur kaldık. Özel bilgi istemeden insanların nasıl düşündüğünü gösterirler."),
            ("Online tanışma oyunu var mı?", "Aynı anda cevap verilenler: sohbete tahmin yazmak, eşyanın hikâyesi ya da herkesin telefonundan kodla girdiği bir oyun odası.")])),

    # ------------------------------------------------------------ All games
    guide("allgames", "game",
          ("/quickwits/all-mini-games/", "All 87 Mini Games in Quick Wits, With Rules",
           "The full list of the 87 mini games in Quick Wits with the rules of each: reflex, visual, prediction, memory, rhythm, logic and group games for iPhone and iPad.",
           ["Quick Wits has 87 mini games in seven kinds. Every round takes seconds and is worth up to 1,000 points. All of them are free in solo play; with friends, 25 are free each week "
            "and the Party Pack opens the rest."],
           game_sections("en") + [("And one bigger mode", ["Card on My Head is separate from the 87: a turn-based card game for 2 to 8 players with 15 packs and 900 cards. Everyone sees your card but you." + SOON["en"]])],
           [("Which Quick Wits games are best for beginners?", "Dot Flash, Balloon Pop, Higher or Lower and Will It Fall? are understood at a glance."),
            ("Which games need 3 or more players?", "The group games: " + ", ".join(sorted(g["en"] for g in DATA["games"] if g["kind"] == "social")) + ". Your score depends on what the others answer."),
            ("Which games use the microphone or motion sensor?", "Blow! and Voice Hold use the microphone to measure loudness, and Tilt Balance uses the motion sensor. Nothing is recorded, and you can skip them."),
            ("Which games can I play without internet?", "All of them in solo play and pass the phone, except Map Pin, which loads a satellite map.")]),
          ("/quickwits/tr/tum-oyunlar/", "Kıvrak Zeka'daki 87 Mini Oyunun Tamamı ve Kuralları",
           "Kıvrak Zeka'daki 87 mini oyunun tam listesi ve kuralları: refleks, görsel, tahmin, hafıza, ritim, mantık ve grup oyunları; iPhone ve iPad için.",
           ["Kıvrak Zeka'da yedi türde 87 mini oyun var. Her tur birkaç saniye sürer ve en çok 1.000 puan getirir. Tek başına hepsi ücretsiz; arkadaşlarla her hafta 25'i ücretsiz, "
            "kalanını Parti Paketi açar."],
           game_sections("tr") + [("Bir de büyük mod", ["Alnımda Ne Var? 87 oyundan ayrı: 2–8 kişilik, sıra tabanlı bir kart oyunu; 15 paket, 900 kart. Kartını senden başka herkes görür." + SOON["tr"]])],
           [("Yeni başlayanlar için hangi oyunlar uygun?", "Nokta Şimşeği, Balon Patlat, Hangisi Büyük? ve Devrilir mi? bir bakışta anlaşılır."),
            ("Hangi oyunlar 3 ve üstü oyuncu ister?", "Grup oyunları: " + ", ".join(sorted(g["tr"] for g in DATA["games"] if g["kind"] == "social")) + ". Puanın diğerlerinin cevabına bağlıdır."),
            ("Hangi oyunlar mikrofon ya da hareket algılayıcısı kullanır?", "Mikrofonu yalnız ses düzeyi için kullanan iki üfleme ve ses oyunu ile telefonu eğdiğin denge oyunu. Hiçbir şey kaydedilmez, istersen atlarsın."),
            ("Hangileri internetsiz oynanır?", "Tek başına ve telefonu pasla modunda hepsi; yalnız Haritada Bul uydu haritası yüklediği için internet ister.")])),
]
