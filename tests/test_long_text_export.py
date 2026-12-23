import tempfile
import unittest
from pathlib import Path
import numpy as np

from apps.long_text_export import export_long_text


class FakeEngine:
    def infer(self, text, **kwargs):
        return np.ones(240, dtype=np.float32) * 0.1


class LongTextExportTests(unittest.TestCase):
    def test_wav_export_and_progress(self):
        progress = []
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "result.wav"
            out = export_long_text(
                FakeEngine(), ("Đây là câu thử nghiệm. " * 60), target,
                max_chars=180, min_chars=50,
                progress=lambda done, total: progress.append((done, total)),
            )
            self.assertTrue(out.exists())
            self.assertGreater(out.stat().st_size, 44)
            self.assertTrue(progress)
            self.assertEqual(progress[-1][0], progress[-1][1])

    def test_rejects_unsupported_extension(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                export_long_text(FakeEngine(), "Xin chào.", Path(tmp) / "a.ogg")


if __name__ == "__main__":
    unittest.main()
