#!/usr/bin/env python3
"""Run once when Quick Wits 1.2 is live on the App Store: python3 -I tools/quickwits_release.py
Checks the App Store version, flips v12_live, drops the "arrives with version 1.2" notes, refreshes the home pictures and rebuilds.
Then commit, push and send the printed addresses with tools/indexnow.py. --force skips the App Store check.
"""
import glob
import json
import os
import subprocess
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(os.path.dirname(ROOT), "PartiOyunu", "Design", "store", "raw")
NOTE = " (Card on My Head and the 23 added languages arrive with version 1.2, in App Review since 24 December 2026.)"

if "--force" not in sys.argv:
    live = json.load(urllib.request.urlopen("https://itunes.apple.com/lookup?id=6826451513&country=us", timeout=30))["results"][0]["version"]
    if tuple(map(int, live.split("."))) < (1, 2):
        sys.exit(f"The App Store still has {live}; nothing changed.")
json.dump({"v12_live": True}, open(os.path.join(ROOT, "tools", "quickwits_release.json"), "w"))
path = os.path.join(ROOT, "llms.txt")
text = open(path).read()
open(path, "w").write(text.replace(NOTE, ""))
for lang in ("en", "tr"):
    subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "78", "--resampleHeightWidth", "1086", "500", os.path.join(RAW, f"{lang}-home.png"),
                    "--out", os.path.join(ROOT, "quickwits", "img", f"{lang}-home.jpg")], check=True, capture_output=True)
for tool in ("build_quickwits", "build_press", "build_guides", "build_llms"):
    subprocess.run([sys.executable, "-I", os.path.join(ROOT, "tools", tool + ".py")], check=True)
print("\nPush, then:\npython3 -I tools/indexnow.py " + " ".join(sorted(
    "https://hyapps.app/" + os.path.relpath(os.path.dirname(f), ROOT) + "/" for f in glob.glob(os.path.join(ROOT, "quickwits", "**", "index.html"), recursive=True) if "/join/" not in f)))
