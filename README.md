# HAKI-EVAL

An open-source research toolkit for evaluating privacy, accuracy and reliability in AI-assisted legal-document workflows. The toolkit includes OCR and identifier-detection metrics, exact-string privacy regression checks, and a synthetic Kenyan legal-document benchmark.

## Status and scope

HAKI-EVAL is an independent research prototype. It is not connected to the HAKI production platform and must not be used to process live client files. The synthetic corpus contains 30 fictional text records across five document categories, plus controlled synthetic page fixtures for OCR pipeline testing. It is a software and research test fixture, not a validated, representative or gold-standard legal benchmark.

The corpus is author-prepared and has **not been independently reviewed or legally validated**. Independent practitioner review is not part of the current development or release workflow. Quality assurance for this project uses documented internal checks and automated tests; those checks do not establish legal correctness or substitute for independent validation.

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



Validate all synthetic datasets, JSON Schemas, OCR manifest references and SVG transcripts:

    haki-eval validate-datasets

This command uses Draft 2020-12 JSON Schema validation, checks duplicate document IDs, verifies OCR source-record references, prevents asset paths escaping the repository, and checks SVG visible text against the manifest transcript. It is a structural fixture check, not semantic/legal validation or evidence of OCR performance.

Load and validate the starter dataset:

    from haki_eval import load_jsonl, split_by_document
    records = load_jsonl("datasets/synthetic/kenyan_legal_documents.jsonl")
    assignments = split_by_document(records, seed="study-v1")

Record the seed and publish per-document-type split counts. The splitter is deterministic but not stratified.

## Dataset

See [the dataset card](docs/dataset-card.md) and [the v0.2 dataset card](docs/dataset-card-v0.2.md). The v0.2 extension adds ten longer, structured fictional records with chronology, corrections, superseded entries, uncertainty and multi-section layouts. The v0.1 and v0.2 text corpora together contain 30 synthetic records across five categories.

The v0.2 corpus is at [kenyan_legal_documents_v0.2.jsonl](datasets/synthetic/kenyan_legal_documents_v0.2.jsonl). See the [record schema](datasets/schema/benchmark-record.schema.json), [annotation guidelines](docs/annotation-guidelines.md), [scanned-document OCR protocol](docs/scanned-document-protocol.md), and [OCR ground-truth schema](datasets/schema/ocr-ground-truth.schema.json). Five synthetic SVG page masters and a ground-truth manifest are included. CI rasterises them into controlled PNG variants, runs Tesseract, and uploads raw OCR outputs plus WER/CER measurements as a short-lived workflow artifact. These are synthetic pipeline smoke tests, not validated OCR performance results.

The project uses an [internal QA checklist](docs/internal-qa-checklist.md) to record dataset integrity checks, annotation checks, regression tests, reproducibility and release limitations. External practitioner review is not required by the current workflow. The older [independent review protocol](docs/independent-review-protocol.md) is retained for reference only and is not an active project task.

All sample names and identifiers are symbolic placeholders; there are no client records, real identity numbers, addresses or production data.

## Data handling

Use synthetic or explicitly authorised, appropriately minimised data only. Never commit client records, personal data, identity mappings, credentials, production configuration or confidential case documents. See SECURITY.md and docs/threat-model.md.

## Research discipline

For every reported result, record dataset version, sample selection, language/script, OCR engine and version, preprocessing, annotation protocol, exclusions and software version. Publish raw counts alongside rates. Do not present proposed targets as achieved results. Distinguish automated software checks from legal, semantic or privacy validation.

## Limitations and roadmap

The benchmark is small, English-only, manually authored and deliberately simplified. It does not cover Kiswahili, handwriting, authentic court typography, real-world scan artefacts, all Kenyan document types or the diversity of actual criminal proceedings. The symbolic tokens make direct identifier annotation easy and do not model realistic privacy risks. The scenarios are research fixtures, not legal templates or authoritative statements of Kenyan law.

Automated CI and internal QA can catch implementation, schema, consistency and regression errors. They cannot establish legal accuracy, procedural plausibility, representativeness, privacy safety in real workflows or model reliability. No benchmark performance results or independent validation claims are made.

## Licence

Apache License 2.0. See LICENSE.
