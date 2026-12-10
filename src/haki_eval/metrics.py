"""Baseline evaluation metrics. Use synthetic or explicitly authorised data only."""
from collections.abc import Sequence


def precision_recall_f1(true_positive: int, false_positive: int, false_negative: int) -> dict[str, float]:
    if min(true_positive, false_positive, false_negative) < 0:
        raise ValueError("Counts must be non-negative")
    p_den = true_positive + false_positive
    r_den = true_positive + false_negative
    precision = true_positive / p_den if p_den else 0.0
    recall = true_positive / r_den if r_den else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {"precision": precision, "recall": recall, "f1": f1}


def _distance(a: Sequence, b: Sequence) -> int:
    previous = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        current = [i]
        for j, y in enumerate(b, 1):
            current.append(min(current[j - 1] + 1, previous[j] + 1, previous[j - 1] + (x != y)))
        previous = current
    return previous[-1]


def word_error_rate(reference: str, hypothesis: str) -> float:
    ref, hyp = reference.split(), hypothesis.split()
    if not ref:
        return 0.0 if not hyp else 1.0
    return _distance(ref, hyp) / len(ref)


def character_error_rate(reference: str, hypothesis: str) -> float:
    ref, hyp = list(reference), list(hypothesis)
    if not ref:
        return 0.0 if not hyp else 1.0
    return _distance(ref, hyp) / len(ref)
