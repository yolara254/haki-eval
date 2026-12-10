import json
from pathlib import Path


def test_v02_ground_truth_records_follow_schema_shape():
    root = Path(__file__).parents[1]
    schema = json.loads(
        (root / "datasets" / "schema" / "extraction-ground-truth.schema.json").read_text(
            encoding="utf-8"
        )
    )
    path = root / "datasets" / "synthetic" / "extraction_ground_truth_v0.2.jsonl"
    records = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    assert schema["required"] == ["document_id", "fields"]
    assert len(records) == 10
    for record in records:
        assert set(record) == {"document_id", "fields"}
        assert isinstance(record["document_id"], str) and record["document_id"]
        assert isinstance(record["fields"], dict)
        assert all(
            isinstance(values, list) and all(isinstance(value, str) and value for value in values)
            for values in record["fields"].values()
        )
