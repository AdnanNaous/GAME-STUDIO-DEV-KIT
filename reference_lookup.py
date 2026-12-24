#!/usr/bin/env python3
"""Offline bounded visual reference lookup. Links only; never fetches pictures or installs anything."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys
import unicodedata

ROOT = Path(__file__).resolve().parent / "references"
ALIASES = {
    "menu": "ui", "menus": "ui", "hud": "ui", "interface": "ui",
    "loading": "ui", "loading-screen": "ui", "options": "ui", "settings": "ui",
    "inventory": "inventory", "map": "ui", "title-screen": "ui",
    "cinematic": "lighting", "fog": "atmosphere", "dark": "atmosphere",
    "bodycam": "camera", "body-camera": "camera", "crt": "camera",
    "high-poly": "characters", "low-poly": "art", "pixel": "art",
    "walk": "animation", "fight": "animation", "combat": "vfx",
    "transitions": "motion", "frame": "motion", "cozy": "cozy",
}
SURFACES = {
    "menu": "https://interfaceingame.com/screenshots/?elements=main-menu",
    "loading": "https://interfaceingame.com/screenshots/?elements=loading",
    "hud": "https://interfaceingame.com/screenshots/?elements=in-game",
    "inventory": "https://interfaceingame.com/screenshots/?elements=inventory",
    "settings": "https://interfaceingame.com/screenshots/?elements=settings",
    "map": "https://interfaceingame.com/screenshots/?elements=map",
    "start": "https://interfaceingame.com/screenshots/?elements=start-screen",
}


def normal(s):
    s = unicodedata.normalize("NFKD", s).casefold()
    return " ".join(re.findall(r"[a-z0-9]+", s))

def read(root=ROOT):
    items = []
    for p in sorted((root / "catalog").glob("*.json")):
        doc = json.loads(p.read_text(encoding="utf-8"))
        items.extend(doc["games"])
    extra = root / "other-platforms.json"
    if extra.is_file():
        items.extend(json.loads(extra.read_text(encoding="utf-8"))["games"])
    if not items:
        raise ValueError("No reference shards found. Retrieve the current main references/catalog folder once, not the full ZIP.")
    return items

def limit(v):
    n = int(v)
    if not 1 <= n <= 12:
        raise argparse.ArgumentTypeError("limit must be between 1 and 12; page for more")
    return n

def offset(v):
    n = int(v)
    if n < 0:
        raise argparse.ArgumentTypeError("offset must be nonnegative")
    return n

def score(item, query):
    title = normal(item["title"])
    q = normal(query)
    if not q:
        return 0
    if q == title or q == normal(item["id"]):
        return 1000
    tags = set(normal(" ".join(item["tags"])).split())
    cat = set(normal(item["category"]).split())
    words = set(q.split())
    score = 0
    if q in title:
        score += 45
    for word in words:
        alias = ALIASES.get(word, word)
        if word in title.split():
            score += 10
        if alias in tags:
            score += 5
        if word in cat:
            score += 4
        if word in normal(item["question"]).split():
            score += 1
    return score

def brief(item):
    return {k:item[k] for k in ("id","title","category","tags","source","question")} | {
        "available_publisher_stills": len(item.get("screenshots", [])),
        "usage":"reference-only; title-level study candidates, no image-content certification"
    }

def select(items, query, category=None, n=3):
    possible = [i for i in items if not category or i["category"] == category]
    rank = [(score(i, query), i) for i in possible]
    if not query.strip():
        rank = [(1,i) for i in possible]
    rank.sort(key=lambda r:(-r[0], r[1]["title"].casefold()))
    chosen = [brief(i) for val,i in rank if val > 0][:n]
    q = normal(query)
    surfaces = {key:value for key,value in SURFACES.items() if key in q.split()}
    if "ui" in q.split() or "interface" in q.split():
        surfaces.setdefault("all_ui","https://interfaceingame.com/screenshots/")
    return {"games":chosen,"surface_archives":surfaces,
            "note":"Open only relevant actual references. Use filtered UI archives for menus/HUD/loading. Publisher stills are uninspected candidates, not FPS or motion evidence. Never copy game assets."}

def match(items, game):
    if game.isdigit():
        game = "steam:" + game
    exact = [i for i in items if i["id"] == game or normal(i["title"]) == normal(game)]
    if len(exact) == 1:
        return exact[0]
    matches = [i for i in items if normal(game) in normal(i["title"])]
    if len(matches) == 1:
        return matches[0]
    raise ValueError("Choose an exact id from find; " + ("ambiguous title" if matches else "not found"))

def show_shots(items, game, start=0, n=3):
    i = match(items, game)
    shots = i.get("screenshots", [])
    return {"game":brief(i),"offset":start,"total":len(shots),
            "shots":[{"reference_index":start+j,"url":url,"kind":"publisher-supplied still; uninspected"} for j,url in enumerate(shots[start:start+n])],
            "next_offset":start+n if start+n<len(shots) else None,
            "note":"No image files were retrieved. Select relevant images manually; source galleries may contain cinematic or marketing views."}

def stats(items):
    counts = Counter(i["category"] for i in items)
    images = Counter()
    all_urls = set()
    for i in items:
        images[i["category"]] += len(i.get("screenshots",[]))
        all_urls.update(i.get("screenshots",[]))
    return {"games":len(items),"unique_publisher_still_links":len(all_urls),
            "categories":{c:{"games":counts[c],"still_links":images[c]} for c in sorted(counts)},
            "external_archive_counts_included":False}

def creator_search(query, n=3, root=ROOT):
    doc = json.loads((root / "next-level-game-art.json").read_text(encoding="utf-8"))
    words = normal(query).split()
    results = []
    for entry in doc["entries"]:
        title = normal(entry["title"])
        tags = set(normal(" ".join(entry["tags"])).split())
        topic = normal(entry["topic"])
        val = sum(10*(w in title.split()) + 6*(w in tags) + (w in topic.split()) for w in words)
        if query.strip() and val == 0:
            continue
        reviewed = entry["source_form"].startswith("public description")
        coverage = sum(w in title.split() or w in tags or w in topic.split() for w in words)
        results.append((coverage, val, reviewed, entry))
    results.sort(key=lambda t:(-t[0], -t[1], not t[2]))
    return {"sources":[entry for _,_,_,entry in results[:n]],
            "note":"Titles-only results require source inspection. Description-based notes are not watched videos/transcripts or proof of proprietary implementation. Use free public links; no media downloaded."}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    cmds=ap.add_subparsers(dest="cmd",required=True)
    cmds.add_parser("stats")
    p=cmds.add_parser("find");p.add_argument("query",nargs="?",default="");p.add_argument("--category");p.add_argument("--limit",type=limit,default=3)
    p=cmds.add_parser("shots");p.add_argument("game");p.add_argument("--offset",type=offset,default=0);p.add_argument("--limit",type=limit,default=3)
    p=cmds.add_parser("surface");p.add_argument("element",choices=sorted(SURFACES))
    p=cmds.add_parser("creator");p.add_argument("query");p.add_argument("--limit",type=limit,default=3)
    a=ap.parse_args()
    try:
        if a.cmd == "surface":
            result={"source":SURFACES[a.element],"element":a.element,"note":"Reference-only, check actual game/version and select a small set manually; no downloading or copying performed."}
        elif a.cmd=="creator":result=creator_search(a.query,a.limit)
        else:
            data=read()
            if a.cmd=="stats":result=stats(data)
            elif a.cmd=="find":
                if a.category and a.category not in {i["category"] for i in data}:raise ValueError("Unknown category; use stats")
                result=select(data,a.query,a.category,a.limit)
            else:result=show_shots(data,a.game,a.offset,a.limit)
        print(json.dumps(result,ensure_ascii=False,indent=2))
    except (OSError,ValueError,KeyError,TypeError) as e:
        print(json.dumps({"error":str(e)}));sys.exit(2)

if __name__ == "__main__":
    main()
