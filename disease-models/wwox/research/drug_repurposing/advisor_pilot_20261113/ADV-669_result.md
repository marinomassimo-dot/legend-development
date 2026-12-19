# ADV-669 — How big is the figure blind spot of the ADV-668 sweep, in measurement terms?

**Window:** IT Orchestrator, 2026-12-19. Counting and cross-referencing only, as the brief asks: **no image was opened, captioned, OCR'd or described**; file names and directory-entry sizes only. Held material; no network, spend or contact. Public material; nothing here is medical advice; no dose or individual-level datum. Files: `ADV-669_cross.py` (executable), `ADV-669_cross_output.txt`, `ADV-669_doc_sets.tsv` (one row per document with the flags and image counts; document ids only). The script needs the ADV-668 sweep's own TSV, which stays in scratch because it holds third-party text windows.

## 0 · Step 0: do my denominators already carry the cross?
No. ADV-668 counted images by file extension only (1,384 files in `files/fulltext` and `files/supplement`) and never tied them to documents; its result named the image files as unexamined without sizing the overlap. The assignment stands.

## 1 · The cross, with denominators
Images: **1,384** files (jpg, jpeg, png, gif, webp, tif, tiff, eps, emf). **1,343** are attributable to a document by a PMID or PMC id in the path (**165** documents); **41** carry no id and cannot be attributed. Document sets are the ADV-668 mention census, with figure-panel labels and cell-line names removed (the same 435-token filter), restricted to a substitution token within 1,500 characters of a WWOX mention.
| Document set (definition) | Documents | With image files | Image files (of those, >= 30 KB) |
|---|---:|---:|---:|
| Mention a WWOX-context substitution token | 148 | 46 | 319 (287) |
| ... and a measurement term within 350 characters of a token | 60 | 17 | 99 (97) |
| Mention one of the **six** measured variants | 42 | 13 | 121 (112) |
| Mention one of **28 natural variants** (the 13 classified alleles, the set B alleles, the six, P47R, L239R, E17K) | 61 | 22 | 147 (132) |
| ... same variant with a measurement term in its window | 15 | 5 | 24 (23) |
| Image files in documents with **no** substitution mention | | | **1,065 of 1,384 (77 %)** |
So the part of the image holdings that could bear on the question is **319 files in 46 documents at the widest definition, 147 files in 22 documents for natural variants, and 24 files in 5 documents where a natural variant already sits beside a measurement term in the text.** About three quarters of the images belong to documents with no substitution at all. Almost all are not icons (287 of 319 are 30 KB or larger by directory entry; file size says nothing about content).

## 2 · Where the six measurements sit, by file name only
The measurement papers the census names, and what is held beside their text:
| Source (variant) | Text held | Standalone image files held (by path) |
|---|---|---:|
| Zhang 2025, PMID 41124647 (P252A, P282A) | yes | **7** (`ADVS-13-e07602-g001`, g003, g007 and others) |
| Steinberg 2021, PMID 34268881 (G372R) | yes | **24** (`EMMM-13-e13610-g006`, g008, g010 and others) |
| Hussain 2023, PMID 36828035 (P47T, mouse cerebellum) | yes | **9** |
| Mallaret 2014, PMID 24369382 (P47T, fibroblasts) | yes, PDF and html | **0** standalone (figures only inside the PDF or html) |
| Johannsen 2018, PMID 29808465 (Q230P) | yes, PDF and txt | **0** standalone (figures only inside the PDF) |
| A141T source (Ongen 2026 per the census) | **not held** | none |
Three of the six measurement papers have figure files held (**40** image files), two have figures only embedded in PDF or html (not counted by this cross), one has nothing held. This is where the A141T statistic and the P252A numbers the census placed "in figures" would be, if they are anywhere in held material.

## 3 · What the number means for the conclusion ADV published
**For the question "is there a seventh variant with a protein measurement": the blind spot is small and bounded.** The documents that mention a natural variant number 61; 22 have image files; for 17 of those 22 no measurement term sits within 350 characters of the variant (the window rule that missed Q230P once, so this is a weaker statement than "none"). A seventh would have to appear **only in a figure, with no sentence naming the variant in the text or captions** (captions are text and were swept) in one of at most **22 documents / 147 files**, and in practice in the 5 documents / 24 files where the variant and a measurement term already coexist. I cannot exclude it; I rate it a small residual, not a gap that undoes tonight's conclusion. The "bottleneck is data acquisition" statement stands for new variants, with that perimeter now measured: 22 documents and 147 image files, not asserted.
**For the numbers of the six already measured: the blind spot is real and is held material.** The P252A and P282A values (Zhang 2025, 7 figure files) and the G372R and P47T figures (Steinberg 2021, 24 files; Hussain 2023, 9 files) are unread by every instrument used so far. That is **reading work the laboratory can do on what it holds**, and it concerns quantification of known measurements, not discovery of new ones. It needs a reader of figures, not another sweep, and it is outside this assignment's perimeter. So the correction ADV owes the operator is narrow: "measurement is the bottleneck" holds for **new variants**; for **the six existing ones** part of the quantitative detail sits in held, unread figures.

## 4 · What the cross cannot settle
- **Image content:** nothing here says what any image shows; a count of files in a document is not a count of figures or panels.
- **PDF-embedded and html-embedded figures:** the 654 PDF files and 152 html files carry figures that are not standalone image files. Documents held **only** as PDF (Johannsen 2018 is one) are under-counted to zero in this cross.
- **The 41 unattributed images** and the 5,215-file perimeter's other non-text types (107 zip archives, 33 videos, 558 json) were not examined.
- **Attribution by path:** a PMID in a folder name is taken as the document; a shared folder could misassign. Spot-read at file-name level for the six sources only.
- **Definitions matter:** the 148 here (non-noise tokens, WWOX within 1,500 characters) is smaller than ADV-668's 91 windowed documents plus panel labels; the two filters are stated in the script.

## 5 · What I checked, beside what I infer
**[checked]** every count above by running `ADV-669_cross.py` against the held directories and the ADV-668 sweep output; the file names and sizes of the figure files listed for the three sources; the absence of standalone images for Mallaret and Johannsen. **[inferred]** that captions in the xml and html sources are in the text swept by ADV-668 (true of the formats read, not checked per document); that the five documents with a natural variant beside a measurement term are the ones to read first.
