from pathlib import Path

from haki_eval.benchmark import document_type_coverage, load_jsonl, validate_records

DATASET = (
    Path(__file__).parents[1]
    / "datasets"
    / "synthetic"
    / "kenyan_legal_documents_v0.2.jsonl"
)


def test_v02_corpus_has_two_documents_per_category_and_valid_annotations():
    records = load_jsonl(DATASET)
    coverage = document_type_coverage(records)
    assert len(records) == 10
    assert set(coverage.values()) == {2}
    assert all(record["synthetic"] is True for record in records)
    validate_records(records)
    assert len({record["document_id"] for record in records}) == len(records)


def test_v02_records_have_prominent_fictional_notice_and_nontrivial_content():
    records = load_jsonl(DATASET)
    for record in records:
        assert record["text"].startswith("FICTIONAL TRAINING DOCUMENT — NO LEGAL EFFECT")
        assert len(record["text"].split()) >= 70
        assert record["annotations"]
        for annotation in record["annotations"]:
            assert annotation["text"] in record["text"]


def test_v02_corpus_contains_preserved_uncertainty_and_version_history():
    records = load_jsonl(DATASET)
    combined = "\\n".join(record["text"] for record in records)
    assert "TIME-UNKNOWN-SYN-026" in combined
    assert "STATUS-UNKNOWN-SYN-028" in combined
    assert "SUPERSEDED" in combined
