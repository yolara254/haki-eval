# Internal QA checklist

## Purpose and limits

This checklist is the active quality-assurance route for HAKI-EVAL's author-prepared synthetic corpus. It replaces external practitioner review as a project workflow requirement.

The checks below are technical and editorial checks performed by the project team. They can detect broken fixtures, schema errors, annotation mismatches and software regressions. They **cannot** establish legal accuracy, procedural validity, semantic correctness, representativeness, privacy safety in real workflows or model reliability.

The corpus must remain described as **synthetic, author-prepared, and not independently reviewed or legally validated**. Do not describe passing this checklist or CI as legal review, practitioner approval or independent validation.

## Before each dataset or code release

### A. Scope and synthetic-data integrity

- [ ] Confirm every benchmark record is explicitly marked synthetic.
- [ ] Confirm fictional/no-legal-effect notices remain present and visible.
- [ ] Confirm names, case references, dates, contact details and addresses are symbolic placeholders, not real personal data.
- [ ] Confirm no client records, court files, confidential material, production data, credentials, identity mappings or production configuration have entered the repository.
- [ ] Confirm document categories and record counts match the dataset card.
- [ ] Record any known simplifications, omissions or unresolved fixture concerns.

### B. File and schema integrity

- [ ] Parse every JSONL record successfully.
- [ ] Run `haki-eval validate-datasets` to validate both text corpora and the OCR manifest against the Draft 2020-12 JSON Schemas and verify referenced SVG assets/transcripts.
- [ ] Check record identifiers are unique.
- [ ] Check each record is assigned to the intended document category.
- [ ] Check referenced files and ground-truth assets exist.
- [ ] Check the dataset card accurately describes the corpus version, language, composition and intended use.

### C. Annotation and extraction consistency

- [ ] Confirm every annotated exact token occurs in the corresponding source document.
- [ ] Confirm annotations do not silently expand beyond the documented annotation scope.
- [ ] Check that deliberately ambiguous or missing information is not converted into a confident fact.
- [ ] Check chronology, attribution, corrections and superseded entries remain distinguishable.
- [ ] For structured extraction fixtures, test correct values, missing values, extra values, duplicate records and values assigned to the wrong field.
- [ ] Record known annotation limitations; substring/schema checks do not establish semantic correctness.

### D. Privacy regression checks

- [ ] Run the synthetic identifier-detection tests.
- [ ] Run exact-string leakage regression tests using the supplied synthetic strings.
- [ ] Include negative cases and expected false positives/false negatives where fixtures support them.
- [ ] Confirm test reports distinguish exact-string checks from broader privacy claims.
- [ ] Do not infer anonymity or privacy safety from zero exact-string matches.

### E. OCR and software regression checks

- [ ] Run the full Python test suite.
- [ ] Run the documented CLI/demo smoke test.
- [ ] Confirm CI runs on Python 3.10, 3.11 and 3.12.
- [ ] Confirm the synthetic OCR baseline completes and produces its expected artifacts.
- [ ] Confirm Ruff lint passes.
- [ ] Investigate and resolve failures before treating the change as validated.

### F. Reproducibility and reporting

- [ ] Record repository commit, dataset version, test command, Python version and relevant tool versions.
- [ ] Preserve raw counts alongside rates and metrics.
- [ ] Record exclusions, failed cases, limitations and any manual corrections.
- [ ] Separate measured results from proposed targets.
- [ ] Do not generalise synthetic fixture results to real Kenyan court documents or production HAKI workflows.
- [ ] Update documentation when scope, test coverage or known limitations change.

## QA record template

Copy this table into the release notes or a dated QA record for each release.

| Field | Record |
|---|---|
| Dataset version | |
| Repository commit | |
| QA date | |
| Person performing internal QA | |
| Python versions tested | |
| Test suite result | |
| Schema / JSONL checks | |
| Annotation consistency checks | |
| Privacy regression checks | |
| OCR baseline result | |
| Extraction checks (if included in that release) | |
| Ruff lint result | |
| Failures and corrections | |
| Known limitations / unresolved issues | |
| Release decision | |

## Stop conditions

Do not describe a release as having passed internal QA if any required check above has failed or has not been run. Record the gap and either fix it or explicitly defer the affected capability. A passing CI workflow does not automatically mean every manual checklist item was completed.

## Current project position

- The v0.1 and v0.2 benchmark records are synthetic and author-prepared.
- The benchmark has not been independently reviewed or legally validated.
- External practitioner review is not an active task or release prerequisite.
- Internal QA and automated CI are the current technical quality-control route.
- No claim is made that the benchmark represents real court records or validates HAKI's real-world legal or privacy performance.
