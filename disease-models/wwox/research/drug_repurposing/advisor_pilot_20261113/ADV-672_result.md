# ADV-672 — Extract the PDF-embedded figures for the six, and the correction that Step 0 forced on my ADV-669 and ADV-670

**Window:** IT Orchestrator, 2026-12-19. **Extraction only: no image was opened, viewed, captioned, OCR'd or described;** dimensions come from `pdfimages -list` and sizes from directory entries. Held PDFs only; no download, spend or contact; no third-party raw content in the repository (the repository carries only a metadata manifest; the images are under `files/figures/`, which does not ship). Public material; nothing here is medical advice. Files: `ADV-672_extract.py` (executable), `ADV-672_manifest.tsv` (source PDF, route, page or object, output name, bytes, pixels, short hash), `ADV-672_extract_output.txt`, `ADV-672_recross.py` and `ADV-672_recross_output.txt` (section 1).

## 0 · Read this first: Step 0 found a perimeter error in my ADV-669 and ADV-670, and it reverses part of what I told you
**ADV-669 and ADV-670 counted standalone images only under `files/fulltext` and `files/supplement`. `files/figures` was never in the perimeter.** It holds **3,271 files in 443 folders**, most of them extracted figures. With it included, the held standalone image files number **4,543 (not 1,384)**, and what I reported as "figures only inside a PDF" was largely a counting artefact. Re-run (`ADV-672_recross.py`, same script with the third directory added):
| Set | Documents | With standalone image files (ADV-669, as published) | With standalone image files, `files/figures` included | Figures only in a PDF, as published in ADV-670 | Figures only in a PDF, corrected |
|---|---:|---:|---:|---:|---:|
| Mention a WWOX-context substitution | 148 | 46 (319 files) | **91 (897 files)** | 38 | **9** |
| ...with a measurement term near a token | 60 | 17 (99) | **43 (471)** | 23 | **3** |
| Mention one of the six | 42 | 13 (121) | **22 (248)** | 13 | **4** |
| Mention one of 28 natural variants | 61 | 22 (147) | **32 (278)** | 14 | **4** |
| ...same variant beside a measurement term | 15 | 5 (24) | **8 (88)** | 4 | **1** |
So the sentence I gave you in ADV-670 section 3 ("the perimeter is about 1.6 times larger in documents") **is wrong in direction as a statement about unread material**: most of the "PDF-only" documents already had extracted figures in `files/figures`. What stays true: the P252A, G372R and P47T figure files were never **read** by any instrument (that is unchanged); and ADV-669's original perimeter for natural variants (22 documents, 147 files) was too small too, but for the opposite reason from the one I gave in ADV-670. **The corrected bound for natural variants is 32 documents with 278 standalone files, plus 4 documents with figures only inside a PDF: 36 documents.** The number 36 happens to equal my ADV-670 figure; the composition is different and I do not want the coincidence to hide it. **The statement ADV published ("two of the six have held figures after all") needs one more turn:** Johannsen 2018 has 3 extracted figure files (a figure-1 image, a figure-3 image, a 200-dpi render of the page holding figure 2, dated 2026-10-04) and Mallaret 2014 has 17 image files under two subfolders (`pdf_pages`, `renders_s3`), so both **were already extracted** and were counted as zero only because of my perimeter.

## 1 · Step 0: coverage and the route that exists
**Route that exists (precedent):** page renders at 200 dpi named `S_pageNN_200dpi.png` under a `supp_pages` subfolder for supplements; `pdf_pages` and `renders_s3` subfolders; embedded-image extraction by `pdfimages` for some papers (files named by page and object, for example `p4_img23`). **No tool or recipe exists in the repository** for it (`git grep` for the render commands finds only analysis notes and the receipts registry); `held_for_pmid.py` lists what exists per PMID and was the right instrument to ask first. I followed the precedent for naming (a subfolder per paper, page renders at 200 dpi) and added a per-document manifest.
**Coverage of the 13 documents** (the figures-only-in-PDF set from ADV-670), by directory counts, not by content:
| Document | Embedded images in the PDF (at least 200 px) | Existing image files under `files/figures` | Action |
|---|---:|---:|---|
| PMID 24369382 (Mallaret 2014, P47T) | 5 | 17 (`pdf_pages`, `renders_s3`) | covered |
| PMID 29808465 (Johannsen 2018, Q230P) | 2 | 3 | covered |
| PMID 26499798 | 3 | 6 | covered |
| PMID 32581702 | 8 | 4 | covered by directory; embedded count is higher than the files, not compared |
| PMID 34210081 | 6 | 4 (**the same two figures under two folders**, content duplicates) | covered; the duplicate trap ADV-671 found, left as is |
| PMID 39868255 | 20 | 14 | covered by directory |
| PMID 41562193 | 3 | 7 | covered |
| PMID 24932569 (Aldaz 2014) | 12 | 22 files, **11 of them zero bytes** | **defective: re-extracted** |
| PMID 29675105 | 4 | 3 files of the **same size, 5,543 bytes each** (likely thumbnails or placeholders, judged by size only) | **suspect: extracted anew, old files left** |
| PMID 25612104, 30361190, 30853297, 35792847 | 1, 4, 6, 2 | **0** | **extracted** |
"Covered" means a folder with image files exists; I did not compare it with the PDF, and "covered" does not mean the figure ADV needs is among them.

## 2 · What was extracted (six documents)
Under `files/figures/PMID<id>/adv672_extract/`, each with its own `manifest.tsv`. Route per document: **(i)** `pdfimages -png` for embedded images of at least 200 by 200 pixels (the embedded route returns whole figures here; **none of the 29 objects is under 10 KB or empty**, so I saw no fragment pattern by size), and **(ii)** `pdftoppm` at 200 dpi for **every page that holds at least one such image**, so that a figure whose panels are separate embedded objects can be read whole. Both are kept because I cannot tell by size which one reads better.
| Document | Embedded objects | Page renders |
|---|---:|---:|
| PMID 25612104 | 1 | 1 |
| PMID 30361190 | 4 | 2 |
| PMID 30853297 | 6 | 5 |
| PMID 35792847 | 2 | 2 |
| PMID 24932569 | 12 | 12 |
| PMID 29675105 | 4 | 4 |
| **Total** | **29 (21.8 MB)** | **26 (19.8 MB)** |
No PDF among the six was textless or scanned (each had at least one embedded image of 200 pixels or more). `files/figures` is now 1.3 GB; the disk is at 76 GB free. All of it is regenerable material under `storage_policy.md`.

## 3 · Which of ADV's statements this touches
- **"Two of the six have held figures after all":** true, and they were already extracted; the claim that they had none came from my perimeter.
- **The ADV-670 enlargement (22 to 36 documents, 147 to 228):** superseded by section 0. The perimeter for natural variants is 36 documents, but 32 of them already have standalone image files and the unread-material argument rests on **reading**, not on extraction.
- **RP-062 and the ADV-669 adjudication carry my ADV-670 numbers;** a dated correction line goes onto RP-062 with this delivery.

## 4 · What I checked, beside what I infer
**[checked]** the file counts, zero-byte files and sizes in `files/figures` for the 13 documents; the re-run counts (script output); the manifest rows against the output folders (29 + 26 rows; no row with zero bytes). **[inferred]** that the 11 zero-byte files in PMID 24932569 and the three same-size files of PMID 29675105 are defective extractions (by size, not by viewing); that "covered" documents suffice for ADV's reading (not checked).
