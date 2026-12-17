import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from cidades_historicas.core import (analyze, century_of, chart_svg,
                                     demo_stops, distance_m, filter_stops,
                                     order_stops, story_for)
from cidades_historicas.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestGuia(unittest.TestCase):
    def test_demo_chrono(self):
        s = analyze(demo_stops(), city="Vila do Calçamento")
        self.assertEqual(s["count"], 8)
        self.assertEqual(s["span_years"], 199)
        self.assertEqual(s["oldest_year"], 1698)
        self.assertEqual(s["newest_year"], 1897)
        self.assertEqual(s["total_visit_min"], 260)
        self.assertEqual(s["route"][0]["name"], "Forte do Morro")
        self.assertEqual(s["route"][-1]["name"], "Teatro da Vila")
        self.assertEqual(s["fit"], "half_day")
        self.assertAlmostEqual(s["total_min"],
                               s["total_visit_min"] + s["total_walk_min"],
                               places=1)

    def test_shortest_not_longer_and_start(self):
        chrono = analyze(demo_stops(), order="chrono")
        short = analyze(demo_stops(), order="shortest",
                        start="Teatro da Vila")
        self.assertEqual(short["route"][0]["name"], "Teatro da Vila")
        self.assertEqual(len({p["name"] for p in short["route"]}), 8)
        near = analyze(demo_stops(), order="shortest")
        self.assertLessEqual(near["total_walk_m"], chrono["total_walk_m"])

    def test_century_distance_filter(self):
        self.assertEqual(century_of(1698), 17)
        self.assertEqual(century_of(1800), 18)
        self.assertEqual(century_of(1801), 19)
        stops = demo_stops()
        self.assertAlmostEqual(distance_m(stops[0], stops[0]), 0.0)
        self.assertEqual(len(filter_stops(stops, type_="church")), 1)
        self.assertEqual(len(filter_stops(stops, century=18)), 4)
        self.assertEqual(order_stops(stops)[0]["year"], 1698)

    def test_stories_trilingual(self):
        for stop in demo_stops():
            for lang in ("en", "pt", "es"):
                self.assertTrue(story_for(stop, lang), (stop["name"], lang))
        self.assertNotEqual(story_for(demo_stops()[0], "en"),
                            story_for(demo_stops()[0], "pt"))
        self.assertEqual(story_for({"story": "x"}, "es"), "x")

    def test_errors(self):
        with self.assertRaises(ValueError):
            analyze([])
        with self.assertRaises(ValueError):
            analyze([dict(demo_stops()[0], type="castle")])
        with self.assertRaises(ValueError):
            analyze([dict(demo_stops()[0], visit_min=0)])
        with self.assertRaises(ValueError):
            analyze(demo_stops() + [demo_stops()[0]])
        with self.assertRaises(ValueError):
            analyze(demo_stops(), order="random")
        with self.assertRaises(ValueError):
            analyze(demo_stops(), order="shortest", start="Nowhere")

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(demo_stops()), chart_svg(demo_stops()))
        self.assertIn("Forte do Morro", chart_svg(demo_stops()))
        self.assertIn("1698", chart_svg(demo_stops()))

    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage",
                       "ara1386-lang", 'data-lang="en"', 'data-lang="pt"',
                       'data-lang="es"', "/api/roteiro"]:
            self.assertIn(needle, PAGE)
        keys = ["title", "subtitle", "route", "routehint", "order",
                "chrono", "shortest", "indicators", "stops", "walk",
                "visit", "total", "span", "fit", "half_day", "full_day",
                "two_days", "itinerary", "century", "minutes", "meters",
                "try", "tryhint", "analyze", "limits", "square", "church",
                "museum", "fort", "street", "market", "bridge", "theatre",
                "house", "ok", "err"]
        for key in keys:
            self.assertEqual(
                len(re.findall(r'(?<![A-Za-z_])' + key + r':"', PAGE)), 3, key)

    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png",
                         "assets/grafico.svg", "13860"]:
                self.assertIn(link, txt, f)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/cidade.json"),
                  encoding="utf-8") as fh:
            data = json.load(fh)
        s = analyze(data["stops"], order=data["order"], city=data["city"])
        self.assertEqual(s["count"], 8)
        self.assertEqual(s["total_min"], 276.8)


if __name__ == "__main__":
    unittest.main()
