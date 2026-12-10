# Scanned-document OCR benchmark protocol

## Status

This document specifies the next dataset stage. It does not claim that scanned images, OCR ground truth or OCR benchmark results are already present. The current ten-record JSONL corpus remains text-only.

## Dataset construction

1. Start only from a record explicitly marked `synthetic: true`; do not scan, photograph, trace or adapt an actual court document or client file.
2. Create a fictional page layout from the synthetic source text. Use conspicuous fictional-court labels and symbolic tokens. Do not add realistic identity numbers, real addresses, signatures, seals, stamps or actual court branding.
3. Render the page to a lossless image (PNG preferred) at a recorded resolution. Keep a clean master image and derive controlled variants from that master.
4. Store each image under `datasets/scanned_synthetic/` and add one JSONL ground-truth record conforming to `datasets/schema/ocr-ground-truth.schema.json`.
5. Preserve the exact visible text, reading order, punctuation and line content in `reference_text`. Record page number and source record ID.
6. Keep all variants of one source document in the same evaluation split. Never split pages or degraded variants from one source across train, development and test.

## Controlled image variants

For each clean master, create separately identified variants for one controlled factor at a time, such as mild blur, skew, reduced resolution, grayscale conversion or compression. Record the transformation and parameters. Do not combine several degradations unless the combined condition is explicitly named and reported.

## OCR evaluation

- Run each OCR engine on the same image bytes and report engine/model version, configuration and preprocessing.
- Preserve raw OCR output before normalisation.
- Calculate WER and CER against the approved reference transcript.
- Report per-image and aggregate scores, sample counts, reference word/character denominators and failures.
- Publish results by document category and degradation profile where sample sizes permit.
- Do not treat a high OCR score as proof of legal meaning preservation or safe downstream extraction.

## Ground-truth review

Two reviewers should independently compare the transcript with the rendered image. A third reviewer or designated adjudicator resolves disagreements. Preserve both initial transcriptions, the adjudicated transcript, a reason code for each material correction and the version of this protocol. Reviewers must not see OCR output before completing their independent transcription.

## Release gate

Do not label a corpus gold-standard until image-to-text ground truth has been independently reviewed and adjudicated, the image and transcript have been checked for accidental real-world identifiers, licensing/ownership has been confirmed, and the dataset card records provenance, rendering settings, exclusions and known limitations.

## Privacy and safety

This public benchmark must remain fully synthetic. Never add real client records, court-file scans, screenshots of production systems, identity mappings, personal contact details or confidential legal material. If synthetic provenance cannot be established, exclude the item.
