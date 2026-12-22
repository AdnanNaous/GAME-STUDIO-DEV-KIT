#!/usr/bin/env python3
"""Read-only production brick ledger: validate dependencies and return a bounded next task.
No engine migration, source editing, asset import or publishing. Structural proof only.
"""
from pathlib import Path
import argparse,json,sys,re
STATUSES={'planned','active','blocked','verified','released','retired'}
ID=re.compile(r'^[A-Za-z0-9][A-Za-z0-9_-]{0,63}$')
REQUIRED=('goal','entry','core_loop','content','exit','integration','continuity','acceptance','next_hook')
PROOF=('playtest','regression','build','integration','review')
def meaningful(x):return isinstance(x,str) and bool(x.strip()) and len(x)<=4000
def require_text(obj,keys,label):
 if not isinstance(obj,dict):raise ValueError(label+' is not an object')
 for k in keys:
  if not meaningful(obj.get(k)):raise ValueError(label+' missing/invalid '+k)
def evidence(root,v):
 if not isinstance(v,str) or not v or ':' in v or '\\' in v:raise ValueError('invalid evidence path')
 p=Path(v)
 if p.is_absolute() or '..' in p.parts:raise ValueError('unsafe evidence path')
 f=root
 for part in p.parts:
  f=f/part
  if f.is_symlink():raise ValueError('symlink evidence')
 if not f.is_file() or not f.resolve().is_relative_to(root) or f.stat().st_size==0:raise ValueError('missing or empty evidence: '+v)
 return v
def validate(root,doc):
 root=Path(root).resolve()
 if not root.is_dir():raise ValueError('project root not found')
 if not isinstance(doc,dict) or doc.get('schema')!=1:raise ValueError('unsupported ledger schema')
 require_text(doc,['project','user_intent','genre','engine_version','canon','release_goal','baseline_ref'],'project')
 items=doc.get('bricks')
 if not isinstance(items,list) or not items or len(items)>500:raise ValueError('1–500 bricks per ledger; archive separately when necessary')
 by={}
 for item in items:
  require_text(item,('id','title','status','release',*REQUIRED),'brick')
  k=item['id'];state=item['status']
  if not ID.fullmatch(k) or k in by or state not in STATUSES:raise ValueError('invalid/duplicate id or status: '+k)
  deps=item.get('depends_on')
  if not isinstance(deps,list) or not all(isinstance(x,str) for x in deps) or len(set(deps))!=len(deps):raise ValueError('invalid dependencies: '+k)
  by[k]=item
  if state=='blocked' and not meaningful(item.get('blocker')):raise ValueError('blocked brick missing blocker: '+k)
  if state in ('verified','released'):
   proof=item.get('evidence');require_text(proof,PROOF,'proof '+k)
   for p in PROOF:evidence(root,proof[p])
   require_text(item,('verified_ref','result'),'verified '+k)
   if state=='released':require_text(item,('release_ref',),'released '+k)
 active=[i for i in items if i['status']=='active'];blocked=[i for i in items if i['status']=='blocked']
 if len(active)>1:raise ValueError('one active integrated brick; use parallel tasks inside it')
 for k,item in by.items():
  for dep in item['depends_on']:
   if dep not in by or dep==k:raise ValueError('missing or self dependency: '+k)
   if item['status'] in ('active','verified','released') and by[dep]['status'] not in ('verified','released'):raise ValueError('unfinished dependency: '+k+' -> '+dep)
 visiting=set();done=set()
 def visit(k):
  if k in visiting:raise ValueError('dependency cycle: '+k)
  if k in done:return
  visiting.add(k)
  for dep in by[k]['depends_on']:visit(dep)
  visiting.remove(k);done.add(k)
 for k in by:visit(k)
 return by,active,blocked
def packet(item):
 keys=['id','title','status','release','goal','entry','core_loop','content','exit','integration','continuity','acceptance','next_hook','blocker','depends_on']
 return {k:(item[k][:700] if isinstance(item[k],str) else item[k]) for k in keys if k in item}
def next_brick(root,doc):
 by,active,blocked=validate(root,doc)
 if active:return {'status':'continue-active','brick':packet(active[0]),'rule':'Finish this integrated brick and prove its acceptance. Do not expand scope.'}
 if blocked:return {'status':'blocked-review','brick':packet(blocked[0]),'rule':'Resolve the blocker or explicitly replan; do not silently mark it complete or overwrite progress.'}
 eligible=[i for i in by.values() if i['status']=='planned' and all(by[d]['status'] in ('verified','released') for d in i['depends_on'])]
 if eligible:return {'status':'next-candidate','brick':packet(eligible[0]),'rule':'Review current user intent and dependencies; activate explicitly. No ledger change made.'}
 return {'status':'no-eligible-brick','rule':'Review completed roadmap or unresolved dependencies with actual project evidence.'}
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('command',choices=['check','next']);ap.add_argument('--project',required=True);ap.add_argument('--ledger',required=True);a=ap.parse_args()
 try:
  root=Path(a.project).resolve();lp=Path(a.ledger).resolve();evidence(root,lp.relative_to(root).as_posix());doc=json.loads(lp.read_text(encoding='utf-8'))
  if a.command=='next':r=next_brick(root,doc)
  else:
   by,active,blocked=validate(root,doc);r={'status':'structure-valid','total':len(by),'active':[i['id'] for i in active],'blocked':[i['id'] for i in blocked],'verified':sum(i['status']=='verified' for i in by.values()),'released':sum(i['status']=='released' for i in by.values()),'release_ready':False,'note':'Evidence presence and dependency consistency only. Inspect actual game and review quality.'}
  print(json.dumps(r,indent=2,ensure_ascii=False))
 except (ValueError,OSError,AttributeError,TypeError,KeyError) as e:print(json.dumps({'status':'blocked','reason':str(e)}));sys.exit(1)
if __name__=='__main__':main()
