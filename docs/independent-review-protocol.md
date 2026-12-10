# Independent legal-practitioner review protocol

## Purpose and boundary

This protocol describes a future review process for synthetic benchmark records and annotations. It is not evidence that independent legal review has taken place. Reviewers assess the clarity and internal consistency of fictional examples, not the merits of real cases or the correctness of legal advice.

## Reviewer selection

- Recruit at least two independent Kenyan legal practitioners for a pilot review.
- Disclose any authorship, employment, funding or other conflict of interest.
- Record professional role and relevant practice area only at a level the reviewer has consented to disclose.
- Do not publish reviewer names or contact details without explicit permission.

## Review procedure

1. Freeze and identify the dataset version and commit.
2. Provide reviewers the dataset card, annotation guidelines and a fixed review worksheet.
3. Ask each reviewer to independently assess document-type fit, internal coherence, ambiguity, placeholder safety, annotation-label fit and missing/incorrect annotations.
4. Reviewers must not see each other's ratings before submission.
5. Record each proposed change with document ID, annotation or text location, issue category, rationale and suggested correction.
6. A designated adjudicator resolves disagreements and records the decision and rationale.
7. Version the resulting dataset and retain the pre-adjudication version for auditability.

## Suggested rating scale

Use a four-point ordinal scale: 1 = unacceptable for the stated software-test purpose; 2 = substantial revision required; 3 = acceptable with minor revisions; 4 = acceptable as written. Include "not applicable" and a free-text rationale. Do not average ratings into a claim of legal validity.

## Reporting

Report number of reviewers invited and participating, practice-area coverage where consented, records reviewed, agreement method, disagreements, adjudication outcomes, changes made and unresolved limitations. Do not describe the dataset as practitioner-validated unless the review was actually completed and documented.

## Reviewer worksheet fields

- Dataset version / commit
- Reviewer code (pseudonymous)
- Document ID
- Document-type fit (1-4 / not applicable)
- Internal coherence (1-4 / not applicable)
- Annotation-label fit (1-4 / not applicable)
- Missing or incorrect annotations
- Ambiguity / issue category
- Placeholder safety concern
- Rationale and proposed correction
- Conflict-of-interest declaration
- Consent for any attributed quotation (optional)

## Data handling

Use synthetic records only. Store reviewer contact details separately from review responses, restrict access, set a retention period before recruitment and obtain informed consent for participation and publication of results.
