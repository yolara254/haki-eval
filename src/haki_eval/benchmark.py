"""Loading, validating and splitting synthetic benchmark records."""

from __future__ import annotations

import hashlib
import json
from collections.abc import Iterable
from pathlib import Path

ALLOWED_DOCUMENT_TYPES = {
    "bail_application",
    "charge_sheet",
    "witness_statement",
    "court_order",
    "hearing_notice",
}
REQUIRED_FIELDS = {
    "document_id",
    "document_type",
    "title",
    "text",
    "language",
    "synthetic",
    "annotations",
}


class BenchmarkValidationError(ValueError):
    """Raised when a benchmark record violates the published data contract."""


def load_jsonl(path: str | Path) -> list[dict]:
    records = []
    with Path(path).open(encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, start=1):
            if not line.strip():
                continue
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError as exc:
                message = f"Invalid JSON on line {line_number}: {exc}"
                raise BenchmarkValidationError(message) from exc
    validate_records(records)
    return records


def validate_records(records: Iterable[dict]) -> None:
    seen = set()
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            raise BenchmarkValidationError(f"Record {index} must be a JSON object")
        missing = REQUIRED_FIELDS - record.keys()
        if missing:
            raise BenchmarkValidationError(f"Record {index} missing fields: {sorted(missing)}")
        document_id = record["document_id"]
        if not isinstance(document_id, str) or not document_id.strip() or document_id in seen:
            raise BenchmarkValidationError(f"Record {index} has a blank or duplicate document_id")
        seen.add(document_id)
        if record["document_type"] not in ALLOWED_DOCUMENT_TYPES:
            raise BenchmarkValidationError(f"Record {document_id} has an unsupported document_type")
        if record["synthetic"] is not True:
            raise BenchmarkValidationError(f"Record {document_id} is not explicitly marked synthetic")
        if not isinstance(record["text"], str) or not record["text"].strip():
            raise BenchmarkValidationError(f"Record {document_id} has empty text")
        if not isinstance(record["language"], str) or not record["language"].strip():
            raise BenchmarkValidationError(f"Record {document_id} has an invalid language")
        if not isinstance(record["title"], str) or not record["title"].strip():
            raise BenchmarkValidationError(f"Record {document_id} has an empty title")
        if not isinstance(record["annotations"], list):
            raise BenchmarkValidationError(f"Record {document_id} annotations must be a list")
        for annotation in record["annotations"]:
            if not isinstance(annotation, dict) or set(annotation) != {"label", "text"}:
                raise BenchmarkValidationError(f"Record {document_id} has malformed annotation")
            if not all(isinstance(annotation[key], str) and annotation[key].strip() for key in ("label", "text")):
                raise BenchmarkValidationError(f"Record {document_id} has blank annotation values")
            if annotation["text"] not in record["text"]:
                message = f"Annotation {annotation['text']!r} is not present in {document_id} text"
                raise BenchmarkValidationError(message)


def document_type_coverage(records: Iterable[dict]) -> dict[str, int]:
    counts = {kind: 0 for kind in sorted(ALLOWED_DOCUMENT_TYPES)}
    for record in records:
        kind = record["document_type"]
        counts[kind] = counts.get(kind, 0) + 1
    return counts


def split_by_document(
    records: Iterable[dict], *, seed: str = "haki-eval-v1", train: float = 0.70, dev: float = 0.15
) -> dict[str, str]:
    """Assign each document deterministically to one split using a stable hash.

    The split is document-level (never page/row-level). This initial utility is
    not stratified; report per-type counts and use a fixed seed in every run.
    """
    if train <= 0 or dev < 0 or train + dev >= 1:
        raise ValueError("Require train > 0, dev >= 0 and train + dev < 1")
    assignments = {}
    for record in records:
        doc_id = record["document_id"]
        digest = hashlib.sha256(f"{seed}:{doc_id}".encode("utf-8")).hexdigest()
        bucket = int(digest[:8], 16) / 0xFFFFFFFF
        assignments[doc_id] = "train" if bucket < train else "dev" if bucket < train + dev else "test"
    return assignments
