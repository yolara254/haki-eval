# Privacy regression checks

## Purpose

This module adds repeatable, synthetic-data-only checks for selected Kenyan
identifier patterns and exact-string leakage in text intended for an AI
processing boundary. It complements the existing identifier metrics and
exact-string leakage helpers; it does not test or certify HAKI production.

## Supported candidate patterns

- Kenyan national ID numbers: seven or eight digits, detected only when
  preceded by a nearby label such as `National ID`, `Identity Number` or
  `ID No`.
- Kenyan mobile numbers: common domestic `07...` / `01...` and international
  `+254...` / `254...` forms.
- KRA PIN-like strings: one letter, nine digits, one letter.
- Email addresses: conventional syntactic email pattern.

Matches are candidate detections, not verified identity data. Pattern coverage
is intentionally limited. The detector does not identify names, physical
addresses, dates of birth, aliases, indirect identifiers, contextual clues or
inferred identities. National-ID matching requires a label to reduce false
positives; this also means an unlabelled number can be missed.

## Pseudonymisation helper

`pseudonymise_detected_identifiers` replaces only the supported pattern
matches. A caller can reuse the returned mapping across documents so the same
category/value pair receives the same token. This is a test utility for
regression fixtures, not HAKI's production pseudonymisation engine. It does
not establish that a production mapping is access-controlled, reversible only
by authorised roles, stored safely, or deleted under an approved retention
policy.

## Regression approach

Tests assert that:
1. The supported synthetic patterns are detected.
2. Unlabelled numeric references are not automatically classified as national
   ID numbers.
3. Repeated identifiers receive a stable token within and across documents
   when a mapping is reused.
4. Known source identifiers do not remain in the transformed AI-bound text.
5. A deliberately retained identifier is reported as leakage.

All fixtures are fictional placeholders. Never add real client records,
identity documents, production identifiers, secrets or confidential case
material to this repository or CI logs.

## Interpretation and limitations

A zero exact-string leakage result means only that the supplied strings were
not found verbatim in the tested text. It does not prove that the text is
anonymous or safe to disclose. Variants, OCR errors, misspellings, aliases,
unrecognised formats, quasi-identifiers and combinations of details can still
identify a person. Human review and broader privacy testing remain necessary.

These tests evaluate the helper implementation in this repository. They do
not connect to HAKI, inspect production AI prompts, verify production RLS or
server-side controls, or demonstrate that HAKI's live processing pipeline
enforces pseudonymisation.
