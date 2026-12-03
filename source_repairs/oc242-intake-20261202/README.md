# OC242 source intake record

This folder preserves the original PDF, raw OCR, corrected Markdown and review trail for UPI OC242, issued 11 November 2026. It was prepared on 2 December and activated in the isolated preview on 3 December 2026.

Official source: [NPCI PDF](https://www.npci.org.in/uploads/UPI_OC_242_UPI_Vyapaar_Saksham_Scheme_for_Promoting_UPI_Acceptance_among_Small_Merchants_1842428cd7.pdf), linked from the [UPI circulars page](https://www.npci.org.in/circulars/upi).

## Why OCR was needed

The original contains 22 scanned pages; normal PDF text extraction returned empty text on every page. Windows OCR supplied a draft. All 22 rendered pages were then visually compared by the AI assistant, with particular attention to amounts, eligibility, dates and table columns. **This is AI-assisted source review, not independent human approval.** The application's imported-text review status remains in place.

`original.pdf` is the downloaded source; `ocr.json` preserves the uncorrected OCR; `reviewed.md` contains the corrected, page-separated text. `review_transcription.py` reproduces the corrections from the saved OCR. `review-record.json` records original and page-level hashes. `intake.json` supplies metadata and the original-PDF attachment for versioned ingestion. Decorative logos, slogans and running page numbers are omitted; physical page ownership is retained.

The original PDF SHA-256 is `90f9f9e63526692fa299931ba8bce6269678bea7e122fb3d89c72644d718ef3c`.

## Source inconsistencies deliberately retained

- Section 11(b) says monthly contributions; Annexure V says quarterly.
- Section 11(e) measures settlement from claim submission; Annexure V says claim validation.
- File 1 field numbering jumps from 14 to 17 as printed.

The transcription does not resolve these discrepancies or invent missing rows.

## Preview activation

The existing intake pipeline prepared, built, validated and activated release `npci-oc242-20261202`. It computed 107 new embeddings and reused 14,060 cached vectors. Structural/per-document retrieval validation passed; the existing 55 graph anchors and 13 relationships remained valid and unchanged. OC242 remains searchable through ordinary retrieval without adding graph links.

Release validation and activation records are local under `data/releases/npci-oc242-20261202/`. They are ignored runtime files, not part of a Git-only checkout. See `PREVIEW.md` for rollback and isolation instructions. No original-project corpus or configuration was replaced.
