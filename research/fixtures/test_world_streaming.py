import unittest
from world_streaming import World, Residency

class WorldTests(unittest.TestCase):
    def scenario(self, observed):
        w=World()
        w.schedule(10,"a","npc_far","walking")
        w.schedule(20,"b","npc_far","shop")
        w.schedule(20,"b","npc_far","shop")
        w.schedule(15,"c","npc_near","rest")
        for t in range(31):
            w.advance(t)
            if observed(t):
                w.visible(["npc_far","npc_near"])
        return w

    def test_camera_independence_and_idempotency(self):
        a=self.scenario(lambda t: True)
        b=self.scenario(lambda t: False)
        c=self.scenario(lambda t:t%2)
        self.assertEqual(a.log,b.log)
        self.assertEqual(a.log,c.log)
        self.assertEqual(len(a.log),3)
        self.assertEqual(a.actors["npc_far"],"shop")

    def test_catchup_order(self):
        w=World()
        w.schedule(10,"b","distant","work")
        w.schedule(10,"a","distant","wake")
        w.advance(100)
        self.assertEqual([e[1] for e in w.log],["a","b"])
        self.assertEqual(w.actors["distant"],"work")

    def test_monotonic(self):
        w=World()
        w.advance(10)
        with self.assertRaises(ValueError): w.advance(9)
        with self.assertRaises(ValueError): w.schedule(2,"a","npc","state")

class StreamingTests(unittest.TestCase):
    def test_proxy_and_rotation_do_not_reload(self):
        r=Residency(30)
        gen=r.request("east",10,True)
        self.assertEqual(r.representation("east",True),"proxy")
        r.complete("east",gen)
        r.activate()
        for i in range(120):
            self.assertEqual(r.representation("east",bool(i%2)),"full" if i%2 else "culled")
            r.request("east",10)
        self.assertEqual(r.loads,1)
        self.assertEqual(r.used,10)

    def test_reservation_and_activation_budget(self):
        r=Residency(15,max_inflight=2)
        a=r.request("a",6)
        b=r.request("b",6)
        self.assertIsNone(r.request("c",4))
        self.assertIsNone(r.request("d",1))
        r.complete("a",a)
        r.complete("b",b)
        self.assertEqual(r.activate(1),1)
        self.assertEqual(r.activate(1),1)
        self.assertEqual(r.used,12)

    def test_cancellation_stale_callback(self):
        r=Residency(10)
        g1=r.request("a",10)
        self.assertTrue(r.cancel("a"))
        g2=r.request("a",10)
        self.assertNotEqual(g1,g2)
        self.assertFalse(r.complete("a",g1))
        self.assertTrue(r.complete("a",g2))
        self.assertFalse(r.complete("a",g2))

    def test_failure_releases_reservation(self):
        r=Residency(10)
        g=r.request("a",10)
        self.assertFalse(r.complete("a",g,False))
        self.assertEqual(r.used,0)
        self.assertEqual(r.representation("a",True),"proxy")

    def test_cooldown_and_pinning(self):
        r=Residency(20,cooldown=5)
        r.request("a",10,True)
        r.request("b",10)
        r.undesire("a",0)
        r.undesire("b",0)
        r.collect(4)
        self.assertEqual(r.used,20)
        r.request("b",10)
        r.collect(5)
        self.assertEqual(r.used,20)
        r.undesire("b",6)
        r.collect(11)
        self.assertEqual(r.used,10)
        self.assertIn("a",r.cells)
        r.unpin("a")
        r.undesire("a",12)
        r.collect(17)
        self.assertEqual(r.used,0)

if __name__=="__main__":
    unittest.main()
