import numpy as np
import pytest
from apps.long_text_tts import synthesize_long_text

class FakeEngine:
    def __init__(self): self.calls=[]
    def infer(self, text, **kwargs):
        self.calls.append((text, kwargs))
        return np.ones(100, dtype=np.float32)

def test_synthesizes_chunks_and_reports_progress():
    engine=FakeEngine(); updates=[]
    result=synthesize_long_text(engine, ('Đây là câu thử nghiệm. ' * 70), max_chars=120,
                                min_chars=20, pause_ms=0, voice='Hai Dang',
                                progress=lambda done,total: updates.append((done,total)))
    assert len(engine.calls) > 1
    assert result.chunks_completed == result.chunks_total == len(engine.calls)
    assert updates[-1] == (len(engine.calls), len(engine.calls))
    assert engine.calls[0][1]['voice'] == 'Hai Dang'
    assert result.audio.dtype == np.float32

def test_empty_text_rejected():
    with pytest.raises(ValueError):
        synthesize_long_text(FakeEngine(), '   ')

def test_cancelled_before_first_chunk():
    with pytest.raises(InterruptedError):
        synthesize_long_text(FakeEngine(), 'Xin chào.', cancelled=lambda: True)
