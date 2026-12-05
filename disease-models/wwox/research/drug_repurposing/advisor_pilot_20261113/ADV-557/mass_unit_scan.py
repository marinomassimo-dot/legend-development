#!/usr/bin/env python3
"""ADV-557 read-only scanner for mass-per-volume and mass-per-mass units.

Usage:
  mass_unit_scan.py section <pages_dir>            built Compound Analyses section, per card
  mass_unit_scan.py outside <pages_dir>            every other file of the Pages package (and index.html outside the section)
  mass_unit_scan.py sources <drug_repurposing_dir> the card sources the generator reads for card text: continuous_compounds/README.md and cycle_20261123/README.md
  mass_unit_scan.py dossiers <drug_repurposing_dir> the per-compound README dossiers linked from cards as "Full dossier" (their text does not enter a card; read only)
  mass_unit_scan.py tree <drug_repurposing_dir>    every text file under continuous_compounds/ (dossiers; informational)
  add --summary to print only counts; --json OUT to write the masked hit list.

Every printed context masks each digit as '#', so the output never carries an amount.
Nothing is written except the optional --json file; no card is edited.

The classes are those fixed in ADV-557_predictions.md:
  MEASURED  sample word (plasma, serum, blood, CSF, brain, tissue, ...) and no administration verb
  BATH      culture/medium/bath/slice/recombinant/assay/in vitro word and no administration verb
  DOSING    an administration, feeding or regimen word in the same sentence as the unit
  UNCLEAR   none of the above; read by hand
A hit also carries id=yes/no: a PMID, PMC id, DOI, GSE/NCT/accession or a "(Surname Year)" tag inside the same sentence.
"""
import sys, re, json, html
from pathlib import Path
from collections import Counter

import importlib.util
_spec = importlib.util.spec_from_file_location("dose_scan", Path(__file__).resolve().parent.parent / "ADV-476" / "dose_scan.py")
_ds = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ds)
PATTERNS = _ds.MASS_UNIT_PATTERNS  # one definition of the unit patterns, in dose_scan.py
ADMIN = re.compile(
    r"\b(?:given|administ\w*|inject\w*|dos(?:e|ed|es|ing|age)|fed|feed(?:ing)?|diet\w*|chow|drinking water|gavage|i\.?p\.?|i\.?v\.?|s\.?c\.?|oral(?:ly)?|p\.o\.|"
    r"intraperitoneal\w*|intravenous\w*|subcutaneous\w*|intranasal\w*|treated with|treatment with|supplemented with|received|infus\w*|regimen|twice daily|once daily|"
    r"daily|per day|a day|bid|qd|vehicle|bolus|loading|maintenance)\b", re.I)
SAMPLE = re.compile(
    r"\b(?:plasma|serum|blood|CSF|cerebrospinal|brain|tissue|liver|kidney|muscle|urine|cortex|hippocamp\w*|lysate|homogenate|whole blood|saliva|milk|"
    r"concentration[s]?|level[s]?|peak|trough|Cmax|AUC|exposure|measured|sampled)\b", re.I)
BATHW = re.compile(
    r"\b(?:cells?|cultur\w*|medium|media|bath|slices?|recombinant|assay|in vitro|lysate|enzyme|neurons?|astrocytes?|fibroblasts?|organoids?|incubat\w*|well|buffer|"
    r"HEK\d*|HepG\d|SH-SY5Y|iPSC\w*|extract)\b", re.I)
IDENT = re.compile(r"\bPMID\b|\bPMC\s?\d|\bdoi\b|10\.\d{4,}/|\bGSE\s?\d|\bNCT\s?\d|\bGCST\d|\b[A-Z][a-z]+ (?:et al\.?,? )?(?:19|20)\d\d\b|\(\s*[A-Z][a-z]+(?: et al\.?)?,? (?:19|20)\d\d\s*\)", re.I)
SENT_SPLIT = re.compile(r"(?<=[.;!?])\s+(?=[A-Z0-9(\[\"“])")


def mask(s):
    return re.sub(r"\d", "#", s)


def classify(sent):
    admin = bool(ADMIN.search(sent))
    if admin:
        return "DOSING"
    bath = bool(BATHW.search(sent))
    sample = bool(SAMPLE.search(sent))
    # a sentence with both a sample and a bath word: the bath word wins only if no sample word names a body fluid or tissue
    fluid = re.search(r"\b(?:plasma|serum|blood|CSF|cerebrospinal|brain|tissue|liver|kidney|muscle|urine|cortex|hippocamp\w*|milk|saliva)\b", sent, re.I)
    if fluid and not re.search(r"\b(?:cells?|cultur\w*|medium|media|bath|slices?|in vitro)\b", sent, re.I):
        return "MEASURED"
    if bath:
        return "BATH"
    if sample:
        return "MEASURED_WEAK"
    return "UNCLEAR"


def strip_tags(s):
    return html.unescape(re.sub(r"<[^>]+>", " ", s))


def sentence_hits(text, where):
    out = []
    text = re.sub(r"\s+", " ", text)
    for sent in SENT_SPLIT.split(text):
        kinds = []
        for kind, rx in PATTERNS:
            for m in rx.finditer(sent):
                kinds.append((kind, m.start(), m.end()))
        if not kinds:
            continue
        has_num = bool(re.search(r"\d", sent[max(0, min(s for _, s, _ in kinds) - 12): max(e for _, _, e in kinds)]))
        cls = classify(sent)
        out.append({"where": where, "kinds": sorted({k for k, _, _ in kinds}), "numeric": has_num, "cls": cls,
                    "id": "yes" if IDENT.search(sent) else "no", "context": mask(sent)[:420]})
    return out


def card_spans(raw):
    return [(m.group(1), m.start(), m.end()) for m in re.finditer(r'<article class="ca-card" id="analysis-([^"]+)">.*?</article>', raw, re.S)]


def scan_section(pages):
    raw = Path(pages, "index.html").read_text(encoding="utf-8", errors="replace")
    a = raw.index('<section id="compound-analyses"')
    b = raw.index("</section>", a) + len("</section>")
    sec = raw[a:b]
    hits = []
    cards = card_spans(sec)
    for cid, s, e in cards:
        hits += sentence_hits(strip_tags(sec[s:e]), f"card:{cid}")
    covered = [(s, e) for _, s, e in cards]
    rest, last = [], 0
    for s, e in covered:
        rest.append(sec[last:s]); last = e
    rest.append(sec[last:])
    hits += sentence_hits(strip_tags("".join(rest)), "section_outside_cards")
    return hits, {"cards": len(cards), "section_bytes": len(sec.encode())}


def scan_outside(pages):
    hits, n = [], 0
    root = Path(pages)
    for p in sorted(root.rglob("*")):
        if not p.is_file() or p.suffix not in (".html", ".json", ".js", ".md", ".txt", ".jsonl", ".pdf"):
            continue
        if p.suffix == ".pdf":
            import subprocess
            raw = subprocess.run(["pdftotext", "-layout", str(p), "-"], capture_output=True, text=True).stdout
        else:
            raw = p.read_text(encoding="utf-8", errors="replace")
        if p.name == "index.html" and p.parent == root and '<section id="compound-analyses"' in raw:
            a = raw.index('<section id="compound-analyses"'); b = raw.index("</section>", a) + len("</section>")
            raw = raw[:a] + raw[b:]
        n += 1
        txt = strip_tags(raw) if p.suffix == ".html" else html.unescape(raw)
        hits += sentence_hits(txt, str(p.relative_to(root)))
    return hits, {"files": n}


def scan_files(files, base):
    hits = []
    for p in files:
        hits += sentence_hits(p.read_text(encoding="utf-8", errors="replace"), str(p.relative_to(base)))
    return hits, {"files": len(files)}


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    mode, path = a[0], Path(a[1])
    if mode == "section":
        hits, meta = scan_section(path)
    elif mode == "outside":
        hits, meta = scan_outside(path)
    elif mode == "sources":
        files = [path / "continuous_compounds" / "README.md", path / "cycle_20261123" / "README.md"]
        hits, meta = scan_files([f for f in files if f.is_file()], path)
    elif mode == "dossiers":
        files = sorted((path / "continuous_compounds").glob("*/README.md"))
        hits, meta = scan_files(files, path)
    elif mode == "tree":
        cc = path / "continuous_compounds"
        files = sorted(p for p in cc.rglob("*") if p.is_file() and p.suffix in (".md", ".tsv", ".json", ".jsonl", ".txt"))
        hits, meta = scan_files(files, path)
    else:
        raise SystemExit(__doc__)
    by_cls = Counter(h["cls"] for h in hits)
    num = [h for h in hits if h["numeric"]]
    print(f"mode={mode} meta={meta} sentences_with_unit={len(hits)} with_number={len(num)}")
    print("by class (all):", dict(by_cls), "| by class (numeric):", dict(Counter(h['cls'] for h in num)))
    print("numeric without identifier in sentence:", sum(1 for h in num if h["id"] == "no"))
    if "--json" in sys.argv:
        Path(sys.argv[sys.argv.index("--json") + 1]).write_text(json.dumps(hits, indent=1), encoding="utf-8")
    if "--summary" not in sys.argv:
        for h in hits:
            print(f"[{h['where']}] {h['cls']} id={h['id']} num={'Y' if h['numeric'] else 'n'} {','.join(h['kinds'])}: ...{h['context']}...")


if __name__ == "__main__":
    main()
