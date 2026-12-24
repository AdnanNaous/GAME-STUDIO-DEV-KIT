#!/usr/bin/env python3
"""Read-only 2D settlement plan audit. Geometry/graph evidence only, not navmesh/runtime proof."""
import argparse
from collections import deque
import json
import math
from pathlib import Path
import sys

EPS=1e-7

def point(v):
    if not isinstance(v,list) or len(v)!=2 or any(isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x) for x in v):
        raise ValueError("expected finite [x,y] in metres")
    return tuple(float(x) for x in v)

def positive(v, name, allow_zero=False):
    if isinstance(v,bool) or not isinstance(v,(int,float)) or not math.isfinite(v) or v<0 or (v==0 and not allow_zero):
        raise ValueError("invalid "+name)
    return float(v)

def label(v,name):
    if not isinstance(v,str) or not v.strip() or len(v)>120:raise ValueError("invalid "+name)
    return v

def dist(a,b):return math.hypot(a[0]-b[0],a[1]-b[1])
def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def edges(p):return list(zip(p,p[1:]+p[:1]))
def pdist(p,a,b):
    dx=b[0]-a[0];dy=b[1]-a[1];den=dx*dx+dy*dy
    if den<EPS:return dist(p,a)
    t=max(0.,min(1.,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/den))
    return dist(p,(a[0]+t*dx,a[1]+t*dy))
def seg_intersects(a,b,c,d):
    # Endpoint contact and collinear contact included.
    o=(cross(a,b,c),cross(a,b,d),cross(c,d,a),cross(c,d,b))
    def opposite(u,v):return (u>EPS and v<-EPS) or (u<-EPS and v>EPS)
    if opposite(o[0],o[1]) and opposite(o[2],o[3]):return True
    return any(pdist(p,x,y)<=EPS for p,x,y in ((c,a,b),(d,a,b),(a,c,d),(b,c,d)))
def sdist(a,b,c,d):
    if seg_intersects(a,b,c,d):return 0.
    return min(pdist(a,c,d),pdist(b,c,d),pdist(c,a,b),pdist(d,a,b))
def polygon(v):
    p=[point(x) for x in v] if isinstance(v,list) else []
    if len(p)<3 or len(p)>64 or len(set(p))!=len(p):raise ValueError("footprint needs 3-64 distinct convex ordered vertices")
    # Require genuinely convex, non-self-intersecting boundary; both CW and CCW supported.
    turns=[cross(p[i-1],p[i],p[(i+1)%len(p)]) for i in range(len(p))]
    if not (all(t>EPS for t in turns) or all(t<-EPS for t in turns)):
        raise ValueError("footprint must be strictly convex and ordered; use multiple convex parts for concave shapes")
    for i,(a,b) in enumerate(edges(p)):
        for j,(c,d) in enumerate(edges(p)):
            if j>i and j not in ((i+1)%len(p),(i-1)%len(p)) and seg_intersects(a,b,c,d):
                raise ValueError("self-intersecting footprint")
    return p
def inside(p,v,strict=False):
    values=[cross(a,b,p) for a,b in edges(v)]
    if strict:return all(t>EPS for t in values) or all(t<-EPS for t in values)
    return all(t>=-EPS for t in values) or all(t<=EPS for t in values)
def overlap(a,b):
    # Separating axis theorem: true interior intersection, not a shared boundary.
    for x,y in edges(a)+edges(b):
        dx=y[0]-x[0];dy=y[1]-x[1];n=math.hypot(dx,dy);axis=(-dy/n,dx/n)
        av=[p[0]*axis[0]+p[1]*axis[1] for p in a];bv=[p[0]*axis[0]+p[1]*axis[1] for p in b]
        if min(max(av),max(bv))-max(min(av),min(bv))<=EPS:return False
    return True
def gap(a,b):
    if overlap(a,b):return 0.
    return min(sdist(x,y,u,v) for x,y in edges(a) for u,v in edges(b))
def seg_poly(a,b,p):
    if inside(a,p) or inside(b,p):return 0.
    return min(sdist(a,b,x,y) for x,y in edges(p))
def boundary(p,poly):return any(pdist(p,a,b)<=EPS for a,b in edges(poly))
def section(items,name,maxcount):
    if not isinstance(items,list) or len(items)>maxcount:raise ValueError("invalid or too many "+name)
    if not all(isinstance(x,dict) for x in items):raise ValueError("invalid "+name+" entry")
    return items
def plane(x):return label(x.get("plane","ground"),"plane")
def midway(a,b,t):return(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)

def audit(doc):
    if not isinstance(doc,dict) or doc.get("schema")!=1 or doc.get("units")!="metres":raise ValueError("schema 1 with units metres required")
    cfg=doc.get("constraints",{})
    width=positive(cfg.get("min_walk_width_m"),"min_walk_width_m")
    clearance=positive(cfg.get("min_building_gap_m",0),"min_building_gap_m",True)
    objects={};buildings={};nodes={};errors=[]
    def err(code,detail):errors.append({"code":code,"detail":detail})
    for kind in ("buildings","obstacles"):
        for o in section(doc.get(kind,[]),kind,250):
            k=label(o.get("id"),"object id")
            if k in objects:raise ValueError("duplicate object "+k)
            parts=o.get("parts")
            if not isinstance(parts,list) or not 1<=len(parts)<=16:raise ValueError("object needs 1-16 convex parts")
            objects[k]={"plane":plane(o),"parts":[polygon(p) for p in parts],"kind":kind}
            if kind=="buildings":buildings[k]=o
    if not buildings:raise ValueError("no buildings in plan")
    for k,o in buildings.items():
        shared=o.get("shared_wall_with",[])
        if not isinstance(shared,list) or not all(isinstance(v,str) and v in buildings and v!=k for v in shared):raise ValueError("invalid shared_wall_with: "+k)
        for other in shared:
            if k not in buildings[other].get("shared_wall_with",[]):err("asymmetric_shared_wall",k+" "+other)
    objlist=list(objects.items())
    for z,(a,oa) in enumerate(objlist):
        for b,ob in objlist[z+1:]:
            if oa["plane"]!=ob["plane"]:continue
            crosses=any(overlap(pa,pb) for pa in oa["parts"] for pb in ob["parts"])
            if crosses:err("footprint_overlap",f"{a} and {b}")
            elif a in buildings and b in buildings and clearance>0:
                distance=min(gap(pa,pb) for pa in oa["parts"] for pb in ob["parts"])
                shared=b in buildings[a].get("shared_wall_with",[]) and a in buildings[b].get("shared_wall_with",[])
                if distance+EPS<clearance and not (shared and distance<=EPS):
                    err("building_gap",f"{a} and {b}: {distance:.3f}m < {clearance:g}m")
    for n in section(doc.get("nodes",[]),"nodes",1000):
        k=label(n.get("id"),"node id")
        if k in nodes:raise ValueError("duplicate node "+k)
        nodes[k]={"xy":point(n.get("xy")),"plane":plane(n)}
        for obj,o in objects.items():
            if o["plane"]==nodes[k]["plane"] and any(inside(nodes[k]["xy"],p) for p in o["parts"]):
                err("node_in_footprint",k+" inside "+obj)
    hubs=doc.get("hubs")
    if not isinstance(hubs,list) or not hubs or not all(isinstance(n,str) and n in nodes for n in hubs):raise ValueError("at least one existing hub node required")
    adj={k:[] for k in nodes};edgeids=set()
    for e in section(doc.get("edges",[]),"edges",1500):
        a=label(e.get("a"),"edge start");b=label(e.get("b"),"edge end")
        if a not in nodes or b not in nodes or a==b:raise ValueError("edge has unknown/equal endpoints")
        key=tuple(sorted((a,b)))
        if key in edgeids:raise ValueError("duplicate edge")
        edgeids.add(key)
        na,nb=nodes[a],nodes[b];w=positive(e.get("width_m"),"path width")
        if na["plane"]!=nb["plane"]:
            err("cross_plane_unverified",f"{a}->{b}: verify real stairs/bridge/lift in engine; audit only supports same-plane edges");continue
        if dist(na["xy"],nb["xy"])<=EPS:err("zero_length_edge",f"{a}->{b}");continue
        if w+EPS<width:err("narrow_path",f"{a}->{b}: {w:g}m < {width:g}m");continue
        blockers=[k for k,o in objects.items() if o["plane"]==na["plane"] and any(seg_poly(na["xy"],nb["xy"],p)+EPS<w/2 for p in o["parts"])]
        if blockers:
            err("blocked_corridor",f"{a}->{b} intersects clearance of {', '.join(blockers)}");continue
        adj[a].append(b);adj[b].append(a)
    def reach(start):
        seen=set(start);q=deque(start)
        while q:
            for n in adj[q.popleft()]:
                if n not in seen:seen.add(n);q.append(n)
        return seen
    public=reach(hubs);public_door_count=0
    for k,o in buildings.items():
        access=o.get("access","public")
        if access not in ("public","private","visual_only"):raise ValueError("unknown building access")
        if access=="visual_only":
            label(o.get("reason"),"visual-only reason")
        doors=section(o.get("doors",[]),"doors",32)
        if access!="visual_only" and not doors:err("missing_door",k)
        if access=="visual_only" and doors:err("visual_only_has_route",k+" visual-only building cannot claim reachable doors; classify it separately")
        parts=objects[k]["parts"];curplane=objects[k]["plane"]
        door_ids=set()
        for d in doors:
            door_id=label(d.get("id"),"door id")
            if door_id in door_ids:raise ValueError("duplicate door "+k+"/"+door_id)
            door_ids.add(door_id)
            name=k+"/"+door_id
            threshold=point(d.get("threshold"));approach=d.get("approach_node");w=positive(d.get("width_m"),"door width")
            if not isinstance(approach,str) or approach not in nodes:err("missing_approach",name);continue
            if nodes[approach]["plane"]!=curplane:err("door_wrong_plane",name);continue
            if w+EPS<width:err("narrow_door",name)
            if not any(boundary(threshold,p) for p in parts) or any(inside(threshold,p,strict=True) for p in parts):
                err("door_not_on_outer_boundary",name);continue
            ap=nodes[approach]["xy"]
            # Only the threshold may touch the owning wall. Reject inward/tangential approaches.
            if dist(threshold,ap)<=EPS or any(inside(midway(threshold,ap,t),p) for t in (0.01,0.1,0.5,0.9,1.) for p in parts):
                err("blocked_door_approach",name);continue
            if any(seg_poly(midway(threshold,ap,0.001),ap,p)<=EPS for p in parts):
                err("door_approach_crosses_building",name);continue
            blockers=[other for other,ob in objects.items() if other!=k and ob["plane"]==curplane and any(seg_poly(threshold,ap,p)+EPS<w/2 for p in ob["parts"])]
            if blockers:err("obstructed_door",name+" "+", ".join(blockers))
            if access=="public":
                public_door_count+=1
                if approach not in public:err("unreachable_public_door",name)
            elif access=="private" and approach not in public:err("unreachable_private_door",name)
    for j in section(doc.get("journeys",[]),"journeys",1000):
        a=j.get("from");b=j.get("to")
        if not isinstance(a,str) or not isinstance(b,str) or a not in nodes or b not in nodes:raise ValueError("journey unknown node")
        if b not in reach([a]):err("unreachable_journey",f"{a}->{b}")
    return {"status":"layout-structure-valid" if not errors else "repair-required",
        "buildings":len(buildings),"obstacles":len(objects)-len(buildings),"nodes":len(nodes),
        "edges":len(edgeids),"public_doors":public_door_count,"errors":errors,
        "scope":"Declared planar collision-footprint proxies, corridors and graph reachability only. Overhang/terrain/door opening/height/native navmesh/player/NPC/runtime and visual review remain required."}

def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument("plan",type=Path)
    args=a.parse_args()
    try:
        out=audit(json.loads(args.plan.read_text(encoding="utf-8")))
    except (OSError,ValueError,KeyError,TypeError,AttributeError) as exc:
        out={"status":"invalid-input","error":str(exc)}
    print(json.dumps(out,ensure_ascii=False,indent=2))
    return 0 if out["status"]=="layout-structure-valid" else 2
if __name__=="__main__":sys.exit(main())
