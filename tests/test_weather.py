import json
import os
import re
import sys
import unittest

ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, os.path.join(ROOT, "src"))
from planetary_weather.core import (PLANETS, chart_svg, compare, demo_data,
                                    get_planet, wind_category)
from planetary_weather.web import PAGE


class CoreTest(unittest.TestCase):
    def test_eight_planets(self):
        self.assertEqual(len(PLANETS), 8)
        self.assertEqual(PLANETS[2]["name"], "Earth")

    def test_venus_hottest_neptune_windiest(self):
        s = demo_data()["summary"]
        self.assertEqual((s["hottest"], s["hottest_mean_c"]), ("Venus", 464))
        self.assertEqual((s["windiest"], s["windiest_kmh"]), ("Neptune", 2100))
        self.assertEqual(s["mean_temp_gap_c"], 664)

    def test_compare_subset_and_dedupe(self):
        out = compare(["Mars", "earth", "Mars"])
        self.assertEqual(out["summary"]["count"], 2)
        mars = out["planets"][0]
        self.assertEqual(mars["temp_span_c"], 170)
        self.assertAlmostEqual(mars["pressure_vs_earth"], 0.006)

    def test_unknown_planet_rejected(self):
        with self.assertRaises(ValueError):
            get_planet("Pluto")
        with self.assertRaises(ValueError):
            compare([])

    def test_wind_categories(self):
        self.assertEqual(wind_category(0), "airless")
        self.assertEqual(wind_category(100), "storm")
        self.assertEqual(wind_category(2100), "supersonic-jet")

    def test_chart_deterministic(self):
        svg = chart_svg()
        self.assertEqual(svg, chart_svg())
        self.assertIn("Venus", svg)
        self.assertIn("464°", svg)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo", "planets.json")) as fh:
            payload = json.load(fh)
        out = compare(payload["planets"])
        self.assertEqual(out["summary"]["hottest"], "Venus")


class TrilingualTest(unittest.TestCase):
    def _keys(self, lang):
        m = re.search(r'"%s":\{([^}]*)\}' % lang, PAGE)
        self.assertIsNotNone(m, lang)
        return set(re.findall(r'"(\w+)":', m.group(1)))

    def test_i18n_same_keys(self):
        self.assertEqual(self._keys("en"), self._keys("pt"))
        self.assertEqual(self._keys("en"), self._keys("es"))
        self.assertGreater(len(self._keys("en")), 12)

    def test_selector_and_saved_preference(self):
        for marker in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       'localStorage.getItem("ara1446-lang")', '||"en"'):
            self.assertIn(marker, PAGE)

    def test_readmes_exist_and_link(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
                text = fh.read()
            for other in ("README.md", "README.pt-BR.md", "README.es.md"):
                self.assertIn(other, text)


if __name__ == "__main__":
    unittest.main()
