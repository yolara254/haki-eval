# Dataset card: synthetic Kenyan legal-document benchmark v0.2

## Status

- Dataset ID: `haki-eval-kenyan-legal-synthetic-v0.2`
- Release status: draft research fixture; awaiting independent Kenyan legal-practitioner review and adjudication.
- Records: 10 new documents, two in each of five document categories.
- Language: English only.
- Source: authored fictional scenarios and symbolic tokens; no client records, court files, real names, real identifiers, actual addresses, court seals or signatures.

## What changed from v0.1

The v0.1 set contains 20 short, highly templated text examples. The v0.2 extension adds longer multi-section documents, numbered directions, tabular fields, two-count particulars, chronology, attribution, corrections, superseded versions, missing fields and explicit uncertainty. It is designed to expose errors that a simple substring fixture cannot reveal, including merging facts across counts, losing attribution, silently resolving conflicting dates and treating an unverified proposal as verified.

## Categories and composition

Two examples each: bail applications, charge sheets, witness statements, court orders and hearing notices. Each document begins with a prominent fictional/no-legal-effect notice. All names and references are symbolic tokens such as `PERSON-AJ`, `CASE-SYN-025` and `DATE-SYN-028B`.

## Annotation scope

The JSONL annotations mark selected exact token strings for document-level identifier and extraction pipeline tests. They are not exhaustive legal, semantic, fact, issue, outcome, offence or procedural annotations. The set does not establish the legal correctness of a document or any legal proposition. No claim of gold-standard status is made.

## Intended use

- Test document parsing and schema validation.
- Test whether systems preserve headings, sections, chronology, attribution, uncertainty and version distinctions.
- Pilot independent annotation and adjudication workflows.
- Extend OCR and extraction evaluation after separate page-layout assets and transcripts are independently checked.

Do not use this corpus to train or evaluate a model as though it were representative of Kenyan court records. Do not use it as a filing template, legal form, legal advice or evidence of legal correctness.

## Independent review gate

Two independent Kenyan legal practitioners should review each document without seeing model output. They should assess structural plausibility, internal consistency, terminology, whether fictional markers are sufficiently conspicuous, and whether the document creates misleading legal implications. Disagreements must be logged and adjudicated by a third reviewer or a designated independent adjudicator. Reviewer identity, qualifications, conflicts, date, protocol version and change log should be recorded in a controlled review register; do not publish personal contact details without consent.

Until that process is completed, the corpus remains **unreviewed draft synthetic material**. This repository change does not itself constitute independent legal review.

## Limitations

The ten examples are English-only, manually authored, short and deliberately simplified. They do not cover Kiswahili, handwriting, stamps, seals, authentic court typography, real-world scan artefacts, all Kenyan document types or the diversity of actual criminal proceedings. The symbolic tokens make direct identifier annotation easy and do not model realistic privacy risks. The corpus must not be described as representative, validated, gold-standard or practitioner-approved until the review gate is completed and evidence is recorded.

## Data governance and licence

No personal data or confidential legal material is included. Contributions must include a synthetic-data declaration and provenance note. The repository code is licensed under Apache-2.0; confirm organisational ownership and licensing for each dataset release before public distribution.
