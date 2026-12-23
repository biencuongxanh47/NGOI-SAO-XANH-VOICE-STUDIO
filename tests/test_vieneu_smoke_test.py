from pathlib import Path
import types
import sys
import numpy as np
import scripts.kiem_thu_sinh_am_vieneu as smoke


def test_smoke_test_uses_existing_cache_and_writes_wav(tmp_path, monkeypatch):
    model = tmp_path / "hub" / smoke.__dict__["find_ready_cache"].__module__.split(".")[0]
    # Build fake report paths; the model object itself is replaced below.
    snap = tmp_path / "model-snapshot"
    codec = tmp_path / "codec-snapshot"
    (snap / "onnx_int8").mkdir(parents=True)
    codec.mkdir()
    monkeypatch.setattr(smoke, "find_ready_cache", lambda explicit=None: {"model_snapshot": snap, "codec_snapshot": codec})

    class FakeEngine:
        _default_voice = "Hải Đăng"
        def infer(self, text, voice, apply_watermark):
            assert text
            assert voice == "Hải Đăng"
            return np.ones(4800, dtype=np.float32)
        def save(self, audio, output):
            Path(output).write_bytes(b"W" * 2048)
        def close(self):
            pass
    fake_module = types.SimpleNamespace(Vieneu=lambda **kwargs: FakeEngine())
    monkeypatch.setitem(sys.modules, "vieneu", fake_module)
    out = smoke.run_smoke_test("Xin chào", tmp_path / "out.wav")
    assert out.is_file() and out.stat().st_size == 2048
