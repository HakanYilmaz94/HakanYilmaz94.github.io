#!/usr/bin/env python3
"""Tell installed apps about a new version: writes <app>/version.json (shown after git push).

  python3 -I tools/set_version.py bulmacik                      show the file
  python3 -I tools/set_version.py bulmacik 1.1                  suggest 1.1
  python3 -I tools/set_version.py bulmacik 1.1 --required       everybody below 1.1 must update
  python3 -I tools/set_version.py bulmacik 1.2 --minimum 1.1    suggest 1.2, below 1.1 must update
  --os 18.0        oldest iOS the new version runs on
  --id 123456789   App Store ID, needed the first time for an app
  --no-store-check skip the check that the version is live in the App Store
"""
import argparse, json, pathlib, re, sys, urllib.request

p = argparse.ArgumentParser(usage=__doc__)
p.add_argument("app"); p.add_argument("latest", nargs="?")
p.add_argument("--minimum"); p.add_argument("--required", action="store_true")
p.add_argument("--os"); p.add_argument("--id"); p.add_argument("--no-store-check", action="store_true")
a = p.parse_args()
folder = pathlib.Path(__file__).resolve().parent.parent / a.app
if not folder.is_dir(): sys.exit(f"no such app folder: {folder}")
path = folder / "version.json"
old = json.loads(path.read_text()) if path.exists() else {}
if not a.latest: print(json.dumps(old, indent=2)); sys.exit()

def key(v):
    if not re.fullmatch(r"\d+(\.\d+){0,2}", v): sys.exit(f"not a version: {v}")
    return ([int(x) for x in v.split(".")] + [0, 0])[:3]

if a.required and a.minimum: sys.exit("use --required or --minimum, not both")
new = {"appStoreID": a.id or old.get("appStoreID"), "latest": a.latest,
       "minimum": a.latest if a.required else a.minimum or old.get("minimum", "0"), "minimumOS": a.os or old.get("minimumOS", "17.0")}
if not new["appStoreID"]: sys.exit("give the App Store ID once: --id")
key(new["minimumOS"])
if key(new["minimum"]) > key(new["latest"]): sys.exit("minimum is above latest: nobody could update")
if not a.no_store_check:
    with urllib.request.urlopen(f"https://itunes.apple.com/lookup?id={new['appStoreID']}&country=tr", timeout=15) as r: found = json.load(r)["results"]
    live = found[0]["version"] if found else None
    if live is None or key(live) < key(new["latest"]): sys.exit(f"App Store has {live}, not {new['latest']}: wait until it is live")
path.write_text(json.dumps(new, indent=2) + "\n")
print(path.read_text() + f"required below {new['minimum']}, suggested below {new['latest']}. Now commit and push the site.")
