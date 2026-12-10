# Evaluation protocol (initial)

This initial release contains baseline metric functions only. It does not yet include OCR engines, identifier detectors, pseudonymisation engines, legal extraction models or summarisation models.

## Baseline metrics

- OCR: word error rate (WER) and character error rate (CER).
- Identifier detection: precision, recall and F1 from adjudicated true-positive, false-positive and false-negative counts.

## Dataset rules

Use synthetic Kenyan legal-document examples for public benchmarks. Keep any real case material outside this repository and out of public issue trackers. Record dataset version, annotation protocol, evaluator version and known limitations with each experiment.

## Proposed future evaluation areas

1. OCR quality by document type and scan quality.
2. Identifier detection recall and precision, including missed direct identifiers.
3. Pseudonym replacement correctness and re-identification leakage tests.
4. Extraction accuracy for dates, charges, parties, statutes and procedural events.
5. Summary factuality, omission rate and unsupported-claim rate.
6. Advocate review time, correction burden and usefulness.

Targets discussed in project planning are proposed thresholds, not achieved results. No performance claims should be made until a reproducible benchmark has been run and independently reviewed.
