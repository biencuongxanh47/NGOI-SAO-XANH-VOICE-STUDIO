"""Utilities for splitting long Vietnamese narration into TTS-safe chunks.

Keeps source text intact (apart from whitespace normalization at chunk edges),
prioritizes paragraph/sentence boundaries, and never emits empty chunks.
"""
from __future__ import annotations
import re
from typing import List

_SENTENCE_END = re.compile(r'(?<=[.!?…])\s+')


def split_long_text(text: str, max_chars: int = 900, min_chars: int = 250) -> List[str]:
    """Split narration into chunks no longer than max_chars where possible.

    Paragraphs and sentence boundaries are preferred. An individual unbroken
    token longer than max_chars is split as a last resort to honor the limit.
    Whitespace between chunks is normalized to a single space; text content and
    punctuation are preserved.
    """
    if not isinstance(text, str):
        raise TypeError('text must be a string')
    if max_chars < 1:
        raise ValueError('max_chars must be >= 1')
    if min_chars < 1 or min_chars > max_chars:
        raise ValueError('min_chars must be between 1 and max_chars')
    source = re.sub(r'\s+', ' ', text).strip()
    if not source:
        return []
    paragraphs = [p.strip() for p in re.split(r'\n\s*\n', text.strip()) if p.strip()]
    # Normalize each paragraph while retaining paragraph order.
    paragraphs = [re.sub(r'\s+', ' ', p).strip() for p in paragraphs]
    units: List[str] = []
    for paragraph in paragraphs:
        sentences = [s.strip() for s in _SENTENCE_END.split(paragraph) if s.strip()]
        for sentence in sentences:
            if len(sentence) <= max_chars:
                units.append(sentence)
            else:
                # Long sentence: split at whitespace, then hard-split only a
                # single oversized token.
                words = sentence.split(' ')
                part = ''
                for word in words:
                    if len(word) > max_chars:
                        if part:
                            units.append(part); part = ''
                        units.extend(word[i:i + max_chars] for i in range(0, len(word), max_chars))
                    elif not part:
                        part = word
                    elif len(part) + 1 + len(word) <= max_chars:
                        part += ' ' + word
                    else:
                        units.append(part); part = word
                if part:
                    units.append(part)
    chunks: List[str] = []
    current = ''
    for unit in units:
        candidate = unit if not current else current + ' ' + unit
        if len(candidate) <= max_chars:
            current = candidate
        else:
            if current:
                chunks.append(current)
            current = unit
    if current:
        chunks.append(current)
    # Merge a short tail into its predecessor when the size limit allows it.
    if len(chunks) > 1 and len(chunks[-1]) < min_chars:
        merged = chunks[-2] + ' ' + chunks[-1]
        if len(merged) <= max_chars:
            chunks[-2:] = [merged]
    return chunks
