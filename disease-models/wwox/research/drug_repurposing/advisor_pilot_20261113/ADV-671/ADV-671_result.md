# ADV-671 result (HE, 2026-12-19): what a PMID holds on disk, and its figure legends, in one read-only command

Not medical advice; harness only. Landed: `framework/scripts/held_for_pmid.py`, `test_held_for_pmid.py` (5 tests), one README routing row.

## Step 0, duplicate check
README routing table and `tool_preflight.py` (fitz, pdftotext, pdftoppm, pdfimages present; ffmpeg absent, not needed). Nearest neighbours, each a different question:
* `paper_packet.py rank|surfaces --pmid` orders the surfaces the registry DECLARES by measured ppi; it does not list what is on disk by class, and on the PMID I tried (42157447) it printed eight ABSENT files from a deployment where none is held.
* `figure_legend_pairs.py <xml>` pairs one XML's graphics to captions, but truncates captions to 140 characters and starts from a file you already chose.
* `caption_census.py` asks whether captions sit inside the body of a surface.
Nothing shipped lists held files by class for a PMID or reads legends from XML and PDF alike. Not a duplicate.

## What it does (`held_for_pmid.py --pmid N [--full] [--json] [--files DIR]`)
* **Held files.** Every path under `files/` that holds N as a whole number (no digit on either side, and not preceded by `PMC`), so 3976291 never matches 39762914 and a PMC id is never read as a PMID. Then a second hop on the PMC id and DOI that a held XML *which declares this PMID* gives, so a peer-review file named by DOI only is found (`via DOI`). Classes: FULLTEXT_XML, FULLTEXT_TEXT, PDF, SUPPLEMENT, PEER_REVIEW, FIGURE_IMAGE, ARCHIVE, OTHER. The `_r2` suffix needs no guess: the path is matched, not a directory pattern.
* **Identity.** For each XML, the PMID, PMC id, DOI and title head it declares; an XML that declares another PMID is flagged `MISMATCH`, prints no legends under this PMID and lends no identifiers. That is the check that would have stopped the wrong-paper figure.
* **Legends.** JATS: label, caption (first 400 characters, `--full` for all) and graphic names from the XML with the most `<fig>`; the figure number is the label, never the file name. No XML with a figure: caption lines found by pattern in the main PDF's text (`pdftotext`), where a caption needs `Figure N.`/`Fig. N:` with the delimiter, the first such line per label is kept, and the output says it is incomplete by nature.
* No image is opened, nothing is OCR'd or captioned; writes nothing; exit 0 (2 on a non-numeric PMID). No match prints `NOTHING EXAMINED` and says it is not "no figures".

## Real runs
* 39762914: 6 files (1 figure image, 2 XML revisions, 3 supplement files incl. the `_r2` directory); identity printed (PMC11702139, the title); one JATS legend with its graphic.
* 15070730 (PDF and HTML held, no XML): 10 files; four legends from PDF text. A first pattern also took running-text references ("Fig. 1G Upper, lane 9") for captions; fixed by requiring the delimiter and keeping the first per label. **Seven figure images are held but only four legends were found**, and the tool now says so instead of looking complete.

## Limits
* A file named by neither the PMID, the PMC id nor the DOI of a held XML is not seen; a paper with only a PDF named by title is invisible.
* A PDF with a two-column or unusual caption layout can yield fewer captions than figures; the count line says when images outnumber legends.
* The peer-review class is by file name (`peer review`, `reviewer`, `rebuttal`, `decision letter`, `transparent process`); a differently named one is classed PDF or SUPPLEMENT.
* A linked worktree has no `files/`: the default is the primary checkout's, `--files` overrides.
