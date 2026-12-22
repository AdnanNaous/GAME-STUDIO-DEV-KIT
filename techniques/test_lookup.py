import unittest
from lookup import load_catalog,rank

class LookupTests(unittest.TestCase):
    def setUp(self):self.rows=load_catalog()
    def test_schema_and_unique_ids(self):
        self.assertEqual(len(self.rows),127)
        self.assertEqual(len(set(r["id"] for r in self.rows)),127)
        self.assertGreaterEqual(len(set(r["domain"] for r in self.rows)),10)
    def test_bodycam(self):self.assertIn("render.bodycam",[r["id"] for r in rank(self.rows,"bodycam lens distortion")])
    def test_lod(self):self.assertIn("mesh.lod",[r["id"] for r in rank(self.rows,"high poly LOD distance mesh",domain="mesh")])
    def test_cinematic(self):self.assertIn("camera.cinematic",[r["id"] for r in rank(self.rows,"shot intro outro reveal",domain="camera")])
    def test_music(self):self.assertIn("sound.music",[r["id"] for r in rank(self.rows,"adaptive music boss village OST",domain="audio")])
    def test_persistent(self):self.assertIn("game.persist",[r["id"] for r in rank(self.rows,"persistent streamed world state",domain="runtime")])
    def test_nonmatching(self):self.assertEqual(rank(self.rows,"zzzzqqqq-not-a-known-thing-999999"),[])
    def test_limit_domain(self):
        rows=rank(self.rows,"animation",domain="animation",limit=2)
        self.assertEqual(len(rows),2)
        self.assertTrue(all(r["domain"]=="animation" for r in rows))
    def test_case(self):
        self.assertEqual(rank(self.rows,"BODYCAM"),rank(self.rows,"bodycam"))
if __name__=="__main__":unittest.main()
