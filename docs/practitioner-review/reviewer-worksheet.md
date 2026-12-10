# Practitioner Review Worksheet

Complete one worksheet per reviewer. Use only the synthetic benchmark materials supplied for this exercise. Do not enter real client, court, prison, or personal information.

## Review metadata

- Reviewer code:
- Professional role / relevant experience:
- Conflict of interest (or none declared):
- Review date:
- HAKI-EVAL commit:
- Sample IDs reviewed:
- Document categories reviewed:
- Materials received (source / ground truth / OCR output / metric record / other):

## Sample-level assessment

Complete this section for each sample. Duplicate it as needed.

### Sample

- Sample ID:
- Document category:
- Source file:
- Ground-truth file:
- OCR output file:
- Image variant (if applicable):

### A. Document and transcription fidelity

| Criterion | Score (1–5 or N/A) | Evidence / example |
|---|---:|---|
| The document structure is understandable. | | |
| Material names, dates, amounts, places, and references are preserved. | | |
| Legally significant wording is transcribed faithfully. | | |
| Omissions, insertions, and substitutions are identifiable. | | |
| OCR output is sufficiently readable for the stated evaluation task. | | |

Record material transcription differences. Quote only short spans from the synthetic sample and identify the page or location.

| Location | Ground truth | OCR output | Error type | Potential significance |
|---|---|---|---|---|
| | | | omission / insertion / substitution / layout / other | |

### B. Extraction or summarisation (if supplied)

| Criterion | Score (1–5 or N/A) | Evidence / example |
|---|---:|---|
| Extracted facts are supported by the source. | | |
| Dates, names, amounts, and procedural details are not changed. | | |
| Important qualifications and uncertainty are retained. | | |
| No material fact is invented. | | |
| The output distinguishes source content from inference. | | |

List any unsupported, omitted, or distorted statement:

- Output statement:
- Source evidence:
- Why it matters:
- Suggested correction or safeguard:

### C. Identifier detection and pseudonymisation (if supplied)

| Criterion | Score (1–5 or N/A) | Evidence / example |
|---|---:|---|
| Direct identifiers present in the sample are recognised. | | |
| Contextual or indirect identifiers are considered where relevant. | | |
| Replacements are consistent within the sample. | | |
| The transformed text remains intelligible for the stated task. | | |
| The output does not expose an identifier that should have been replaced. | | |

For every missed or incorrectly transformed identifier, record the exact synthetic sample location and identifier category. Do not infer that a system has no privacy leakage from a small sample.

### D. Metric and protocol interpretation

| Criterion | Score (1–5 or N/A) | Evidence / example |
|---|---:|---|
| The metric is clearly defined. | | |
| The metric appears appropriate for the stated task. | | |
| The result can be traced to the sample and output. | | |
| The limitations are explained clearly. | | |
| The protocol avoids claims beyond the evidence. | | |

Comments on WER/CER, identifier precision/recall/F1, exact-string coverage, or leakage checks:

- Metric / output:
- What it tells us:
- What it does not tell us:
- Suggested improvement:

## Findings

| Finding ID | Severity (critical / major / moderate / minor) | Dimension | Evidence and sample location | Recommended action |
|---|---|---|---|---|
| | | | | |

## Overall assessment

- Overall assessment of the reviewed materials (1–5 or N/A):
- Most important strength:
- Most important limitation:
- Highest-priority change:
- Additional tests needed:
- Items outside my expertise / not assessed:
- Any concern that should prevent the result being described publicly:

## Reviewer declaration

I confirm that this worksheet reflects my assessment of the synthetic materials identified above. I have disclosed any relevant conflict of interest and have not intentionally included real client or confidential information.

- Reviewer code:
- Date:
