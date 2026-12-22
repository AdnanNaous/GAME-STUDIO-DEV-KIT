import unittest
from feedback_timeline import ActionSpec, Cue, FeedbackTimeline

class Tests(unittest.TestCase):
    def setUp(self):
        self.events=[]
        self.t=FeedbackTimeline(self.events.append)
        self.spec=ActionSpec("fantasy-action",4,3,5,
            on_start=(Cue("animation","ready"),Cue("audio","anticipation")),
            on_active=(Cue("vfx","trail",True),Cue("audio","motion")),
            on_hit=(Cue("vfx","spark"),Cue("audio","material-contact")),
            on_miss=(Cue("audio","air-tail"),),
            on_recovery=(Cue("animation","recover"),),
            on_end=(Cue("ui","ready-state"),))
    def start(self):self.assertTrue(self.t.start("a",self.spec))
    def names(self):return [e.name for e in self.events]
    def cue_starts(self,asset):return [e for e in self.events if e.name=="cue.start" and e.cue.asset==asset]
    def test_immediate(self):
        self.start()
        self.assertEqual(self.events[0].name,"action.accepted")
        self.assertEqual(self.events[0].tick,0)
        self.assertTrue(self.cue_starts("anticipation"))
    def test_reject_overlap_and_duplicate_action(self):
        self.start()
        self.assertFalse(self.t.start("b",self.spec))
        self.t.advance(12)
        self.assertFalse(self.t.start("a",self.spec))
    def test_no_early_or_stale_contact(self):
        self.start()
        self.assertFalse(self.t.resolve_contact("a","1"))
        self.t.advance(4)
        self.assertFalse(self.t.resolve_contact("old","1"))
    def test_active_exact_boundary(self):
        self.start();self.t.advance(4)
        self.assertEqual(self.t.state,"active")
        self.assertTrue(self.t.resolve_contact("a","1"))
        self.t.advance(3)
        self.assertEqual(self.t.state,"recovery")
        self.assertFalse(self.t.resolve_contact("a","2"))
    def test_contacts_deduplicated_and_no_fake_miss(self):
        self.start();self.t.advance(4)
        self.assertTrue(self.t.resolve_contact("a","1"))
        self.assertFalse(self.t.resolve_contact("a","1"))
        self.assertTrue(self.t.resolve_contact("a","2"))
        self.t.advance(8)
        self.assertEqual(len(self.cue_starts("spark")),2)
        self.assertNotIn("contact.none",self.names())
    def test_miss_only_once_no_impact(self):
        self.start();self.t.advance(12)
        self.assertEqual(self.names().count("contact.none"),1)
        self.assertEqual(len(self.cue_starts("spark")),0)
    def test_persistent_cleanup(self):
        self.start();self.t.advance(4)
        self.assertTrue(self.t.live)
        self.t.advance(3)
        self.assertFalse(self.t.live)
        self.assertEqual([e.cue.asset for e in self.events if e.name=="cue.stop"],["trail"])
    def test_interrupt_cleans_once(self):
        self.start();self.t.advance(4)
        self.assertTrue(self.t.interrupt("a","stagger"))
        self.assertFalse(self.t.interrupt("a"))
        self.assertEqual(self.t.state,"idle")
        self.assertNotIn("action.finished",self.names())
        self.assertFalse(self.t.live)
    def test_pause(self):
        self.start();self.t.advance(4)
        self.t.set_paused(True);self.t.advance(1000)
        self.assertEqual(self.t.tick,4)
        self.assertFalse(self.t.resolve_contact("a","1"))
        self.t.set_paused(False)
        self.assertTrue(self.t.resolve_contact("a","1"))
    def test_frame_chunking_no_contacts(self):
        self.start();self.t.advance(50);a=list(self.events)
        self.setUp();self.start()
        for _ in range(50):self.t.advance(1)
        self.assertEqual(self.events,a)
    def test_reload_cleans_and_never_replays(self):
        self.start();self.t.advance(4);self.t.reset_for_load()
        self.assertFalse(self.t.live)
        self.assertEqual(self.t.state,"idle")
        before=list(self.events); self.t.advance(50)
        self.assertEqual(self.events,before)
    def test_invalid_spec_and_delta(self):
        with self.assertRaises(ValueError): ActionSpec("bad",0,1,1)
        with self.assertRaises(ValueError): self.t.advance(-1)
        with self.assertRaises(ValueError): Cue("bad","x")
    def test_large_step_records_scheduled_ticks(self):
        self.start(); self.t.advance(99)
        self.assertEqual([(e.name,e.tick) for e in self.events if e.name.startswith("phase.") or e.name=="action.finished"],
                         [("phase.active",4),("phase.recovery",7),("action.finished",12)])
        self.assertEqual(self.t.tick,99)
if __name__=="__main__":unittest.main()
