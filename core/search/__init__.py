"""Инструменты текстового поиска."""

from .text_matching import (
    FUZZY_THRESHOLD,
    FUZZY_THRESHOLD_MAX,
    FUZZY_THRESHOLD_MIN,
    SEARCH_MODE_FAST,
    SEARCH_MODE_FUZZY,
    TEXT_SEARCH_MODE_LABELS,
    fuzzy_match_series,
    fuzzy_match_value,
    normalize_fuzzy_threshold,
    normalize_text,
    strict_match_series,
    strict_match_value,
)

__all__ = [
    "FUZZY_THRESHOLD",
    "FUZZY_THRESHOLD_MAX",
    "FUZZY_THRESHOLD_MIN",
    "SEARCH_MODE_FAST",
    "SEARCH_MODE_FUZZY",
    "TEXT_SEARCH_MODE_LABELS",
    "normalize_fuzzy_threshold",
    "normalize_text",
    "strict_match_series",
    "strict_match_value",
    "fuzzy_match_series",
    "fuzzy_match_value",
]
