# HAKI-EVAL

An open-source research toolkit for evaluating privacy, accuracy and reliability in AI-assisted legal-document workflows. The initial implementation provides OCR and identifier-detection metrics, exact-string privacy regression checks, and a small synthetic Kenyan legal-document starter set.

## Status and scope

HAKI-EVAL is an independent research prototype. It is not connected to the HAKI production platform and must not be used to process live client files. The included benchmark contains twenty explicitly fictional text examples across five document categories. It is a software test fixture, not a validated or representative benchmark.

## Included metrics and tools

- OCR: word error rate (WER) and character error rate (CER), using edit distance.
- Identifier detection: precision, recall and F1 over document-level identifier sets.
- Pseudonymisation: replacement coverage over supplied expected identifiers.
- Exact-string leakage: detection of supplied sensitive strings in candidate text.
- Benchmark utilities: JSONL loading, synthetic-record validation, document-type coverage and deterministic document-level split assignment.

Exact-string checks cannot detect aliases, variants, inferred identities or unknown identifiers. Benchmark validation checks structure and substring presence, not legal or semantic correctness.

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

## Dataset

See [the dataset card](docs/dataset-card.md) and the [v0.2 dataset card](docs/dataset-card-v0.2.md). The v0.2 extension adds ten longer, structured fictional records with chronology, corrections, superseded entries, uncertainty and multi-section layouts. It is an author-prepared synthetic research fixture and has not been independently reviewed or legally validated. External practitioner review is not a release prerequisite; optional future-review guidance is available in the [v0.2 review protocol](docs/practitioner-review-v0.2.md). The v0.2 corpus is at [kenyan_legal_documents_v0.2.jsonl](datasets/synthetic/kenyan_legal_documents_v0.2.jsonl). [record schema](datasets/schema/benchmark-record.schema.json), [annotation guidelines](docs/annotation-guidelines.md), [scanned-document OCR protocol](docs/scanned-document-protocol.md), and [optional external legal-practitioner review guidance](docs/independent-review-protocol.md). The OCR ground-truth schema is provided at [ocr-ground-truth.schema.json](datasets/schema/ocr-ground-truth.schema.json). Five synthetic SVG page masters and a ground-truth manifest are included. The CI workflow rasterises them into controlled PNG variants, runs Tesseract, and uploads raw OCR outputs plus WER/CER measurements as a short-lived workflow artifact. These are synthetic pipeline smoke tests, not validated OCR performance results. All sample names and identifiers are symbolic placeholders; there are no client records, real identity numbers, addresses or production data.

## Data handling

Use synthetic or explicitly authorised, appropriately minimised data only. Never commit client records, personal data, identity mappings, credentials, production configuration or confidential case documents. See SECURITY.md and docs/threat-model.md.

## Research discipline

For every reported result, record dataset version, sample selection, language/script, OCR engine and version, preprocessing, annotation protocol, exclusions and software version. Publish raw counts alongside rates. Do not present proposed targets as achieved results.

## Limitations and roadmap

The starter set has twenty text-only English examples and is too small and templated to support accuracy, privacy, fairness or generalisation claims. It contains only five clean SVG OCR page fixtures, no rasterised scan variants, Kiswahili samples, independent adjudication or validated legal annotations. Expansion, expert annotation, scanned-document ground truth, structured extraction evaluation and advocate time studies remain future work. This branch adds protocols and a schema for those next steps, but does not yet include scanned images, adjudicated transcripts or completed practitioner reviews. No benchmark performance results are claimed.

## Licence

Apache License 2.0. See LICENSE.