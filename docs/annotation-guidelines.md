# Annotation guidelines for the synthetic starter set

1. Treat every record as fictional and retain its `synthetic: true` marker.
2. Annotate only exact symbolic placeholders present in the document text.
3. Use the established coarse labels: `PERSON_TOKEN`, `PHONE_TOKEN`, `ADDRESS_TOKEN`, `LOCATION_TOKEN`, `DATE_TOKEN`, `CASE_REFERENCE`, `STATEMENT_REFERENCE`, `REGISTRY_REFERENCE`, `SURETY_TOKEN`, and `OBJECT_TOKEN`.
4. Do not convert placeholders into plausible real names, identity numbers, phone numbers or addresses.
5. If a placeholder is ambiguous, record the ambiguity in a separate annotation note rather than guessing its meaning.
6. Review each annotation against the text; the validator checks exact substring presence but cannot determine whether the label is semantically correct.
7. Any future human-annotated benchmark should use two independent annotators on a documented subset, adjudicate disagreements and publish the annotation guide/version.

This starter set is for software plumbing and schema tests, not a gold-standard legal corpus.