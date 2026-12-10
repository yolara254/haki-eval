# HAKI-EVAL

An open-source research toolkit for evaluating privacy, accuracy and reliability in AI-assisted legal-document workflows. The toolkit includes OCR and identifier-detection metrics, exact-string privacy regression checks, and synthetic Kenyan legal-document fixtures.

## Status and scope

HAKI-EVAL is an independent research prototype. It is not connected to the HAKI production platform and must not be used to process live client files. The included corpus has 20 v0.1 and 10 v0.2 explicitly fictional text examples across five document categories. It is a software test fixture, not a validated or representative benchmark.

## Included metrics and tools

- OCR: word error rate (WER) and character error rate (CER), using edit distance.
- Identifier detection: precision, recall and F1 over document-level identifier sets.
- Pseudonymisation: replacement coverage over supplied expected identifiers.
- Exact-string leakage: detection of supplied sensitive strings in candidate text.
- Benchmark utilities: JSONL loading, synthetic-record validation, document-type coverage and deterministic document-level split assignment.
- Structured extraction: exact field/value micro and macro F1, per-field metrics, and per-document reports. See [structured extraction evaluation](docs/structured-extraction-evaluation.md).

Exact-string checks cannot detect aliases, variants, inferred identities or unknown identifiers. Structured extraction scores are exact annotation matches, not semantic or legal assessments.

## Quick start

Requires Python 3.10 or later.

    python -m pip install -e ".[dev]"
    pytest
    haki-eval demo

Load and validate the starter dataset:

    from haki_eval import load_jsonl, split_by_document
    records = load_jsonl("datasets/synthetic/kenyan_legal_documents.jsonl")
    assignments = split_by_document(records, seed="study-v1")

Record the seed and publish per-document-type split counts. The splitter is deterministic but not stratified.

## Structured extraction evaluation

The v0.2 field-level ground truth is at [extraction_ground_truth_v0.2.jsonl](datasets/synthetic/extraction_ground_truth_v0.2.jsonl), with its [JSON Schema](datasets/schema/extraction-ground-truth.schema.json). Evaluate a prediction JSONL file with:

    python scripts/evaluate_extractions.py --gold datasets/synthetic/extraction_ground_truth_v0.2.jsonl --predictions path/to/predictions.jsonl

The evaluator reports micro precision/recall/F1, macro F1, per-field metrics and per-document results. It does not call a model; supply predictions from a separately documented system or experiment.

## Dataset

See [the dataset card](docs/dataset-card.md) and the [v0.2 dataset card](docs/dataset-card-v0.2.md). The v0.2 extension adds ten longer, structured fictional records with chronology, corrections, superseded entries, uncertainty and multi-section layouts. It is an author-prepared synthetic research fixture and has not been independently reviewed or legally validated. External practitioner review is not a release prerequisite; optional future-review guidance is available in the [v0.2 review protocol](docs/practitioner-review-v0.2.md). The v0.2 corpus is at [kenyan_legal_documents_v0.2.jsonl](datasets/synthetic/kenyan_legal_documents_v0.2.jsonl). See also the [record schema](datasets/schema/benchmark-record.schema.json), [annotation guidelines](docs/annotation-guidelines.md), [scanned-document OCR protocol](docs/scanned-document-protocol.md), and [optional external legal-practitioner review guidance](docs/independent-review-protocol.md). The OCR ground-truth schema is provided at [ocr-ground-truth.schema.json](datasets/schema/ocr-ground-truth.schema.json). Five synthetic SVG page masters and a ground-truth manifest are included. The CI workflow rasterises them into controlled PNG variants, runs Tesseract, and uploads raw OCR outputs plus WER/CER measurements as a short-lived workflow artifact. These are synthetic pipeline smoke tests, not validated OCR performance results. All sample names and identifiers are symbolic placeholders; there are no client records, real identity numbers, addresses or production data.

## Data handling

Use synthetic or explicitly authorised, appropriately minimised data only. Never commit client records, personal data, identity mappings, credentials, production configuration or confidential case documents. See SECURITY.md and docs/threat-model.md.

## Research discipline

For every reported result, record dataset version, sample selection, language/script, OCR engine and version, preprocessing, annotation protocol, exclusions and software version. Publish raw counts alongside rates. Do not present proposed targets as achieved results.

## Limitations and roadmap

The starter set is small and templated and cannot support accuracy, privacy, fairness or generalisation claims. It contains English examples only, controlled synthetic SVG OCR page fixtures, no Kiswahili samples, no independent adjudication and no validated legal annotations. The v0.2 structured extraction labels are author-prepared exact-string fixtures and do not validate legal meaning or semantic correctness. No benchmark performance results are claimed.

## Licence

Apache License 2.0. See LICENSE.
