# HAKI-EVAL

Open-source research toolkit for evaluating privacy, accuracy and reliability in AI-assisted legal-document workflows using synthetic Kenyan legal documents. Initial metrics and evaluation components are under development.

## Project status

This repository is an early research prototype. It does not process live HAKI client files and is not connected to the HAKI production platform. Use synthetic or explicitly authorised data only.

## Initial scope

- Baseline OCR metrics: word error rate (WER) and character error rate (CER).
- Identifier-detection metrics: precision, recall and F1.
- Reproducible evaluation protocols and synthetic benchmark schemas (planned).

## Safety and data handling

Never commit client records, personal data, identity mappings, credentials, production configuration or confidential case documents. See `SECURITY.md` once added.

## Licence

Apache License 2.0. See `LICENSE`.
