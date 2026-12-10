# Annotation guidelines for the synthetic starter set

1. Treat every record as fictional and retain its `synthetic: true` marker.
2. Annotate only exact symbolic placeholders present in the document text.
3. For the v0.1 starter set, use the established coarse labels: `PERSON_TOKEN`, `PHONE_TOKEN`, `ADDRESS_TOKEN`, `LOCATION_TOKEN`, `DATE_TOKEN`, `CASE_REFERENCE`, `STATEMENT_REFERENCE`, `REGISTRY_REFERENCE`, `SURETY_TOKEN`, and `OBJECT_TOKEN`. The v0.2 extension uses a broader set of reference/token labels (including advocate, annexure, application, channel, contact-route, copy, document, exhibit, hearing, notice, recipient, review, status, time, version and dispatch labels). Treat the labels present in each record as the current fixture vocabulary; do not assume the v0.1 list is exhaustive for v0.2.
4. Do not convert placeholders into plausible real names, identity numbers, phone numbers or addresses.
5. If a placeholder is ambiguous, record the ambiguity in a separate annotation note rather than guessing its meaning.
6. Review each annotation against the text; the validator checks exact substring presence but cannot determine whether the label is semantically correct.
7. For this author-prepared corpus, use the documented internal QA checklist and record any corrections. Independent annotators and adjudication are not part of the current workflow.

This starter set is for software plumbing and schema tests, not a gold-standard legal corpus. Any future dataset with newly commissioned human annotations should define its own annotation QA method and limitations before results are reported.
