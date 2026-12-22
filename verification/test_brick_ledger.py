import unittest,tempfile,pathlib,sys,copy,json,subprocess
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]))
from brick_ledger import validate,next_brick
def brick(k,state='planned',deps=None):
 return dict(id=k,title='Unique area '+k,status=state,release='V1',depends_on=deps or [],goal='Teach the core interaction',entry='Start from existing camp',core_loop='Explore, solve, receive reward, return',content='Distinct NPC and encounter, hidden item',exit='Checkpoint and gate',integration='Existing inventory and quest contracts',continuity='Save version unchanged and true canon',acceptance='Actual playable loop and save reload',next_hook='Linked optional route')
class T(unittest.TestCase):
 def setUp(self):
  self.t=tempfile.TemporaryDirectory();self.p=pathlib.Path(self.t.name)
  self.d=dict(schema=1,project='Example',user_intent='A dark mystery in a small village',genre='horror',engine_version='Godot 4.5',canon='No magic',release_goal='One complete mystery',baseline_ref='abc',bricks=[brick('A'),brick('B',deps=['A'])])
  for p in ['play.txt','regression.txt','build.txt','integration.txt','review.txt']: (self.p/p).write_text('example fixture evidence')
 def tearDown(self):self.t.cleanup()
 def verified(self,k=0):
  x=self.d['bricks'][k];x['status']='verified';x['verified_ref']='new-commit';x['result']='loop verified in fixture';x['evidence']=dict(playtest='play.txt',regression='regression.txt',build='build.txt',integration='integration.txt',review='review.txt')
 def invalid(self):self.assertRaises(ValueError,validate,self.p,self.d)
 def test_valid(self):self.assertEqual(len(validate(self.p,self.d)[0]),2)
 def test_new_next(self):self.assertEqual(next_brick(self.p,self.d)['brick']['id'],'A')
 def test_active_preserved(self):self.d['bricks'][0]['status']='active';self.assertEqual(next_brick(self.p,self.d)['status'],'continue-active')
 def test_unfinished_dependency(self):self.d['bricks'][1]['status']='active';self.invalid()
 def test_dependency_satisfied(self):self.verified();self.assertEqual(next_brick(self.p,self.d)['brick']['id'],'B')
 def test_blocked(self):self.d['bricks'][0].update(status='blocked',blocker='Missing asset');self.assertEqual(next_brick(self.p,self.d)['status'],'blocked-review')
 def test_missing_blocker(self):self.d['bricks'][0]['status']='blocked';self.invalid()
 def test_duplicate(self):self.d['bricks'][1]['id']='A';self.invalid()
 def test_cycle(self):self.d['bricks'][0]['depends_on']=['B'];self.invalid()
 def test_missing_dep(self):self.d['bricks'][1]['depends_on']=['C'];self.invalid()
 def test_two_active(self):self.d['bricks'][0]['status']='active';self.d['bricks'][1].update(status='active',depends_on=[]);self.invalid()
 def test_empty_loop(self):self.d['bricks'][0]['core_loop']='';self.invalid()
 def test_unverified_proof(self):self.d['bricks'][0]['status']='verified';self.invalid()
 def test_missing_file(self):self.verified();(self.p/'play.txt').unlink();self.invalid()
 def test_outside_evidence(self):self.verified();self.d['bricks'][0]['evidence']['playtest']='../x';self.invalid()
 def test_released_requires_ref(self):self.verified();self.d['bricks'][0]['status']='released';self.invalid()
 def test_no_new_branch_when_all_done(self):self.verified();self.verified(1);self.assertEqual(next_brick(self.p,self.d)['status'],'no-eligible-brick')
 def test_cli_no_mutation(self):
  f=self.p/'ledger.json';f.write_text(json.dumps(self.d));prev=f.read_bytes();exe=pathlib.Path(__file__).resolve().parent/'brick_ledger.py'
  if not exe.exists():exe=exe.parent.parent/'brick_ledger.py'
  r=subprocess.run([sys.executable,str(exe),'next','--project',str(self.p),'--ledger',str(f)],capture_output=True,text=True);self.assertEqual(r.returncode,0,r.stderr);self.assertEqual(prev,f.read_bytes())
if __name__=='__main__':unittest.main()
