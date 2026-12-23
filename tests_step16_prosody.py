import unittest
from apps.prosody import ProsodySettings, plan_speech, total_silence_ms

class ProsodyTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(plan_speech("\n  "), [])
    def test_sentence_and_paragraph_pauses(self):
        units = plan_speech("Xin chào. Đây là tin.\n\nKết thúc.")
        self.assertEqual(units[1].pause_after_ms, 560)
        self.assertEqual(units[-1].boundary, "sentence")
    def test_long_text_not_cut_inside_word(self):
        units = plan_speech("từ " * 200, ProsodySettings(max_chars=100))
        self.assertTrue(all(len(u.text) <= 100 for u in units))
        self.assertTrue(all(u.text and not u.text.endswith(" ") for u in units))
    def test_pause_total(self):
        units = plan_speech("Một câu, hai vế.")
        self.assertGreater(total_silence_ms(units), 0)
    def test_settings_validation(self):
        with self.assertRaises(ValueError):
            ProsodySettings(sentence_ms=4000)

if __name__ == "__main__":
    unittest.main()
