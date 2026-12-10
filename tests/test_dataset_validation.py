import json
from pathlib import Path

from haki_eval.dataset_validation import validate_datasets


ROOT = Path(__file__).parents[1]


def test_repository_datasets_pass_json_schema_and_asset_validation():
    report = validate_datasets(ROOT)
    assert report["status"] == "passed", report["errors"]
    assert report["benchmark_record_count"] == 30
    assert report["ocr_manifest_record_count"] == 5
    assert report["errors"] == []


def test_validator_reports_invalid_record_and_missing_asset(tmp_path):
    import shutil

    shutil.copytree(ROOT / "datasets", tmp_path / "datasets")
    benchmark_path = tmp_path / "datasets/synthetic/kenyan_legal_documents.jsonl"
    rows = benchmark_path.read_text(encoding="utf-8").splitlines()
    record = json.loads(rows[0])
    record["synthetic"] = False
    rows[0] = json.dumps(record)
    benchmark_path.write_text("\n".join(rows) + "\n", encoding="utf-8")

    manifest_path = tmp_path / "datasets/scanned_synthetic/ground_truth.jsonl"
    manifest = [json.loads(line) for line in manifest_path.read_text(encoding="utf-8").splitlines()]
    manifest[0]["image_path"] = "datasets/scanned_synthetic/missing.svg"
    manifest_path.write_text(
        "\n".join(json.dumps(row) for row in manifest) + "\n",
        encoding="utf-8",
    )

    report = validate_datasets(tmp_path)
    assert report["status"] == "failed"
    assert any("synthetic" in error for error in report["errors"])
    assert any("does not exist" in error for error in report["errors"])


def test_validator_rejects_asset_path_traversal(tmp_path):
    import shutil

    shutil.copytree(ROOT / "datasets", tmp_path / "datasets")
    manifest_path = tmp_path / "datasets/scanned_synthetic/ground_truth.jsonl"
    manifest = [json.loads(line) for line in manifest_path.read_text(encoding="utf-8").splitlines()]
    manifest[0]["image_path"] = "../../outside.svg"
    manifest_path.write_text(
        "\n".join(json.dumps(row) for row in manifest) + "\n",
        encoding="utf-8",
    )

    report = validate_datasets(tmp_path)
    assert any("escapes repository root" in error for error in report["errors"])
