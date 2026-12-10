"""Exact field/value extraction metrics for structured synthetic annotations."""
from __future__ import annotations

from collections.abc import Iterable, Mapping

from .metrics import identifier_detection_metrics


def _normalise(values: Iterable[str]) -> set[str]:
    result = set()
    for value in values:
        if not isinstance(value, str):
            raise TypeError("extraction values must be strings")
        value = " ".join(value.split()).casefold()
        if value:
            result.add(value)
    return result


def _normalise_fields(fields: Mapping[str, Iterable[str]]) -> dict[str, set[str]]:
    if not isinstance(fields, Mapping):
        raise TypeError("fields must be a mapping of field names to string iterables")
    result = {}
    for field, values in fields.items():
        if not isinstance(field, str) or not field.strip():
            raise ValueError("field names must be non-empty strings")
        if isinstance(values, str):
            raise TypeError(f"values for {field!r} must be an iterable, not a string")
        result[field] = _normalise(values)
    return result


def _rates(tp: int, fp: int, fn: int) -> dict:
    precision = tp / (tp + fp) if tp + fp else 1.0
    recall = tp / (tp + fn) if tp + fn else 1.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {"true_positive": tp, "false_positive": fp, "false_negative": fn,
            "precision": precision, "recall": recall, "f1": f1}


def extraction_field_metrics(expected: Mapping[str, Iterable[str]],
                             predicted: Mapping[str, Iterable[str]]) -> dict:
    """Exact field/value metrics; a value assigned to the wrong field is FP+FN.

    Matching is case-insensitive with repeated whitespace collapsed. It is not
    fuzzy or semantic matching.
    """
    gold, output = _normalise_fields(expected), _normalise_fields(predicted)
    by_field = {}
    tp = fp = fn = 0
    for field in sorted(gold.keys() | output.keys()):
        metric = identifier_detection_metrics(gold.get(field, set()), output.get(field, set()))
        by_field[field] = metric.to_dict()
        tp += metric.true_positive
        fp += metric.false_positive
        fn += metric.false_negative
    macro_f1 = sum(item["f1"] for item in by_field.values()) / len(by_field) if by_field else 1.0
    return {"micro": _rates(tp, fp, fn), "macro_f1": macro_f1, "by_field": by_field}


def load_extraction_jsonl(path: str) -> list[dict]:
    """Load JSONL records containing a unique document_id and a fields mapping."""
    import json
    from pathlib import Path

    records, seen = [], set()
    with Path(path).open(encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, start=1):
            if not line.strip():
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"Invalid JSON on line {line_number}: {exc}") from exc
            if not isinstance(record, dict):
                raise ValueError(f"Line {line_number} must contain a JSON object")
            document_id = record.get("document_id")
            if not isinstance(document_id, str) or not document_id.strip():
                raise ValueError(f"Line {line_number} has no valid document_id")
            if document_id in seen:
                raise ValueError(f"Duplicate document_id: {document_id}")
            seen.add(document_id)
            _normalise_fields(record.get("fields"))
            records.append({"document_id": document_id, "fields": record["fields"]})
    return records


def evaluate_extraction_records(gold_records: list[dict], predicted_records: list[dict]) -> dict:
    """Evaluate per document and aggregate TP/FP/FN without cross-document deduplication."""
    gold = {item["document_id"]: item["fields"] for item in gold_records}
    predicted = {item["document_id"]: item["fields"] for item in predicted_records}
    ids = sorted(gold.keys() | predicted.keys())
    per_document, totals, field_totals = {}, [0, 0, 0], {}
    for document_id in ids:
        result = extraction_field_metrics(gold.get(document_id, {}), predicted.get(document_id, {}))
        per_document[document_id] = result
        micro = result["micro"]
        for index, key in enumerate(("true_positive", "false_positive", "false_negative")):
            totals[index] += micro[key]
        for field, metrics in result["by_field"].items():
            counts = field_totals.setdefault(field, [0, 0, 0])
            for index, key in enumerate(("true_positive", "false_positive", "false_negative")):
                counts[index] += metrics[key]
    by_field = {field: _rates(*counts) for field, counts in sorted(field_totals.items())}
    macro_f1 = sum(item["f1"] for item in by_field.values()) / len(by_field) if by_field else 1.0
    return {
        "document_count": len(ids),
        "gold_document_count": len(gold),
        "prediction_document_count": len(predicted),
        "micro": _rates(*totals),
        "macro_f1": macro_f1,
        "by_field": by_field,
        "per_document": per_document,
    }
