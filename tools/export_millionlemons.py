#!/usr/bin/env python3
"""Names, texts and game-money prices of Million Lemons' upgrades for the guides → tools/millionlemons_upgrades.json.
Run again when a version changes the catalogue: python3 -I tools/export_millionlemons.py"""
import json, os, re
GAME = os.path.expanduser("~/Desktop/claude/MillionLemons")
cat = json.load(open(f"{GAME}/Packages/SqueezeKit/Sources/SqueezeKit/Resources/catalog.json"))["upgrades"]
words = json.load(open(f"{GAME}/App/Localizable.xcstrings"))["strings"]
src = open(f"{GAME}/App/CatalogView.swift").read()
face = {m[0]: (json.loads(f'"{m[1]}"'), json.loads(f'"{m[2]}"')) for m in re.findall(r'"(\w+)": \.init\(name: "([^"]*)", blurb: "([^"]*)"', src)}
tr = lambda s: words[s]["localizations"]["tr"]["stringUnit"]["value"]
def names(uid):
    """Later levels share the card of the first one: "Quick Hands 2"."""
    base, level = re.fullmatch(r"(.*?)(\d*)", uid).groups()
    n, b = face[uid] if uid in face else face[base]
    end = f" {level}" if level and uid not in face else ""
    return [n + end, b], [tr(n) + end, tr(b)]


out = [dict({"id": u["id"], "tab": u["tab"], "cost": u["cost"]}, **dict(zip(("en", "tr"), names(u["id"])))) for u in cat]
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "millionlemons_upgrades.json"), "w"), ensure_ascii=False, indent=1)
print(len(out), "upgrades")
