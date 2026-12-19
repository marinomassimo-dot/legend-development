# ADV-670 — Is the peer-review file a seam or a lucky file? And how many documents hold figures only inside a PDF?

**Window:** IT Orchestrator, 2026-12-19. **Count and classify only: no review file's content was read or printed** (a header marker is matched in the first three pages or 6,000 characters; a JATS tag is matched in the XML; nothing else is opened). A reviewer's objection is not a retraction, and this file does not characterise any review. Held material; no network, spend or contact. Public material; nothing here is medical advice; no dose or individual-level datum. Files: `ADV-670_identify.py` (executable), `ADV-670_review_files.tsv` (one row per review-bearing file, with the rule that found it), `ADV-670_pdf_docs.tsv` (one row per document with a PDF), `ADV-670_identify_output.txt`.

## 0 · Step 0
My ADV-669 outputs carry neither count: they counted standalone image files by document and said PDF-embedded figures were not counted. The assignment stands, and the second count turns out to change one number of ADV-669 (section 3).

## 1 · Peer-review and author-response files
**How each was identified (the rule, and what it would miss).** A file counts when any of three rules fires: (a) its path matches a name pattern (peer review, review process, reviewer, rebuttal, response to review, decision letter, author response, point by point, referee); (b) a header marker in the first three pages of a PDF or the first 6,000 characters of a txt, html, xml or docx file ("Peer Review File", "Review Process File", "Reviewer 1", "Response to Reviewers", "Point-by-point", "Decision letter", "Author Response", "Comments to the Authors" and variants); (c) a JATS `<sub-article>` with `article-type` reviewer-report, referee-report, decision-letter, editor-report or aggregated-review-documents. Tier 2 is separate and ambiguous: `reply` or `author-comment` sub-articles alone, which can also be a reply to a published commentary and not to a review.
**Validation:** by file-name convention and marker type only, not by reading (for example the Nature Communications `MOESM2_ESM` files, the EMBO `s00x` files and the BMJ Open `reviewer_comments` file are the journals' review-file conventions). **What the rule would miss:** a review appended **inside** the main PDF after page 3 (EMBO and others sometimes append a Review Process File to the article); scanned PDFs with no text (67 files in the whole perimeter had none); html pages whose review text lies beyond the first 20,000 characters; reviews in xlsx, zip or image form; non-English markers; a review stored under a name and header with none of the markers. **What it could over-count:** a methods supplement that contains the phrase "point-by-point" in its header. So 39 is a floor on files that announce themselves, and a ceiling only on the files I did not individually read.

**Counts (5,217 files scanned in `files/fulltext` and `files/supplement`).**
| Class | Files | Documents |
|---|---:|---:|
| Tier 1 (separate review file, or JATS review sub-article) | 58 | **39** (37 keyed by PMID or PMC id, plus 2 DOI-only files) |
| ...found by header marker / by JATS tag / by name (overlapping) | 30 / 29 / 2 | |
| Tier 2 only (reply or author-comment sub-article) | 2 | 2 (neither mentions WWOX) |
| Tier 1 documents whose held text mentions WWOX | | **5 document ids = 5 papers** (below) |
| ...of which pair a WWOX substitution with a measurement term or natural variant (ADV-669 sets) | | **1** (the G372R source ADV found) |
The five WWOX-relevant papers (by id and by what holds the review material; nothing about the review itself): PMID 34268881 (review file as three PDF copies plus one derived text file that already exists in the held folder, provenance not checked here); PMID 34747138 and its duplicate key PMC8649866 (one paper: JATS reviewer-report in six XML copies, plus an EMBO review-process PDF); PMID 42434280 (JATS reviewer-report); PMID 42770556 (JATS author-comment, editor-report, referee-report); and the DOI-only `10.1038_s44321-026-00558-7_peer_review.pdf` (its text mentions WWOX; the paper's main text is not held under that DOI, so substitution status is unknown). The second DOI-only file (`s42003-026-10958-7`, supplement `m1.pdf`) has no WWOX mention in the review file itself; whether the main paper concerns WWOX was not checked.

**Verdict on seam or lucky file: a handful for WWOX-relevant documents (5 papers, 1 touching a substitution), 39 for the whole corpus.** The corpus does not hold "tens" of WWOX-relevant adversarial readings; the finding for PMID 34268881 is neither a lucky file nor a systematic stock: it is one of **five**, and it is the only one that also touches a measured substitution. The other four are separately worth ADV's paper-by-paper look only if the paper bears on a claim the programme uses, which this count does not say.

## 2 · Figures held only inside a PDF
Documents with a PDF: **359** (30 further PDFs carry no PMID or PMC id and cannot be attributed to a document). Embedded images counted by `pdfimages -list` (images of at least 200 by 200 pixels, so rules and icons are excluded; nothing was extracted or viewed).
| Set | PDF documents | Figures **only** in a PDF (no standalone image file, at least one embedded image) | Embedded images |
|---|---:|---:|---:|
| All documents with a PDF | 359 | 228 | n/a |
| ...mentioning WWOX in any held text | 175 | 98 | n/a |
| ...mentioning a WWOX-context substitution (ADV-669 set) | 68 | 38 | 453 |
| ...with a measurement term near a substitution | 33 | 23 | 332 |
| ...mentioning one of the 28 natural variants | 22 | 14 | 81 |
| ...same variant beside a measurement term | 7 | 4 | 34 |
| ...mentioning one of the six | 19 | 13 | 76 |
Held **only** as PDF, with no xml, html, txt or docx form of the same document: 15 documents (11 mention WWOX); of the 228 with figures only in a PDF, 12 are held only as PDF (10 mention WWOX). The 13 documents mentioning one of the six with figures only in a PDF include the Q230P source (PMID 29808465, Johannsen 2018) and the P47T fibroblast source (PMID 24369382, Mallaret 2014).

## 3 · What this changes in ADV-669 (a correction to my own number)
ADV-669 bounded the blind spot for natural variants at "22 documents, 147 standalone image files, in practice 5 and 24". That counted standalone image files only. Adding PDF-embedded figures: **36 documents (22 with standalone files plus 14 with figures only inside a PDF) and 228 image objects (147 + 81)** for the 28 natural variants; and **9 documents and 58 image objects (24 + 34) where a natural variant already sits beside a measurement term.** The two sets are disjoint by construction. So Part 1 of ADV-669 ("for new variants the blind spot is small and bounded") still holds as a bounded perimeter, but the perimeter is **about 1.6 times larger in documents and 1.5 times larger in image objects** than I reported, and the four extra documents in the tight set include Mallaret 2014 (PMID 24369382), whose fibroblast result is one of the six. Counts of image objects are not counts of figures (one figure can hold several embedded images).

## 4 · What the counts cannot settle
Whether any image or review bears on a claim; the quality or direction of any review; the 41 unattributed standalone images and the 30 unattributed PDFs; reviews inside the main PDF beyond page 3; the 15 documents held only as PDF were not checked for scanned pages (a scanned PDF has no text and may also hide a WWOX mention, so those counts are floors).

## 5 · What I checked, beside what I infer
**[checked]** every count above by running `ADV-670_identify.py` (output file); the rule that found each review file (the TSV); WWOX mention in each review-bearing document's non-review text; the DOI-only files' WWOX mentions by count. **[inferred]** that the marker-matched files are review files (convention and header, not read); that the duplicate key PMC8649866 and PMID34747138 are one paper (same journal ids and the same review structure by file name; not compared by content).
