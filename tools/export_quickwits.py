#!/usr/bin/env python3
"""Reads the Quick Wits app source and writes tools/quickwits_data.json: every mini game (name, rules, kind) and the card packs
of "Card on My Head" (words, yes/no questions, answers), in English and Turkish, plus the store texts in the other languages.
Run again when games, cards or store texts change: python3 -I tools/export_quickwits.py
"""
import glob
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP = os.path.join(os.path.dirname(ROOT), "PartiOyunu")
read = lambda *p: open(os.path.join(APP, *p), encoding="utf-8").read()

strings = json.loads(read("App", "Resources", "Localizable.xcstrings"))["strings"]
catalog = read("App", "Games", "GameCatalog.swift")
ids = read("Packages", "GameCore", "Sources", "GameCore", "Games", "GameID.swift")


def tr(key):
    return strings[key]["localizations"]["tr"]["stringUnit"]["value"]


def block(start):
    return catalog[catalog.index(start, catalog.index("extension GameID {")):]


def unquote(s):
    return json.loads('"' + s + '"')


titles = {k: unquote(v) for k, v in re.findall(r'case \.(\w+): "((?:[^"\\]|\\.)*)"', block("var title: LocalizedStringResource").split("var tagline")[0])}
rules = {k: unquote(v) for k, v in re.findall(r'case \.(\w+):\s*"((?:[^"\\]|\\.)*)"', block("var rules: LocalizedStringKey").split("var symbol")[0])}
kinds = {}
for names, kind in re.findall(r"case ((?:\.\w+,?\s*)+): \.(\w+)", ids):
    for n in re.findall(r"\.(\w+)", names):
        kinds.setdefault(n, kind)
games = [dict(id=k, kind=kinds[k], en=t, tr=tr(t), rules_en=rules[k], rules_tr=tr(rules[k])) for k, t in titles.items()]

content = read("Packages", "GameCore", "Sources", "GameCore", "Cards", "CardContent.swift")
packs = {}
for name, qs, cs in re.findall(r'static let (\w+) = \(questions: """\n(.*?)""", cards: """\n(.*?)"""\)', content, re.S):
    rows = lambda t: [r.strip().split("|") for r in t.strip().split("\n")]
    packs[name] = dict(questions=[dict(id=a, en=e, tr=t) for a, e, t in rows(qs)], cards=[dict(en=e, tr=t, yes=y) for _, e, t, y in rows(cs)])

store = {}
for f in sorted(glob.glob(os.path.join(APP, "Tools", "l10n", "store", "*.json"))):
    lang = os.path.basename(f)[:-5]
    d = json.load(open(f, encoding="utf-8"))
    if lang != "en" and "description" in d:
        store[lang] = {k: d[k] for k in ("name", "subtitle", "promo", "description", "shots")}

assert len(games) == len(titles) == 87 and len(packs) == 15 and sum(len(p["cards"]) for p in packs.values()) == 900 and len(store) == 23
with open(os.path.join(ROOT, "tools", "quickwits_data.json"), "w", encoding="utf-8") as f:
    json.dump(dict(games=games, packs=packs, store=store), f, ensure_ascii=False, indent=0)
print(len(games), "games,", len(packs), "packs,", len(store), "store languages")
