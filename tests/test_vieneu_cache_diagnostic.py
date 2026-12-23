from pathlib import Path
from scripts.kiem_tra_model_vieneu import MODEL_DIR, CODEC_DIR, MODEL_REQUIRED, CODEC_REQUIRED, inspect_cache


def _snapshot(cache: Path, repo: str, files: tuple[str, ...]) -> None:
    snap = cache / "hub" / repo / "snapshots" / "test-revision"
    for rel in files:
        path = snap / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b"test")


def test_cache_diagnostic_accepts_complete_vieneu_and_codec(tmp_path):
    _snapshot(tmp_path, MODEL_DIR, MODEL_REQUIRED)
    _snapshot(tmp_path, CODEC_DIR, CODEC_REQUIRED)
    result = inspect_cache(tmp_path)
    assert result["ready"] is True
    assert result["missing_model"] == []
    assert result["missing_codec"] == []


def test_cache_diagnostic_reports_missing_codec_file(tmp_path):
    _snapshot(tmp_path, MODEL_DIR, MODEL_REQUIRED)
    _snapshot(tmp_path, CODEC_DIR, CODEC_REQUIRED[:-1])
    result = inspect_cache(tmp_path)
    assert result["ready"] is False
    assert result["missing_codec"] == [CODEC_REQUIRED[-1]]


def test_cache_diagnostic_reports_no_model_snapshot(tmp_path):
    result = inspect_cache(tmp_path)
    assert result["ready"] is False
    assert result["model_snapshot"] is None
    assert len(result["missing_model"]) == len(MODEL_REQUIRED)
