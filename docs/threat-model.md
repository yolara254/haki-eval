# Threat model and data boundary

## Assets

Client identity/contact details; legal documents and narratives; identity-to-pseudonym mappings; credentials; case assignments and privileged notes; annotations and derived outputs.

## Trust boundaries

HAKI production systems, local evaluation environments, third-party model/OCR services, public source control and researcher workstations are distinct trust zones. This public repository must contain no production secrets or client data.

## Principal risks

- Accidental publication of personal or confidential information.
- Re-identification through rare facts or combinations of attributes after direct identifiers are removed.
- Incomplete identifier detection or pseudonymisation.
- Provider retention or secondary use outside approved terms.
- Prompt injection embedded in uploaded documents.
- Over-reliance on generated summaries or extracted facts.
- Misleading results from data leakage, weak annotations or unreported exclusions.

## Minimum research controls

Use synthetic data; keep authorised data in approved access-controlled environments; separate identity mappings from transformed text; restrict and log access; define retention/deletion before processing; review provider terms and data location; validate inputs and outputs; require advocate review before legal use; document incidents and limitations.

## Limits

Exact-string checks cannot detect aliases, misspellings, transliterations, indirect identifiers, inferred identities or unknown sensitive data. Passing these tests is not a security certification, compliance assessment or guarantee of anonymisation.