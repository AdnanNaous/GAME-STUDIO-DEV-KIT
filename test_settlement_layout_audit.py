import copy
import json
from pathlib import Path
import unittest
from settlement_layout_audit import audit, overlap, polygon
from settlement_layout_demo import generate

BASE=json.loads((Path(__file__).parent/"examples"/"settlement-layout.example.json").read_text())
class LayoutTests(unittest.TestCase):
    def fresh(self):return copy.deepcopy(BASE)
    def codes(self,p):return {e["code"] for e in audit(p)["errors"]}
    def test_valid(self):self.assertEqual(audit(BASE)["status"],"layout-structure-valid")
    def test_overlap(self):
        p=self.fresh();p["buildings"][1]["parts"]=[[[-3,5],[2,5],[2,7],[-3,7]]]
        self.assertIn("footprint_overlap",self.codes(p))
    def test_narrow(self):
        p=self.fresh();p["edges"][0]["width_m"]=.5
        self.assertIn("narrow_path",self.codes(p))
    def test_blocked(self):
        p=self.fresh();p["obstacles"][0]["parts"]=[[[-1,-1],[1,-1],[1,1],[-1,1]]]
        self.assertIn("blocked_corridor",self.codes(p))
    def test_unreachable(self):
        p=self.fresh();p["edges"].pop(2)
        self.assertIn("unreachable_public_door", self.codes(p))
        self.assertIn("unreachable_journey",self.codes(p))
    def test_private(self):
        p=self.fresh();p["edges"].pop(3)
        self.assertIn("unreachable_private_door",self.codes(p))
    def test_missing_door(self):
        p=self.fresh();p["buildings"][0]["doors"]=[]
        self.assertIn("missing_door",self.codes(p))
    def test_inward(self):
        p=self.fresh();p["nodes"][3]["xy"]=[-4,5]
        self.assertIn("blocked_door_approach",self.codes(p))
    def test_door_off_boundary(self):
        p=self.fresh();p["buildings"][0]["doors"][0]["threshold"]=[-4,5]
        self.assertIn("door_not_on_outer_boundary",self.codes(p))
    def test_visual_only(self):
        p=self.fresh();p["buildings"][0].update(access="visual_only",reason="distant facade",doors=[])
        self.assertEqual(audit(p)["status"],"layout-structure-valid")
    def test_bad_convex(self):
        p=self.fresh();p["buildings"][0]["parts"]=[[[0,0],[2,2],[0,2],[2,0]]]
        with self.assertRaises(ValueError):audit(p)
    def test_touch_vs_intersect(self):
        a=polygon([[0,0],[2,0],[2,2],[0,2]])
        b=polygon([[2,0],[4,0],[4,2],[2,2]])
        c=polygon([[1.5,1],[3,0],[4,2],[2,3]])
        self.assertFalse(overlap(a,b));self.assertTrue(overlap(a,c))
    def test_duplicate_door(self):
        p=self.fresh();p["buildings"][0]["doors"]*=2
        with self.assertRaises(ValueError):audit(p)
    def test_cross_plane(self):
        p=self.fresh();p["nodes"][1]["plane"]="upper"
        self.assertIn("cross_plane_unverified",self.codes(p))
    def test_spacing(self):
        p=self.fresh();p["buildings"][1]["parts"]=[[[-1.5,4],[2,4],[2,8],[-1.5,8]]]
        self.assertIn("building_gap",self.codes(p))
    def test_generated(self):
        for seed in range(20):
            self.assertEqual(audit(generate(seed,12))["status"],"layout-structure-valid",seed)
    def test_seed_repeat(self):
        self.assertEqual(generate(3,6),generate(3,6))
        self.assertNotEqual(generate(3,6),generate(4,6))
if __name__=="__main__":unittest.main()
