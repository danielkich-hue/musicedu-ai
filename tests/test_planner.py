import unittest
from musicedu.planner import LEVELS, THEMES, SUPPORTS, generate_plan


class PlannerTests(unittest.TestCase):
    def test_all_valid_combinations(self):
        for level in LEVELS:
            for theme in THEMES:
                if level.startswith("ei") and theme == "recorder":
                    continue
                for lang in ("pt", "en"):
                    for duration in (10, 35, 50, 90):
                        with self.subTest(level=level, theme=theme, lang=lang, duration=duration):
                            p = generate_plan(level, theme, duration, lang)
                            self.assertEqual(sum(s.minutes for s in p.steps), duration)
                            self.assertTrue(all(s.minutes > 0 for s in p.steps))
                            self.assertTrue(p.codes and p.objective and p.materials)
                            self.assertIn(p.title, p.to_markdown())

    def test_invalid_inputs(self):
        for args in (("x", "rhythm", 35), ("ef3", "x", 35),
                     ("ef3", "rhythm", 9), ("ef3", "rhythm", 91),
                     ("ef3", "rhythm", 35.5), ("ef3", "rhythm", True),
                     ("ef3", "rhythm", 35, "xx"), ("ei02", "recorder", 35),
                     ("ef3", "rhythm", 35, "pt", ("unknown",))):
            with self.subTest(args=args), self.assertRaises(ValueError):
                generate_plan(*args)

    def test_accessibility_and_deduplication(self):
        p = generate_plan("ef3", "rhythm", 35, "pt", ("motor", "motor", "attention"))
        self.assertEqual(len(p.accessibility), 3)
        self.assertIn(SUPPORTS["motor"][0], p.accessibility)

    def test_bilingual(self):
        p = generate_plan("ef3", "notation", 35, "pt")
        e = generate_plan("ef3", "notation", 35, "en")
        self.assertNotEqual(p.title, e.title)
        self.assertEqual(p.codes, e.codes)
        self.assertIn("Formative assessment", e.to_markdown())
        self.assertIn("Avaliação formativa", p.to_markdown())

    def test_bncc_age_groups(self):
        for level, prefix in (("ei01", "EI01"), ("ei02", "EI02"), ("ei03", "EI03"), ("ef5", "EF15")):
            self.assertTrue(all(c.startswith(prefix) for c in generate_plan(level, "rhythm", 30).codes))

    def test_deterministic(self):
        self.assertEqual(generate_plan("ef4", "voice", 50), generate_plan("ef4", "voice", 50))

    def test_baby_safety(self):
        p = generate_plan("ei01", "notation", 20)
        self.assertIn("supervisionada", p.steps[2].activity)
        self.assertIn("grandes", p.materials)


if __name__ == "__main__":
    unittest.main()
