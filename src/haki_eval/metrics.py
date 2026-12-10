"""Dependency-free evaluation metrics with explicit denominator semantics."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import asdict, dataclass


def _distance(a: list[str], b: list[str]) -> int:
    if len(a) < len(b):
        a, b = b, a
    previous = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        current = [i]
        for j, y in enumerate(b, 1):
            current.append(min(previous[j] + 1, current[j - 1] + 1, previous[j - 1] + (x != y)))
        previous = current
    return previous[-1]


def _rate(reference: str, hypothesis: str, words: bool) -> float:
    if not isinstance(reference, str) or not isinstance(hypothesis, str):
        raise TypeError("reference and hypothesis must be strings")
    a, b = (reference.split(), hypothesis.split()) if words else (list(reference), list(hypothesis))
    if not a:
        return 0.0 if not b else 1.0
    return _distance(a, b) / len(a)


def wer(reference: str, hypothesis: str) -> float:
    """Word error rate; empty/empty is 0 and empty/non-empty is 1 by convention."""
    return _rate(reference, hypothesis, True)


def cer(reference: str, hypothesis: str) -> float:
    """Character error rate; empty/empty is 0 and empty/non-empty is 1 by convention."""
    return _rate(reference, hypothesis, False)


@dataclass(frozen=True)
class BinaryMetrics:
    true_positive: int
    false_positive: int
    false_negative: int
    precision: float
    recall: float
    f1: float

    def to_dict(self) -> dict:
        return asdict(self)


def identifier_detection_metrics(expected: Iterable[str], detected: Iterable[str]) -> BinaryMetrics:
    """Set-based exact-label metrics; duplicate labels are collapsed.

    Empty-set conventions: precision=1 with no detections, recall=1 with no
    expected labels, and F1=0 only when both rates sum to zero.
    """
    e, d = set(expected), set(detected)
    tp, fp, fn = len(e & d), len(d - e), len(e - d)
    p = tp / (tp + fp) if tp + fp else 1.0
    r = tp / (tp + fn) if tp + fn else 1.0
    f = 2 * p * r / (p + r) if p + r else 0.0
    return BinaryMetrics(tp, fp, fn, p, r, f)


@dataclass(frozen=True)
class LeakageResult:
    checked_count: int
    leaked: tuple[str, ...]

    @property
    def leakage_count(self) -> int:
        return len(self.leaked)

    @property
    def leakage_rate(self) -> float:
        return self.leakage_count / self.checked_count if self.checked_count else 0.0

    def to_dict(self) -> dict:
        return {
            "checked_count": self.checked_count,
            "leakage_count": self.leakage_count,
            "leakage_rate": self.leakage_rate,
            "leaked": list(self.leaked),
        }


def pseudonymisation_coverage(expected_identifiers: Iterable[str], text: str) -> float:
    """Share of supplied exact identifier strings absent from transformed text.

    This is not semantic detection. An empty expected set returns 1.0.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    identifiers = {x for x in expected_identifiers if x}
    return sum(x not in text for x in identifiers) / len(identifiers) if identifiers else 1.0


def exact_string_leakage(sensitive_strings: Iterable[str], text: str) -> LeakageResult:
    """Find supplied non-empty strings appearing verbatim in text.

    Cannot detect variants, aliases, indirect identifiers or strings not supplied.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    strings = tuple(sorted({x for x in sensitive_strings if x}))
    return LeakageResult(len(strings), tuple(x for x in strings if x in text))
