from pathlib import Path

import pytest

from haki_eval.benchmark import (
    BenchmarkValidationError,
    document_type_coverage,
    load_jsonl,
    split_by_document,
    validate_records,
)

DATASET = Path(__file__).parents[1] / "datasets" / "synthetic" / "kenyan_legal_documents.jsonl"


def test_synthetic_dataset_loads_and_covers_all_document_types():
    records = load_jsonl(DATASET)
    coverage = document_type_coverage(records)
    assert len(records) == 20
    assert set(coverage.values()) == {4}
    assert all(record["synthetic"] is True for record in records)


def test_rejects_non_synthetic_record():
    record = {
        "document_id": "DOC-X", "document_type": "court_order", "title": "Example",
        "text": "Fictional order", "language": "en", "synthetic": False, "annotations": [],
    }
    with pytest.raises(BenchmarkValidationError, match="not explicitly marked synthetic"):
        validate_records([record])


def test_rejects_annotation_not_in_text():
    record = {
        "document_id": "DOC-X", "document_type": "court_order", "title": "Example",
        "text": "Fictional order", "language": "en", "synthetic": True,
        "annotations": [{"label": "PERSON", "text": "REAL-NAME"}],
    }
    with pytest.raises(BenchmarkValidationError, match="not present"):
        validate_records([record])


def test_rejects_duplicate_document_ids():
    record = {
        "document_id": "DOC-X", "document_type": "court_order", "title": "Example",
        "text": "Fictional order", "language": "en", "synthetic": True, "annotations": [],
    }
    with pytest.raises(BenchmarkValidationError, match="duplicate"):
        validate_records([record, record])


def test_document_split_is_deterministic_and_exclusive():
    records = load_jsonl(DATASET)
    first = split_by_document(records, seed="test-seed")
    second = split_by_document(records, seed="test-seed")
    assert first == second
    assert set(first) == {record["document_id"] for record in records}
    assert set(first.values()) <= {"train", "dev", "test"}


def test_synthetic_ocr_ground_truth_points_to_existing_svg_masters():
    import json
    import xml.etree.ElementTree as ET

    root = Path(__file__).parents[1]
    manifest = root / "datasets" / "scanned_synthetic" / "ground_truth.jsonl"
    records = [json.loads(line) for line in manifest.read_text(encoding="utf-8").splitlines()]
    assert len(records) == 5
    assert all(record["synthetic"] is True for record in records)
    for record in records:
        image_path = root / record["image_path"]
        assert image_path.is_file()
        assert image_path.suffix == ".svg"
        svg_root = ET.parse(image_path).getroot()
        visible_text = " ".join(
            element.text.strip()
            for element in svg_root.iter()
            if element.tag.endswith("text") and element.text
        )
        assert record["reference_text"] in visible_text
        assert record["source_record_id"].startswith("SYN-")
