#!/usr/bin/env python3
"""Generate one original example street plan, not a procedural engine level."""
import argparse
import json
import random
from settlement_layout_audit import audit
def generate(seed,count):
    if not 1<=count<=48:raise ValueError("count must be 1-48")
    r=random.Random(seed)
    p={"schema":1,"units":"metres","constraints":{"min_walk_width_m":1.2,"min_building_gap_m":0.8},
       "buildings":[],"obstacles":[],"nodes":[{"id":"hub","xy":[-4,0]}],"hubs":["hub"],"edges":[],"journeys":[]}
    previous="hub";x=0.
    for i in range(count):
        w=r.randint(4,8);d=r.randint(4,7);setback=r.randint(3,5);sign=1 if i%2==0 else -1
        center=x+w/2;street=f"street-{i}";porch=f"porch-{i}"
        y0,y1=sorted([sign*setback,sign*(setback+d)])
        p["buildings"].append({"id":f"house-{i}","parts":[[[x,y0],[x+w,y0],[x+w,y1],[x,y1]]],"access":"public",
         "doors":[{"id":"front","threshold":[center,sign*setback],"approach_node":porch,"width_m":1.2}]})
        p["nodes"] += [{"id":street,"xy":[center,0]},{"id":porch,"xy":[center,sign*1.6]}]
        p["edges"] += [{"a":previous,"b":street,"width_m":2.0},{"a":street,"b":porch,"width_m":1.2}]
        previous=street;x+=w+r.randint(2,4)
    p["journeys"].append({"from":"hub","to":f"porch-{count-1}"})
    return p
if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("--seed",type=int,default=42);ap.add_argument("--count",type=int,default=8)
    args=ap.parse_args();p=generate(args.seed,args.count)
    if audit(p)["status"]!="layout-structure-valid":raise SystemExit("generated plan failed; investigate")
    print(json.dumps(p,indent=2))
