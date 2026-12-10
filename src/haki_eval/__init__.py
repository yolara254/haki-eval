"""HAKI-EVAL: metrics for responsible AI evaluation."""

from .metrics import (
    BinaryMetrics,
    LeakageResult,
    cer,
    exact_string_leakage,
    identifier_detection_metrics,
    pseudonymisation_coverage,
    wer,
)

__all__ = [
    "BinaryMetrics",
    "LeakageResult",
    "cer",
    "exact_string_leakage",
    "identifier_detection_metrics",
    "pseudonymisation_coverage",
    "wer",
]
__version__ = "0.1.0"
