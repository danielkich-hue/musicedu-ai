import unittest
from pathlib import Path
from streamlit.testing.v1 import AppTest


class InterfaceTests(unittest.TestCase):
    def test_generate_and_switch_language(self):
        app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / "app.py")).run()
        self.assertFalse(app.exception)
        app.button[0].click().run()
        self.assertFalse(app.exception)
        self.assertTrue(any("Avaliação formativa" in m.value for m in app.markdown))
        app.radio[0].set_value("en").run()
        app.button[0].click().run()
        self.assertFalse(app.exception)
        self.assertTrue(any("Formative assessment" in m.value for m in app.markdown))


if __name__ == "__main__":
    unittest.main()
