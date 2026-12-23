from pathlib import Path

from apps import runtime_paths


def _make_cache(root: Path) -> Path:
    model = root / "hub" / "models--pnnbao-ump--VieNeu-TTS-v3-Turbo" / "snapshots"
    model.mkdir(parents=True)
    return root


def test_existing_model_cache_prefers_project_cache(tmp_path, monkeypatch):
    app = tmp_path / "NGOI_SAO_XANH_VOICE_STUDIO"
    app.mkdir()
    expected = _make_cache(app / "models" / "hf_cache")
    monkeypatch.setattr(runtime_paths, "app_root", lambda: app)
    assert runtime_paths._existing_model_cache() == expected


def test_existing_model_cache_finds_backup_cache(tmp_path, monkeypatch):
    app = tmp_path / "NGOI_SAO_XANH_VOICE_STUDIO"
    app.mkdir()
    expected = _make_cache(
        tmp_path / "DNGOI_SAO_XANH_VOICE_STUDIO_BACKUP" / "cit-voice-studio-main" / "models" / "hf_cache"
    )
    monkeypatch.setattr(runtime_paths, "app_root", lambda: app)
    monkeypatch.setattr(Path, "home", classmethod(lambda cls: tmp_path / "empty-home"))
    assert runtime_paths._existing_model_cache() == expected


def test_setup_hf_home_respects_explicit_environment(tmp_path, monkeypatch):
    explicit = tmp_path / "my-hf-cache"
    monkeypatch.setenv("HF_HOME", str(explicit))
    assert runtime_paths.setup_hf_home() == explicit
