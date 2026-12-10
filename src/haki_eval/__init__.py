"""HAKI-EVAL: metrics and benchmark utilities for responsible AI evaluation."""

from .benchmark import (
    ALLOWED_DOCUMENT_TYPES,
    BenchmarkValidationError,
    document_type_coverage,
    load_jsonl,
    split_by_document,
    validate_records,
)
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
    "ALLOWED_DOCUMENT_TYPES",
    "BenchmarkValidationError",
    "BinaryMetrics",
    "LeakageResult",
    "cer",
    "document_type_coverage",
    "exact_string_leakage",
    "identifier_detection_metrics",
    "load_jsonl",
    "pseudonymisation_coverage",
    "split_by_document",
    "validate_records",
    "wer",
]
__version__ = "0.1.0"
