#!/usr/bin/env python3
"""What this deployment holds on disk for one PMID, by class, and the figure legends of the paper (ADV-671, 2026-12-19).

WHY. Before a figure is opened, a reader has to know which files exist for the paper, which of them is the main text, a supplement or a peer-review file, and what each figure is
called. The held files carry no one naming rule (`PMID39762914_Driedger2025_PMC_r2.xml`, `PMID…_assets/`, `figures/PMID…_r2/`, a peer-review PDF named by DOI only), so the question
was answered each time by a throwaway script, and a PMID inferred from a partial directory match once led to opening the wrong paper's figure. `paper_packet.py rank` answers a
different question (which DECLARED surface is best, from the registry) and `figure_legend_pairs.py` pairs one XML's graphics to captions; neither lists what is on disk for a PMID.

WHAT. For `--pmid N`:
  * every file under `files/` whose path holds N **as a whole number** (digit boundaries: 3976291 never matches 39762914), then a second hop on the identifiers the held XML itself
    declares (its PMC id and DOI), so a peer-review file named by DOI only is found and labelled `via DOI`;
  * a class per file: FULLTEXT_XML, FULLTEXT_TEXT, PDF, SUPPLEMENT, PEER_REVIEW, FIGURE_IMAGE, ARCHIVE, OTHER;
  * the identity each held XML declares (its PMID and title head) and a `MISMATCH` flag when the PMID it declares is not the one asked for;
  * the figure legends: JATS `<fig>` label, full caption and graphic file names from the XML that holds the most figures; when no held XML has a figure, caption lines found by
    pattern in the text of the main-text PDF (`pdftotext`; incomplete by nature, said so).
Paths, classes and legend text only: no image is opened, nothing is OCR'd or captioned. Writes nothing, gates nothing, exits 0 (2 on a bad argument). An empty population prints
`NOTHING EXAMINED`, never a clean-looking empty list (`harness_development_principles.md` principle 3a).

    python3 framework/scripts/held_for_pmid.py --pmid 39762914
    python3 framework/scripts/held_for_pmid.py --pmid 39762914 --full        # whole captions, not the first 400 characters
    python3 framework/scripts/held_for_pmid.py --pmid 39762914 --json
    python3 framework/scripts/held_for_pmid.py --pmid 39762914 --files /path/to/files    # a worktree has no files/: the primary's is the default
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import figure_legend_pairs as flp  # noqa: E402

IMAGE_EXT = {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".gif", ".svg", ".webp"}
TEXT_EXT = {".txt", ".html", ".htm", ".md"}
ARCHIVE_EXT = {".zip", ".gz", ".tar", ".tgz"}
PEER = re.compile(r"peer[_\- ]?review|reviewer|rebuttal|decision[_\- ]letter|transparent[_\- ]process|review[_\- ]file", re.I)
SUPP = re.compile(r"supp|moesm|mmc\d|media[_\-]\d|additional[_\- ]file|esm\d|_si[_.\-]|assets", re.I)
# a caption opens "Figure 3." / "Fig. 3:" / "Figure S2 |": the delimiter after the bare number is required, so a running-text reference ("Fig. 1G Upper, lane 9") is not taken for one
CAPTION_LINE = re.compile(r"^\s*(?:Figure|Fig\.?)\s*(S?\d+)\s*[\.\:\|–—]\s*(\S.*)$")
REVIEW_KINDS = {"reviewer-report", "editor-report", "decision-letter", "author-comment", "aggregated-review-documents", "referee-report"}
STUB_CHARS = 200            # a review section shorter than this is a heading, not a review
MAX_PDF_BYTES = 80 * 1024 * 1024


def files_root(given: str | None) -> Path:
    """The `files/` tree: a linked worktree does not carry it, so the primary checkout's is the default."""
    if given:
        return Path(given).resolve()
    here = Path(__file__).resolve().parent
    done = subprocess.run(["git", "-C", str(here), "rev-parse", "--path-format=absolute", "--git-common-dir"], capture_output=True, text=True)
    primary = Path(done.stdout.strip()).parent if done.returncode == 0 and done.stdout.strip() else here.parents[1]
    return primary / "files"


def _bounded(token: str) -> re.Pattern[str]:
    # whole number: no digit on either side; a number that follows "PMC" is a PMC id, not this PMID
    lead = "" if token.upper().startswith("PMC") else r"(?<!PMC)"
    return re.compile(lead + r"(?<![0-9])" + re.escape(token) + r"(?![0-9])", re.I)


def classify(rel: str) -> str:
    low = rel.lower()
    ext = Path(low).suffix
    name = Path(low).name
    if PEER.search(name):
        return "PEER_REVIEW"
    if SUPP.search(rel):
        return "SUPPLEMENT"
    if ext in ARCHIVE_EXT:
        return "ARCHIVE"
    if ext in IMAGE_EXT:
        return "FIGURE_IMAGE"
    if ext in (".xml", ".nxml"):
        return "FULLTEXT_XML"
    if ext in TEXT_EXT:
        return "FULLTEXT_TEXT"
    if ext == ".pdf":
        return "PDF"
    return "OTHER"


def scan(root: Path, tokens: list[tuple[str, str]]) -> list[dict]:
    """Every file whose relative path holds one of the tokens as a whole identifier; the first matching basis wins."""
    pats = [(basis, _bounded(tok)) for basis, tok in tokens]
    found: dict[str, dict] = {}
    for base, _dirs, names in os.walk(root):
        for name in names:
            full = Path(base) / name
            rel = str(full.relative_to(root))
            for basis, pat in pats:
                if pat.search(rel):
                    try:
                        size = full.stat().st_size
                    except OSError:
                        size = -1
                    found[rel] = {"path": rel, "class": classify(rel), "bytes": size, "basis": basis}
                    break
    return [found[k] for k in sorted(found)]


def identity(xml_path: Path) -> dict:
    """What the XML itself declares: its PMID, PMC id, DOI and the head of its title."""
    out = {"pmid": "", "pmcid": "", "doi": "", "title": "", "figs": 0, "review_sections": []}
    try:
        root = ET.fromstring(xml_path.read_bytes())
    except (ET.ParseError, OSError):
        out["title"] = "(not parseable as XML)"
        return out
    for el in root.iter():
        tag = flp._local(el.tag)
        if tag == "article-id":
            kind = (el.get("pub-id-type") or "").lower()
            val = (el.text or "").strip()
            if kind == "pmid" and not out["pmid"]:
                out["pmid"] = val
            elif kind in ("pmc", "pmcid", "pmc-uid") and not out["pmcid"]:
                out["pmcid"] = ("PMC" + val) if val.isdigit() else val
            elif kind == "doi" and not out["doi"]:
                out["doi"] = val
        elif tag == "article-title" and not out["title"]:
            out["title"] = flp._text(el)[:110]
        elif tag == "fig":
            out["figs"] += 1
        elif tag == "sub-article":                                  # a review-process section: the TAG is not a held review, its text is (ADV-670: "Reviewer Report", 15 characters)
            kind = (el.get("article-type") or "").lower()
            if kind in REVIEW_KINDS or "review" in kind:
                out["review_sections"].append({"type": kind, "chars": len("".join(el.itertext()).strip())})
    return out


def xml_legends(xml_path: Path, full: bool) -> list[dict]:
    root = ET.fromstring(xml_path.read_bytes())
    rows = []
    for fig in root.iter():
        if flp._local(fig.tag) != "fig":
            continue
        label = flp._text(next((c for c in fig if flp._local(c.tag) == "label"), None))
        cap = flp._text(next((c for c in fig.iter() if flp._local(c.tag) == "caption"), None))
        graphics = [g.get(flp.XLINK) or g.get("href") or "" for g in fig.iter() if flp._local(g.tag) == "graphic"]
        rows.append({"label": label, "caption": cap if full else cap[:400], "graphics": [g for g in graphics if g]})
    return rows


def pdf_legends(pdf: Path, full: bool) -> list[dict] | str:
    """Caption lines found by pattern in the PDF text; a string is the reason there are none."""
    if not shutil.which("pdftotext"):
        return "pdftotext is not installed here (tool_preflight.py)"
    if pdf.stat().st_size > MAX_PDF_BYTES:
        return f"PDF larger than {MAX_PDF_BYTES // (1024 * 1024)} MB: not read"
    done = subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, text=True, errors="replace", timeout=120)
    if done.returncode != 0 or not done.stdout.strip():
        return "the PDF has no text layer pdftotext can read"
    rows, current = [], None
    seen: set[str] = set()
    for line in done.stdout.splitlines():
        m = CAPTION_LINE.match(line)
        if m and len(m.group(2)) > 12 and m.group(1) not in seen:       # the first caption-shaped line of a label; a later one is a reference
            seen.add(m.group(1))
            current = {"label": "Figure " + m.group(1), "caption": m.group(2).strip(), "graphics": []}
            rows.append(current)
        elif current is not None:
            if line.strip():
                current["caption"] += " " + line.strip()
            else:
                current = None
    for r in rows:
        r["caption"] = r["caption"] if full else r["caption"][:400]
    return rows


def report(pmid: str, root: Path, full: bool) -> dict:
    out: dict = {"pmid": pmid, "files_root": str(root), "files": [], "identities": {}, "legends": None, "legends_source": "", "notes": []}
    if not root.is_dir():
        out["notes"].append(f"{root} is not a directory: nothing can be held here")
        return out
    held = scan(root, [("PMID", pmid)])
    ids = {}
    for f in held:
        if f["class"] == "FULLTEXT_XML":
            ids[f["path"]] = identity(root / f["path"])
    extra: list[tuple[str, str]] = []
    for ident in ids.values():
        if ident["pmid"] == pmid:                                # only an XML that is this paper's own lends identifiers
            if ident["pmcid"]:
                extra.append(("via PMCID", ident["pmcid"]))
            if ident["doi"]:
                extra.append(("via DOI", ident["doi"].replace("/", "_")))
    if extra:
        seen = {f["path"] for f in held}
        held += [f for f in scan(root, list(dict.fromkeys(extra))) if f["path"] not in seen]
        for f in held:
            if f["class"] == "FULLTEXT_XML" and f["path"] not in ids:
                ids[f["path"]] = identity(root / f["path"])
    out["files"] = sorted(held, key=lambda f: (f["class"], f["path"]))
    for path, ident in ids.items():
        ident["mismatch"] = bool(ident["pmid"]) and ident["pmid"] != pmid
        ident["no_pmid_declared"] = not ident["pmid"]
        out["identities"][path] = ident
    mine = {p: i for p, i in ids.items() if i["pmid"] == pmid or (not i["pmid"] and not i["mismatch"])}
    best = max(mine, key=lambda p: (mine[p]["figs"], p), default=None)
    if best and mine[best]["figs"] > 0:
        out["legends"] = xml_legends(root / best, full)
        out["legends_source"] = f"JATS XML {best} ({mine[best]['figs']} <fig>)"
    else:
        pdfs = [f for f in held if f["class"] == "PDF"]
        for pdf in pdfs:
            got = pdf_legends(root / pdf["path"], full)
            if isinstance(got, list) and got:
                out["legends"], out["legends_source"] = got, f"PDF text {pdf['path']} (caption lines found by pattern; incomplete by nature)"
                break
            if isinstance(got, str):
                out["notes"].append(f"{pdf['path']}: {got}")
        if out["legends"] is None:
            out["notes"].append("no held XML with a <fig> and no main-text PDF whose text yields caption lines: no legends here")
    return out


def render(rep: dict) -> str:
    files, lines = rep["files"], []
    if not files:
        lines.append(f"NOTHING EXAMINED: no file under {rep['files_root']} names PMID {rep['pmid']} as a whole number, and no held XML lends a PMC id or DOI to look further.")
        lines += [f"  {n}" for n in rep["notes"]]
        lines.append("This is not 'the paper has no figures': it is a paper this deployment holds nothing of (acquire it, `find-fulltext` / `reacquire.py`).")
        return "\n".join(lines)
    counts: dict[str, int] = {}
    for f in files:
        counts[f["class"]] = counts.get(f["class"], 0) + 1
    lines.append(f"HELD for PMID {rep['pmid']}: {len(files)} file(s) under {rep['files_root']}: " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
    last = ""
    for f in files:
        if f["class"] != last:
            lines.append(f"  [{f['class']}]")
            last = f["class"]
        size = f"{f['bytes']:,} B" if f["bytes"] >= 0 else "unreadable"
        lines.append(f"    {f['path']}  ({size}; {f['basis']})")
    for path, ident in rep["identities"].items():
        flag = "  **MISMATCH: this XML declares another PMID, it is NOT this paper**" if ident["mismatch"] else ("  (declares no PMID)" if ident["no_pmid_declared"] else "")
        lines.append(f"  IDENTITY {path}: PMID {ident['pmid'] or '-'} · {ident['pmcid'] or '-'} · DOI {ident['doi'] or '-'} · \"{ident['title']}\" · {ident['figs']} fig{flag}")
    for path, ident in rep["identities"].items():
        for sec in ident["review_sections"]:
            verdict = "STUB: a heading only, NO review text is held in this XML" if sec["chars"] < STUB_CHARS else "review text present"
            lines.append(f"  REVIEW-TAG {path}: <sub-article article-type=\"{sec['type']}\"> holds {sec['chars']} character(s): {verdict}")
    if rep["legends"]:
        lines.append(f"LEGENDS ({len(rep['legends'])}) from {rep['legends_source']}")
        for r in rep["legends"]:
            gf = f"  [{', '.join(r['graphics'])}]" if r["graphics"] else ""
            lines.append(f"  {r['label'] or '(no label)'}{gf}\n      {r['caption']}")
    images = counts.get("FIGURE_IMAGE", 0)
    if rep["legends"] is not None and images > len(rep["legends"]) and rep["legends_source"].startswith("PDF"):
        lines.append(f"NOTE: {images} figure image(s) are held but {len(rep['legends'])} legend(s) were found in the PDF text: the others were not matched by pattern, read them in the paper")
    for n in rep["notes"]:
        lines.append(f"NOTE: {n}")
    lines.append("LIMITS: paths, classes and legend text only; no image was opened. A file named by neither the PMID, the PMC id nor the DOI of a held XML is not seen. "
                 "The figure number is the XML label, never the file name (figure_legend_pairs.py).")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--pmid", required=True)
    ap.add_argument("--files", default=None, help="the files/ tree (default: the primary checkout's)")
    ap.add_argument("--full", action="store_true", help="whole captions instead of the first 400 characters")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    if not re.fullmatch(r"\d{1,9}", args.pmid):
        print(f"REFUSED: {args.pmid!r} is not a PMID (digits only)", file=sys.stderr)
        return 2
    rep = report(args.pmid, files_root(args.files), args.full)
    print(json.dumps(rep, indent=1) if args.json else render(rep))
    return 0


if __name__ == "__main__":
    sys.exit(main())
