import pytest

from apps.news_reading_profiles import PROFILES, build_infer_options, get_profile, prepare_news_text
from apps.prosody import ProsodySettings, plan_speech


def test_all_reading_profiles_have_distinct_pause_rhythm():
    assert set(PROFILES) == {"news", "inspiring", "standard"}
    news = build_infer_options("news")
    inspiring = build_infer_options("inspiring")
    standard = build_infer_options("standard")
    assert news["sentence_ms"] < inspiring["sentence_ms"]
    assert news["paragraph_ms"] < inspiring["paragraph_ms"]
    assert standard["sentence_ms"] < news["sentence_ms"]


def test_profile_values_create_expected_speech_plan():
    profile = get_profile("news")
    settings = ProsodySettings(
        comma_ms=profile.comma_ms,
        semicolon_ms=profile.semicolon_ms,
        sentence_ms=profile.sentence_ms,
        paragraph_ms=profile.paragraph_ms,
        max_chars=profile.max_unit_chars,
    )
    units = plan_speech("Cán bộ, chiến sĩ.\n\nQuyết tâm hoàn thành nhiệm vụ.", settings)
    assert units[1].pause_after_ms == profile.paragraph_ms
    assert units[-1].pause_after_ms == profile.sentence_ms


def test_invalid_profile_is_rejected():
    with pytest.raises(ValueError):
        get_profile("cinematic")


def test_news_text_normalization_preserves_content():
    assert prepare_news_text("  Tin\t mới.\n\n  Nội dung  ") == "Tin mới.\n\nNội dung"
