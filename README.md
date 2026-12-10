# HAKI-EVAL

An open-source research toolkit for evaluating privacy, accuracy and reliability in AI-assisted legal-document workflows. This initial implementation provides reproducible baseline metrics for OCR, identifier detection, pseudonymisation and exact-string leakage checks.

## Status and scope

HAKI-EVAL is an independent research prototype. It is not connected to the HAKI production platform and must not be used to process live client files. Included tests use synthetic examples only. Metrics are measurement aids, not proof that a system is safe or legally compliant.

## Included metrics

- OCR: word error rate (WER) and character error rate (CER), using edit distance.
- Identifier detection: precision, recall and F1 over document-level identifier sets.
- Pseudonymisation: replacement coverage over supplied expected identifiers.
- Exact-string leakage: detection of supplied sensitive strings in candidate text.

The functions document denominators and empty-input conventions. Exact-string checks cannot detect aliases, variants, inferred identities or unknown identifiers.

## Quick start

Requires Python 3.10 or later.

    python -m pip install -e ".[dev]"
    pytest
    haki-eval demo

The demo uses synthetic text and prints a JSON report.

## Data handling

Use synthetic or explicitly authorised, appropriately minimised data only. Never commit client records, personal data, identity mappings, credentials, production configuration or confidential case documents. See SECURITY.md and docs/threat-model.md.

## Research discipline

For every reported result, record dataset version, sample selection, language/script, OCR engine and version, preprocessing, annotation protocol, exclusions and software version. Publish raw counts alongside rates. Do not present proposed targets as achieved results.

## Roadmap

This release is a metrics foundation. Annotated benchmark sets, OCR adapters, structured extraction evaluation, human-review studies and independent validation remain future work. No benchmark results are claimed.

## Licence

Apache License 2.0. See LICENSE.