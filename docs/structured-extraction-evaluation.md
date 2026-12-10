# Structured extraction evaluation

## Purpose

This module evaluates exact field/value extraction against the v0.2 synthetic document fixtures. It tests field assignment and selected distinctions in chronology, attribution, uncertainty, corrections, superseded values and service status.

## Ground truth

- Schema: `datasets/schema/extraction-ground-truth.schema.json`
- Ten-record annotation set: `datasets/synthetic/extraction_ground_truth_v0.2.jsonl`
- Source documents: `datasets/synthetic/kenyan_legal_documents_v0.2.jsonl`

Each line contains a `document_id` and a `fields` object. Each field maps to a list of expected strings. Where relationships matter, annotations use composite values to preserve links, such as count-specific particulars. These are author-prepared software annotations, not exhaustive semantic labels.

## Prediction format

Supply JSONL with the same shape:

```json
{"document_id":"SYN-CHARGE-005","fields":{"case_reference":["CASE-SYN-023"],"count_1_date":["DATE-SYN-023A"]}}
```

A missing prediction document counts as an empty extraction. A prediction-only document contributes false positives. Duplicate document IDs and malformed field maps are rejected.

## Metrics

- True positive: exact normalized value found under the correct field.
- False positive: predicted value absent from the corresponding gold field.
- False negative: expected value absent from the corresponding prediction field.
- Micro precision/recall/F1: pooled TP, FP and FN across fields and documents.
- Per-field precision/recall/F1: reported separately for each field.
- Macro F1: unweighted mean of per-field F1 scores.

Comparison is case-insensitive and collapses repeated whitespace. It is otherwise exact; no fuzzy or semantic matching is attempted. A correct token assigned to the wrong field is a false positive for the predicted field and a false negative for the expected field.

## Run

```bash
python scripts/evaluate_extractions.py \
  --gold datasets/synthetic/extraction_ground_truth_v0.2.jsonl \
  --predictions path/to/predictions.jsonl \
  --output extraction-report.json
```

The script prints a JSON report and optionally writes it to the requested path. It does not call an AI model or connect to HAKI.

## Interpretation and limitations

This is a deterministic evaluator for supplied annotations and predictions. Passing tests validates code behaviour and data structure only. The ten records are synthetic, English-only, author-prepared and not independently reviewed or legally validated. They are not representative of Kenyan court records and are not gold-standard legal annotations. The evaluator does not establish legal correctness, procedural validity, completeness, fairness, privacy safety or model reliability. Exact string matches cannot determine whether a summary preserves the meaning of a legal document.
