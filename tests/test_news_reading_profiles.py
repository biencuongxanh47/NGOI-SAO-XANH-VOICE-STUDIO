import unittest
from apps.news_reading_profiles import PROFILES, build_infer_options, get_profile, prepare_news_text

class NewsReadingProfileTests(unittest.TestCase):
    def test_three_profiles_exist(self):
        self.assertEqual(set(PROFILES), {"news", "inspiring", "standard"})
    def test_speed_and_pause_are_valid(self):
        for key in PROFILES:
            opts = build_infer_options(key)
            self.assertGreater(opts["speed"], 0)
            self.assertGreaterEqual(opts["pause_ms"], 0)
    def test_text_cleanup_preserves_numbers(self):
        source = "  Mốc 42,ngày 23/12/2026\n\n  hoàn thành.  "
        result = prepare_news_text(source)
        self.assertEqual(result, "Mốc 42, ngày 23/12/2026\n\nhoàn thành.")
    def test_unknown_profile_rejected(self):
        with self.assertRaises(ValueError):
            get_profile("unknown")

if __name__ == "__main__":
    unittest.main()
