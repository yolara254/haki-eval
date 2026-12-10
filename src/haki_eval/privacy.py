"""Synthetic-data privacy regression helpers for Kenyan identifier patterns.

These conservative pattern checks are evaluation utilities, not a production
pseudonymisation engine or a complete personal-data detector.
"""
from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class IdentifierMatch:
    """A detected candidate identifier and its character span."""

    category: str
    value: str
    start: int
    end: int


_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    (
        "national_id",
        re.compile(
            r"(?i)\b(?:national\s+id|identity\s+(?:number|no\.?)|id\s+(?:number|no\.?))"
            r"\s*[:#-]?\s*(\d{7,8})\b"
        ),
    ),
    (
        "kenyan_phone",
        re.compile(r"(?<!\d)(?:\+?254|0)(?:7\d{8}|1\d{8})(?!\d)"),
    ),
    ("kra_pin", re.compile(r"(?i)\b[A-Z]\d{9}[A-Z]\b")),
    (
        "email",
        re.compile(r"(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b"),
    ),
)


def detect_kenyan_identifiers(text: str) -> tuple[IdentifierMatch, ...]:
    """Return pattern-based candidates in text, ordered by their position.

    National ID detection requires an adjacent label to reduce false positives.
    Phone, KRA PIN and email patterns are syntactic candidates only. Names,
    addresses, dates, aliases and contextual/inferred identities are not covered.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    found: list[IdentifierMatch] = []
    for category, pattern in _PATTERNS:
        for match in pattern.finditer(text):
            value = match.group(1) if category == "national_id" else match.group(0)
            start = match.start(1) if category == "national_id" else match.start()
            end = match.end(1) if category == "national_id" else match.end()
            found.append(IdentifierMatch(category, value, start, end))
    return tuple(sorted(found, key=lambda item: (item.start, item.end, item.category)))


def pseudonymise_detected_identifiers(
    text: str,
    *,
    mapping: dict[tuple[str, str], str] | None = None,
) -> tuple[str, dict[tuple[str, str], str]]:
    """Replace detected candidates with stable category tokens.

    A caller may pass the same mapping across documents to preserve consistency.
    This helper is intentionally small and must not be treated as HAKI's
    production pseudonymisation implementation.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    token_map = {} if mapping is None else mapping
    matches = detect_kenyan_identifiers(text)
    replacements: list[tuple[int, int, str]] = []
    counters: dict[str, int] = {}
    for item in matches:
        key = (item.category, item.value)
        if key not in token_map:
            counters[item.category] = counters.get(item.category, 0) + 1
            token_map[key] = f"{item.category.upper()}_{len(token_map) + 1:03d}"
        replacements.append((item.start, item.end, token_map[key]))
    transformed = text
    for start, end, token in reversed(replacements):
        transformed = transformed[:start] + token + transformed[end:]
    return transformed, token_map
