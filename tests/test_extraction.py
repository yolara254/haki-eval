import json
from pathlib import Path

import pytest

from haki_eval.extraction import (
    evaluate_extraction_records,
    extraction_field_metrics,
    load_extraction_jsonl,
)

ROOT = Path(__file__).parents[1]
GOLD = ROOT / "datasets" / "synthetic" / "extraction_ground_truth_v0.2.jsonl"
SOURCE = ROOT / "datasets" / "synthetic" / "kenyan_legal_documents_v0.2.jsonl"


def test_v02_ground_truth_covers_exactly_the_ten_v02_documents():
    gold = load_extraction_jsonl(str(GOLD))
    source_ids = {
        json.loads(line)["document_id"]
        for line in SOURCE.read_text(encoding="utf-8").splitlines()
    }
    assert len(gold) == 10
    assert {record["document_id"] for record in gold} == source_ids


def test_field_metrics_count_wrong_field_as_false_positive_and_false_negative():
    result = extraction_field_metrics({"case_reference": ["CASE-1"]}, {"person": ["CASE-1"]})
    assert result["micro"]["true_positive"] == 0
    assert result["micro"]["false_positive"] == 1
    assert result["micro"]["false_negative"] == 1
    assert result["micro"]["f1"] == 0


def test_field_metrics_normalise_case_and_whitespace():
    result = extraction_field_metrics({"case_reference": [" CASE-SYN-1 "]},
                                      {"case_reference": ["case-syn-1"]})
    assert result["micro"]["f1"] == 1


def test_missing_document_predictions_count_as_false_negatives():
    gold = [{"document_id": "DOC-1", "fields": {"case_reference": ["CASE-1"]}}]
    result = evaluate_extraction_records(gold, [])
    assert result["document_count"] == 1
    assert result["micro"]["false_negative"] == 1
    assert result["micro"]["recall"] == 0


def test_prediction_only_document_counts_as_false_positive():
    predicted = [{"document_id": "DOC-X", "fields": {"case_reference": ["CASE-X"]}}]
    result = evaluate_extraction_records([], predicted)
    assert result["micro"]["false_positive"] == 1
    assert result["micro"]["precision"] == 0


def test_duplicate_document_ids_are_rejected(tmp_path):
    path = tmp_path / "duplicate.jsonl"
    row = json.dumps({"document_id": "DOC-1", "fields": {"case_reference": ["CASE-1"]}})
    path.write_text(row + "\n" + row + "\n", encoding="utf-8")
    with pytest.raises(ValueError, match="Duplicate"):
        load_extraction_jsonl(str(path))


def test_string_instead_of_array_is_rejected():
    with pytest.raises(TypeError, match="not a string"):
        extraction_field_metrics({"case_reference": "CASE-1"}, {})
