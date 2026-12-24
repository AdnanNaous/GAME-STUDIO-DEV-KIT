import unittest
from reference_lookup import normal, select, show_shots, stats, match, read, limit, creator_search

FIXTURE=[
    {"id":"steam:1","title":"Valheim","category":"survival","tags":["world","lighting","building"],
     "source":"https://store.steampowered.com/app/1/","question":"Study warm refuge.",
     "screenshots":["https://cdn.example/1.jpg","https://cdn.example/2.jpg","https://cdn.example/3.jpg"]},
    {"id":"steam:2","title":"Persona 5 Royal","category":"stylized-rpg","tags":["ui","art","motion"],
     "source":"https://store.steampowered.com/app/2/","question":"Study menu hierarchy.",
     "screenshots":["https://cdn.example/3.jpg"]},
]
class TestLookup(unittest.TestCase):
    def test_exact(self):self.assertEqual(select(FIXTURE,"Valheim")["games"][0]["id"],"steam:1")
    def test_alias(self):self.assertEqual(select(FIXTURE,"menu")["games"][0]["id"],"steam:2")
    def test_surface(self):self.assertIn("loading",select(FIXTURE,"loading")["surface_archives"])
    def test_category(self):self.assertEqual(select(FIXTURE,"", "survival")["games"][0]["id"],"steam:1")
    def test_bounded(self):self.assertEqual(len(select(FIXTURE,"",n=1)["games"]),1)
    def test_missing(self):self.assertEqual(select(FIXTURE,"nonexistent")["games"],[])
    def test_no_shots_in_find(self): self.assertNotIn("screenshots",select(FIXTURE,"Valheim")["games"][0])
    def test_shot_page(self):self.assertEqual(show_shots(FIXTURE,"1",1,1)["next_offset"],2)
    def test_shot_end(self):self.assertIsNone(show_shots(FIXTURE,"1",2,1)["next_offset"])
    def test_exact_numeric(self):self.assertEqual(match(FIXTURE,"2")["title"],"Persona 5 Royal")
    def test_unique_images(self):self.assertEqual(stats(FIXTURE)["unique_publisher_still_links"],3)
    def test_no_fake_platform_count(self):self.assertFalse(stats(FIXTURE)["external_archive_counts_included"])
    def test_limit(self):
        for val in ("0","13"):
            with self.assertRaises(Exception):limit(val)
    def test_creator_query(self):
        result=creator_search("trim sheets",2)
        self.assertLessEqual(len(result["sources"]),2)
        self.assertTrue(any("trim" in i["title"].lower() for i in result["sources"]))
        self.assertTrue(all(i["url"].startswith("https://www.youtube.com/") for i in result["sources"]))
    def test_creator_no_invented_transcript(self):
        result=creator_search("Crimson Desert",3)
        self.assertTrue(result["sources"])
        self.assertTrue(all("transcript" in i["source_form"] or "metadata only" in i["source_form"] for i in result["sources"]))
    def test_actual_catalog(self):
        data=read();info=stats(data)
        self.assertGreater(info["games"],100)
        self.assertGreater(info["unique_publisher_still_links"],1000)
        self.assertEqual(len({i["id"] for i in data}),len(data))
        self.assertIn("Valheim",[i["title"] for i in data])
        for i in data:
            self.assertTrue(i["source"].startswith("https://"))
            self.assertEqual(len(set(i.get("screenshots",[]))),len(i.get("screenshots",[])))
if __name__=="__main__":unittest.main()
