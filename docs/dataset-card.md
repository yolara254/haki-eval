# Dataset card: initial synthetic Kenyan legal-document set

## Identity

- Dataset ID: `haki-eval-kenyan-legal-synthetic-v0.1`
- Status: initial synthetic fixture set; not a validated benchmark.
- Format: JSON Lines, one document record per line.
- Language: English (`en`) only in this initial version.
- Document count: 20 (four examples in each of five document categories).

## Intended use

Exercise schema validation, document-level splitting, OCR metric plumbing and identifier-annotation evaluation during toolkit development. The examples are fictional templates and are not legal advice, legal forms for filing, or representative of the full range of Kenyan court documents.

## Composition

Categories: bail application, charge sheet, witness statement, court order and hearing notice. All names, case references, dates, locations, contact references and events are symbolic placeholders (for example `PERSON-A`, `CASE-SYN-001`, `PHONE-SYN-001`). They are not actual personal data or real case identifiers.

## Annotation

Annotations identify exact placeholder strings in the text. Labels are coarse categories for pipeline tests, not a complete Kenyan personal-data taxonomy. No span offsets, legal fact extraction labels, OCR ground truth images or legal correctness labels are supplied in this version. A separate OCR ground-truth schema and scanned-document protocol are provided as preparation for a future image corpus; they do not mean that such images or transcripts are currently present.

## Splits

Use `split_by_document` with a recorded seed. Assignment is deterministic and exclusive at document level, but the initial splitter is not stratified. With twenty documents, a split may still omit a category from dev or test; report per-category counts and do not infer generalisation from this set.

## Limitations

This set is too small and too templated to support claims about OCR accuracy, identifier recall, privacy protection, model quality, fairness or real-world legal-document performance. It includes five clean synthetic SVG page masters and a CI-generated OCR smoke-test pipeline with five controlled raster variants per master. These are not real-world scans. No Kiswahili or other language examples are included. The examples should be expanded, independently reviewed and versioned before formal evaluation. A practitioner-review protocol and blank worksheet are included, but no independent review has yet been completed.

## Data governance

No client records, court-file extracts, real names, identity numbers, addresses or production data were used. Keep future additions synthetic unless a separately approved governance process authorises otherwise. Public dataset contributions must include provenance and a synthetic-data declaration.

## Licence

The repository's Apache-2.0 licence applies to the code. Dataset reuse is also offered under Apache-2.0 in this initial release; confirm organisational ownership and licensing before public release.