"""Standards-compliant validation for the synthetic HAKI-EVAL datasets."""

from __future__ import annotations

import json
import xml.etree.ElementTree as ET
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[2]
DATASET_FILES = (
    "datasets/synthetic/kenyan_legal_documents.jsonl",
    "datasets/synthetic/kenyan_legal_documents_v0.2.jsonl",
)
OCR_MANIFEST = "datasets/scanned_synthetic/ground_truth.jsonl"
BENCHMARK_SCHEMA = "datasets/schema/benchmark-record.schema.json"
OCR_SCHEMA = "datasets/schema/ocr-ground-truth.schema.json"


def _load_schema(root: Path, relative_path: str) -> Draft202012Validator:
    schema_path = root / relative_path
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema)


def _load_jsonl(path: Path, label: str, validator: Draft202012Validator) -> tuple[list[dict], list[str]]:
    records: list[dict] = []
    errors: list[str] = []
    seen_ids: set[str] = set()
    if not path.is_file():
        return records, [f"{label}: file not found: {path}"]

    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        try:
            record = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"{label}:{line_number}: invalid JSON: {exc.msg}")
            continue

        records.append(record)
        for error in sorted(validator.iter_errors(record), key=lambda item: tuple(str(part) for part in item.path)):
            location = ".".join(str(part) for part in error.absolute_path) or "<record>"
            errors.append(f"{label}:{line_number}: {location}: {error.message}")

        if isinstance(record, dict):
            document_id = record.get("document_id")
            if isinstance(document_id, str):
                if document_id in seen_ids:
                    errors.append(f"{label}:{line_number}: duplicate document_id {document_id!r}")
                seen_ids.add(document_id)

    return records, errors


def validate_datasets(root: str | Path = ROOT) -> dict:
    """Validate all benchmark JSONL and OCR manifest records and referenced SVG assets."""
    root = Path(root).resolve()
    benchmark_validator = _load_schema(root, BENCHMARK_SCHEMA)
    ocr_validator = _load_schema(root, OCR_SCHEMA)
    errors: list[str] = []
    benchmark_records: list[dict] = []
    benchmark_ids: set[str] = set()

    for relative_path in DATASET_FILES:
        records, file_errors = _load_jsonl(root / relative_path, relative_path, benchmark_validator)
        errors.extend(file_errors)
        benchmark_records.extend(records)
        for record in records:
            if isinstance(record, dict) and isinstance(record.get("document_id"), str):
                benchmark_ids.add(record["document_id"])

    ocr_records, ocr_errors = _load_jsonl(root / OCR_MANIFEST, OCR_MANIFEST, ocr_validator)
    errors.extend(ocr_errors)
    ocr_ids: set[str] = set()

    for index, record in enumerate(ocr_records, start=1):
        if not isinstance(record, dict):
            continue
        document_id = record.get("document_id")
        if isinstance(document_id, str):
            if document_id in ocr_ids:
                errors.append(f"{OCR_MANIFEST}:{index}: duplicate document_id {document_id!r}")
            ocr_ids.add(document_id)

        source_id = record.get("source_record_id")
        if source_id not in benchmark_ids:
            errors.append(
                f"{OCR_MANIFEST}:{index}: source_record_id {source_id!r} "
                "does not match a benchmark document_id"
            )

        image_path = record.get("image_path")
        if not isinstance(image_path, str):
            continue
        asset = (root / image_path).resolve()
        if root not in asset.parents:
            errors.append(f"{OCR_MANIFEST}:{index}: image_path escapes repository root")
            continue
        if not asset.is_file():
            errors.append(f"{OCR_MANIFEST}:{index}: referenced asset does not exist: {image_path}")
            continue
        if asset.suffix.lower() != ".svg":
            errors.append(f"{OCR_MANIFEST}:{index}: expected an SVG master: {image_path}")
            continue

        try:
            svg_root = ET.parse(asset).getroot()
        except ET.ParseError as exc:
            errors.append(f"{OCR_MANIFEST}:{index}: invalid SVG XML in {image_path}: {exc}")
            continue

        visible_text = " ".join(
            element.text.strip()
            for element in svg_root.iter()
            if element.tag.endswith("text") and element.text and element.text.strip()
        )
        if visible_text != record.get("reference_text"):
            errors.append(
                f"{OCR_MANIFEST}:{index}: reference_text does not exactly match "
                f"visible SVG text in {image_path}"
            )
        if "SYNTHETIC TRAINING FIXTURE" not in visible_text:
            errors.append(f"{OCR_MANIFEST}:{index}: SVG lacks the prominent synthetic notice")

    return {
        "status": "passed" if not errors else "failed",
        "benchmark_record_count": len(benchmark_records),
        "ocr_manifest_record_count": len(ocr_records),
        "errors": errors,
    }
