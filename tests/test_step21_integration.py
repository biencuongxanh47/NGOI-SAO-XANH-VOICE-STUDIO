import numpy as np

from apps.prosody import ProsodySettings
from apps.web_stream import _write_prosody_speech


class Sink:
    def __init__(self):
        self.blocks = []
    def write(self, data):
        self.blocks.append(np.asarray(data, dtype=np.float32).copy())


def test_profile_settings_reach_real_stream_writer(monkeypatch):
    import apps.web_stream as web_stream
    monkeypatch.setattr(web_stream, "_dict_applies", lambda: False)
    sink = Sink()
    calls = []
    def infer(text):
        calls.append(text)
        return np.ones(100, dtype=np.float32)

    settings = ProsodySettings(comma_ms=10, semicolon_ms=20,
                               sentence_ms=30, paragraph_ms=40, max_chars=420)
    samples = _write_prosody_speech(
        sink, "Câu thứ nhất.\n\nCâu thứ hai.", 1000, infer, 1.0,
        settings=settings,
    )
    assert calls == ["Câu thứ nhất.", "Câu thứ hai."]
    # 2 x 100 audio samples + sentence pause 30 ms + paragraph pause 40 ms.
    assert samples == 270
    assert sum(len(block) for block in sink.blocks) == 270


def test_manual_pause_tag_is_preserved(monkeypatch):
    import apps.web_stream as web_stream
    monkeypatch.setattr(web_stream, "_dict_applies", lambda: False)
    sink = Sink()
    calls = []
    def infer(text):
        calls.append(text)
        return np.ones(100, dtype=np.float32)

    settings = ProsodySettings(comma_ms=0, semicolon_ms=0,
                               sentence_ms=0, paragraph_ms=0, max_chars=420)
    samples = _write_prosody_speech(
        sink, "Xin chào.[nghỉ 2s]Tiếp tục.", 1000, infer, 1.0,
        settings=settings,
    )
    assert calls == ["Xin chào.", "Tiếp tục."]
    assert samples == 2200


def test_cancel_is_checked_before_each_inference(monkeypatch):
    import threading
    import pytest
    import apps.web_stream as web_stream
    monkeypatch.setattr(web_stream, "_dict_applies", lambda: False)
    cancelled = threading.Event()
    cancelled.set()
    calls = []
    with pytest.raises(web_stream._ClientGone):
        _write_prosody_speech(Sink(), "Xin chào.", 1000,
                              lambda text: calls.append(text), 1.0,
                              cancelled=cancelled)
    assert calls == []
