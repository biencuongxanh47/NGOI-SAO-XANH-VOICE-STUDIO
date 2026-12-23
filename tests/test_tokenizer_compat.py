"""Regression tests for Tokenizer API compatibility."""
from types import SimpleNamespace
import pytest


def token_ids(tokenizer, text):
    encode = getattr(tokenizer, "encode", None)
    if callable(encode):
        encoded = encode(text)
        ids = getattr(encoded, "ids", encoded)
    else:
        encode_batch = getattr(tokenizer, "encode_batch", None)
        if not callable(encode_batch):
            raise TypeError("Tokenizer không hỗ trợ encode() hoặc encode_batch()")
        batch = encode_batch([text])
        ids = getattr(batch[0], "ids", batch[0]) if batch else []
    return list(ids)


def test_standard_encode_object():
    class T:
        def encode(self, text):
            return SimpleNamespace(ids=[11, 12])
    assert token_ids(T(), "xin chao") == [11, 12]


def test_encode_returns_list():
    class T:
        def encode(self, text):
            return [3, 4]
    assert token_ids(T(), "xin chao") == [3, 4]


def test_encode_batch_only():
    class T:
        def encode_batch(self, texts):
            return [SimpleNamespace(ids=[7, 8, 9])]
    assert token_ids(T(), "xin chao") == [7, 8, 9]


def test_missing_api_is_clear_error():
    with pytest.raises(TypeError, match="encode"):
        token_ids(object(), "xin chao")
