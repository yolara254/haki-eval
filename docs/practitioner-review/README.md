# Independent Kenyan Legal-Practitioner Review Pack

## Purpose

This pack supports a small, structured human review of HAKI-EVAL's synthetic Kenyan legal-document benchmark. It assesses whether the benchmark and its evaluation outputs are useful, interpretable, and legally faithful enough to justify further research.

This is a research review of synthetic materials and evaluation methods. It is not a legal opinion, certification, production acceptance test, or evidence that HAKI is safe or effective in live cases.

## Current scope and limitations

The current benchmark contains 20 synthetic English-language records across five document categories and five synthetic page masters. The OCR runner rasterises controlled SVG page masters and evaluates generated image variants. These fixtures are useful for checking the evaluation pipeline, but they do not represent the full diversity of Kenyan court documents, handwriting, stamps, photocopies, mobile-phone photographs, languages, or real scanning conditions.

Reviewers must distinguish:
- whether a fixture is internally coherent;
- whether a metric is calculated and reported correctly;
- whether the evaluation protocol is legally and operationally meaningful; and
- whether any conclusion can reasonably be generalised.

Do not generalise benchmark results to all Kenyan legal documents or to HAKI production use.

## Reviewer qualifications and independence

Invite Kenyan advocates or other appropriately qualified legal practitioners with relevant experience in criminal procedure, court documentation, legal aid, or legal-document review. Record each reviewer's professional role and relevant experience at a level they consent to disclose.

Reviewers should:
- work independently before any group discussion;
- disclose any relationship with YOLARA, HAKI, or the HAKI-EVAL development team;
- identify any actual or perceived conflict of interest;
- review only the synthetic materials supplied for this exercise; and
- avoid entering client names, case numbers, court file numbers, personal data, or confidential information into the review pack.

A reviewer may decline any item outside their expertise. Record it as N/A and explain why.

## Materials and preparation

The coordinator should provide:
1. this protocol;
2. one synthetic sample from each of the five document categories: bail application, charge sheet, witness statement, court order, and hearing notice;
3. the corresponding ground-truth text and manifest for each selected sample;
4. the OCR output and associated metric record for the selected sample, where available;
5. the blank reviewer worksheet in reviewer-worksheet.md; and
6. the findings register template in findings-register.csv.

Use the same sample identifiers across the source, ground truth, OCR output, and worksheet. Record the benchmark commit, sample IDs, and review date. Preserve the original benchmark files; reviewers should record corrections in the worksheet rather than editing source fixtures.

## Review procedure

### Stage 1 — Independent review

For each selected sample:

1. Read the synthetic source document.
2. Read its ground-truth transcription.
3. Read the OCR output without first looking at aggregate scores.
4. Mark material transcription errors, omissions, insertions, and layout-related issues.
5. Compare extracted or summarised content, if supplied, against the source.
6. Review identifier detection and pseudonymisation results, where relevant.
7. Complete every applicable rubric item and record evidence by sample ID and location (page, paragraph, or text span).

### Stage 2 — Reconciliation

After independent worksheets are complete, the coordinator may convene a reconciliation session. Preserve each reviewer's original assessment. Record disagreements, the reason for the final adjudication, and the person responsible for adjudication. Do not silently overwrite a reviewer's score.

### Stage 3 — Findings and action

Classify each finding as:
- critical: could expose a person or materially distort a legally significant fact;
- major: could materially impair understanding, case handling, or a legal task;
- moderate: causes meaningful friction or a localised error with a plausible correction;
- minor: cosmetic or low-impact issue.

These labels are review triage categories, not a formal legal risk rating. Every critical or major finding should include a concrete example and a recommended mitigation or test.

## Rating scale

| Score | Meaning |
|---|---|
| 1 | Unacceptable: serious or repeated failure |
| 2 | Weak: material limitations; substantial correction needed |
| 3 | Mixed: usable only with careful human checking |
| 4 | Good: generally sound; limited corrections needed |
| 5 | Strong: consistently meets the stated criterion in the reviewed sample |
| N/A | Not applicable or not assessable; explain why |

Scores must be accompanied by brief evidence. Do not treat a high score on a small synthetic sample as proof of production readiness.

## Required reporting

The coordinator's report should include:
- reviewer roles and relevant experience, with consent;
- conflicts of interest and how they were handled;
- benchmark commit and exact sample IDs reviewed;
- number of completed worksheets and items marked N/A;
- findings by severity and rubric dimension;
- disagreements and adjudication decisions;
- limitations, including the synthetic and controlled nature of the materials;
- recommended changes to the benchmark, metrics, or workflow; and
- a clear statement of what the review does not establish.

Do not publish reviewer names, signatures, or contact details without explicit permission.

## Data handling

This exercise should use only the repository's synthetic benchmark materials. Do not upload real court documents, client records, identity documents, prison records, or other personal or confidential data to the repository or review workflow.

Store completed worksheets securely with access limited to the review coordinator and authorised reviewers. Agree a retention and deletion date before collecting completed worksheets. Remove personal contact details from any public report.

## Interpretation guardrails

The review can provide structured practitioner feedback on the selected synthetic fixtures and the evaluation method. It cannot, by itself, establish:
- accuracy on real-world Kenyan court documents;
- legal correctness across Kenyan law or court practice;
- absence of privacy leakage in every workflow;
- suitability for autonomous legal decisions;
- improved case outcomes or reduced advocate workload; or
- readiness for deployment in prisons or other custodial settings.

Any such claim requires separate evidence and an appropriately designed evaluation.

## Suggested next iteration

After this first review, prioritise:
1. expanding document diversity with additional synthetic formats and realistic image degradations;
2. adjudicating a larger sample with multiple reviewers;
3. testing identifier detection against an explicit, reviewed identifier taxonomy;
4. adding task-specific evaluation for extraction and summarisation; and
5. only later, considering a separately governed study using appropriately authorised and protected real-world material.
