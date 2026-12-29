"""Small-agent source lookup: read a route without opening every reference."""
import argparse,json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
ROUTES={
    "character":"CHARACTER-CRAFT.md",
    "motion":"EMBODIED-MOTION.md",
    "environment":"LIVING-ENVIRONMENT.md",
    "ui":"NATIVE-GAME-UI.md",
    "streaming":"STREAMING-WORLD.md",
}

def lookup(route,query="",limit=6):
    if route not in ROUTES or not 1<=limit<=20 or len(query)>160:
        raise ValueError("invalid route, query or limit")
    items=json.loads((ROOT/"sources.json").read_text(encoding="utf-8"))["sources"]
    words=query.casefold().split()
    selected=[s for s in items if route in s["routes"] and all(w in (" ".join((s["title"],s["url"],s["kind"]))).casefold() for w in words)]
    return {"route":ROUTES[route],"total_matches":len(selected),"sources":selected[:limit]}

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("route",choices=ROUTES)
    p.add_argument("query",nargs="?",default="")
    p.add_argument("--limit",type=int,default=6)
    a=p.parse_args()
    try:
        print(json.dumps(lookup(a.route,a.query,a.limit),indent=2))
    except ValueError as e:
        p.error(str(e))
