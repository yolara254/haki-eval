# Evaluation protocol (initial draft)

## Purpose

This protocol defines a repeatable method for selected failure modes in AI-assisted legal-document workflows. It is not evidence that HAKI or any model has passed evaluation.

## Data boundary

Use synthetic Kenyan legal-document examples by default. Real or derived data requires documented authority, purpose limitation, minimisation, access controls, retention rules and approval before collection or processing. Never place personal or confidential case data in this public repository. The starter dataset is described in [the dataset card](dataset-card.md).

## Minimum run record

Record protocol version/date; dataset identifier and version; document count/types; synthetic or authorised status; annotation method; language/script and scan quality; OCR engine/model and version; preprocessing; identifier taxonomy and adjudication; pseudonymisation rules; software commit and Python version; exclusions and limitations; and split seed plus per-type split counts.

## Metrics

- OCR: WER and CER per document and aggregated, with reference word/character counts and stated tokenisation/normalisation.
- Identifier detection: TP, FP, FN, precision, recall and F1 by identifier class and overall.
- Pseudonymisation: supplied expected identifiers absent after transformation divided by the number supplied. Exact-string coverage only.
- Leakage regression: checked string count, exact matches and leakage rate. Zero matches does not prove absence of privacy leakage.

## Sampling and annotation

Define the target population before sampling. Keep document-level splits when tuning; avoid near-duplicates across tuning and test sets. Independently annotate a subset, adjudicate disagreements under written rules and report sample size, exclusions and limitations. Do not count pages from one file as independent cases. The current ten-record starter set is not large enough for inferential claims and its deterministic split utility is not stratified.

## Reporting

Publish denominators and raw counts with percentages. Separate measured results from hypotheses and targets. Include failures and subgroup differences. Do not collapse privacy, accuracy and safety into one score.

## Human review study (future work)

A future advocate time study should use synthetic or approved case packages, pre-register tasks, counterbalance task order, include correction time and obtain participant consent. Time saved alone does not establish legal quality or client outcomes.