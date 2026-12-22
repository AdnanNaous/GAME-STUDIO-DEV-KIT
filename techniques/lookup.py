"""Dependency-free searchable technique dictionary; selecting an entry is not implementation."""
import argparse
import csv
import json
import re
from pathlib import Path

CATALOG = Path(__file__).with_name("catalog.tsv")
FIELDS = ("id", "domain", "name", "tags", "use_when", "verify")

def load_catalog(path=CATALOG):
    with path.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        if tuple(reader.fieldnames or ()) != FIELDS:
            raise ValueError("Catalog schema mismatch")
        rows = list(reader)
    ids=set()
    for r in rows:
        if None in r or any(not r.get(k, "").strip() for k in FIELDS) or r["id"] in ids:
            raise ValueError(f"Invalid/duplicate catalog entry: {r}")
        ids.add(r["id"])
    return rows

def tokens(s):
    return set(re.findall(r"[\w]+", s.casefold()))

def rank(rows, query, domain=None, limit=8):
    q=tokens(query)-{"a","an","the","for","with","to","and","or","of","in","on","by","at","is","not","be","this","that","it","my","we","how","what","when","can","use","make","want","known","thing"}
    if not q:
        return []
    result=[]
    for r in rows:
        if domain and r["domain"]!=domain:
            continue
        score=(len(q & tokens(r["name"]+" "+r["id"]))*5+
               len(q & tokens(r["tags"]))*4+
               len(q & tokens(r["domain"]))*2+
               len(q & tokens(r["use_when"]+" "+r["verify"])))
        if query.strip().casefold() in (r["name"]+" "+r["tags"]).casefold():
            score += 5
        if score:
            result.append((score,r))
    return [r for _,r in sorted(result,key=lambda t:(-t[0],t[1]["id"]))[:limit]]

def cli():
    p=argparse.ArgumentParser(description=__doc__)
    commands=p.add_subparsers(dest="command",required=True)
    s=commands.add_parser("search");s.add_argument("query");s.add_argument("--domain");s.add_argument("--limit",type=int,default=8);s.add_argument("--json",action="store_true")
    g=commands.add_parser("get");g.add_argument("id");g.add_argument("--json",action="store_true")
    commands.add_parser("domains")
    a=p.parse_args()
    rows=load_catalog()
    if a.command=="domains":
        for d in sorted({r["domain"] for r in rows}):
            print(f"{d}: {sum(r['domain']==d for r in rows)}")
        return
    if a.command=="get":
        matches=[r for r in rows if r["id"]==a.id]
    else:
        if not 1<=a.limit<=100: p.error("limit must be 1–100")
        if a.domain and a.domain not in {r["domain"] for r in rows}:p.error("unknown domain")
        matches=rank(rows,a.query,a.domain,a.limit)
    if a.json:
        print(json.dumps(matches,ensure_ascii=False,indent=2))
    else:
        if not matches:print("No exact keyword matches. Try alternate technical terms or a broader domain.")
        for r in matches:
            print(f"{r['id']} | {r['name']} ({r['domain']})\n  USE: {r['use_when']}\n  VERIFY: {r['verify']}")
if __name__=="__main__":cli()
