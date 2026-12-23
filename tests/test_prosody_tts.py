import numpy as np
import pytest
from apps.prosody import ProsodySettings
from apps.prosody_tts import synthesize_with_prosody

class DummyEngine:
    def __init__(self): self.calls = []
    def infer(self, text, **kwargs):
        self.calls.append((text, kwargs))
        return np.ones(100, dtype=np.float32)

def test_prosody_synthesis_adds_sentence_and_paragraph_pauses():
    engine = DummyEngine(); updates = []
    result = synthesize_with_prosody(
        engine, "Xin chào.\n\nĐây là bản tin.", voice="north_male",
        sample_rate=1000,
        settings=ProsodySettings(comma_ms=10, semicolon_ms=20, sentence_ms=30, paragraph_ms=40, max_chars=420),
        progress=lambda done, total: updates.append((done, total)),
    )
    assert result.units_completed == result.units_total == 2
    assert result.silence_ms == 70
    assert len(result.audio) == 200 + 70
    assert all(call[1]["voice"] == "north_male" for call in engine.calls)
    assert updates[-1] == (2, 2)

def test_cancel_before_inference():
    engine = DummyEngine()
    with pytest.raises(InterruptedError):
        synthesize_with_prosody(engine, "Xin chào.", cancelled=lambda: True)
    assert engine.calls == []

def test_empty_text_rejected():
    with pytest.raises(ValueError): synthesize_with_prosody(DummyEngine(), "  \n ")
