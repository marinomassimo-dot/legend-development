#!/usr/bin/env python3
"""ADV-450: mechanical methods-level screen of PMC open-access full texts.

Usage: python3 -I methods_screen.py PROFILE POOL.tsv OUT.tsv [MAXN]
PROFILE is A (immature cortical slice + AMPAR antagonist), B (oligodendrocyte-lineage AMPAR) or
C (patient-variant human cell or organoid, functional readout). POOL.tsv is the output of pool.py.
For every pool row that has a PMC id, the PMC XML is fetched (efetch db=pmc), the body text is split
into sentences, and for each profile category up to two matching sentences are kept (cut to 260 characters).
The output is evidence of strings in the text, not of experiments: every row that matters is read by hand.
OUT.tsv columns: pmcid, pmid, year, last_author, title, oa_text (Y/N), then per category: n_hits | snippets.
Only PMC ids are sent to NCBI. No contact detail is sent (eutils.py sends no User-Agent).
"""
import os
import re
import sys
import urllib.parse
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, *([".."] * 8), "framework", "scripts")))
import eutils  # noqa: E402

BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"

AGE = r"\bP\s?(?:[0-9]|[1-3][0-9])\b|postnatal day\s?\d+|\bPND\s?\d+|\d+\s?(?:-|to|–)\s?\d+[- ]?(?:day|days|week|weeks)[- ]old|\bneonat\w+|\bimmature\b|\bjuvenile\b"
AMPA = r"NBQX|CNQX|DNQX|GYKI\s?\d*|perampanel|talampanel|AMPA(?:R)? (?:receptor )?(?:antagonist|blocker|block)|IEM[- ]?1460|philanthotoxin|NASPM|CP-465,?022|GluA2[- ]lacking"
PROFILES = {
    "A": {
        "slice": r"\bslices?\b",
        "age": AGE,
        "ampa_antag": AMPA,
        "burst": r"spontaneous (?:bursts?|burst|epileptiform|network|synchron\w+|activity)|epileptiform|interictal|\bictal\b|seizure-like|\bUp[- ]states?\b|\bbursting\b|network burst|giant depolari[sz]ing",
        "genetic": r"knockout|knock-out|knock-in|knockin|conditional|\bCre\b|mutant|haploinsufficien\w+|heterozygous|null",
    },
    "B": {
        "ol_lineage": r"\bOPCs?\b|NG2|oligodendrocyte precursor|oligodendrocyte progenitor|Olig2|PDGFR\w*|Enpp6|BCAS1|\bCC1\b|\bMBP\b|myelinat\w+",
        "ampa_antag": AMPA + r"|GluA[1-4]|AMPA",
        "age": AGE,
        "prep": r"\bslices?\b|cultur\w+|in vivo|injected|intraperitoneal|systemic\w*|oral\w*|gavage|drinking water|osmotic pump",
        "counts": r"stereolog\w+|cells? per (?:mm|field|section)|density|percent(?:age)? of|immunohistochem\w+|immunofluorescen\w+|counted|quantif\w+",
    },
    "C": {
        "human_cells": r"\biPSCs?\b|induced pluripotent|\borganoids?\b|\bhESC|human embryonic stem|patient-derived|isogenic|fibroblast|lymphoblast|\bHEK ?293\w*",
        "variant": r"missense|variants? of uncertain|patient variants?|disease[- ]associated variants?|patient mutations?|pathogenic variants?|CRISPR|base edit\w+|prime edit\w+|knock-in|isogenic",
        "functional": r"patch[- ]clamp|whole-cell|multi-?electrode|\bMEA\b|calcium imaging|electrophysiolog\w+|network activity|splicing assay|minigene|mini-gene|luciferase|co-?immunoprecipitat\w+|pulse-chase|cycloheximide chase",
        "neural": r"neurons?|neural|cortical|forebrain|brain organoid|cerebral organoid",
    },
}


def get_text(pmcid):
    url = BASE + "efetch.fcgi?db=pmc&retmode=xml&id=" + urllib.parse.quote(pmcid.replace("PMC", ""))
    code, body = eutils.fetch(url)
    if code != 200 or not body:
        return None, "http %s" % code
    try:
        root = ET.fromstring(body)
    except ET.ParseError:
        return None, "parse error"
    body_el = root.find(".//body")
    if body_el is None:
        return None, "no body (abstract-only or embargoed)"
    text = " ".join("".join(p.itertext()) for p in body_el.iter("p"))
    return re.sub(r"\s+", " ", text), "ok"


def main():
    profile, pool, out = sys.argv[1], sys.argv[2], sys.argv[3]
    maxn = int(sys.argv[4]) if len(sys.argv) > 4 else 10**9
    cats = PROFILES[profile]
    rows, seen = [], set()
    for line in open(pool):
        if line.startswith("#") or not line.strip():
            continue
        f = line.rstrip("\n").split("\t")
        if len(f) < 9 or f[2] in seen:
            continue
        seen.add(f[2])
        rows.append(f)
    cand = [r for r in rows if r[3]][:maxn]
    print("pool distinct", len(rows), "with PMC id", len([r for r in rows if r[3]]), "screened", len(cand))
    head = ["pmcid", "pmid", "year", "last_author", "title", "oa_text"] + [c + "(n|snips)" for c in cats]
    outl = ["\t".join(head)]
    for r in cand:
        text, why = get_text(r[3])
        base = [r[3], r[2], r[4], r[7], r[8][:110]]
        if text is None:
            outl.append("\t".join(base + ["N:" + why] + [""] * len(cats)))
            continue
        sents = re.split(r"(?<=[.;])\s+(?=[A-Z(])", text)
        cols = []
        for c, rx in cats.items():
            pat = re.compile(rx, re.I if c in ("slice",) else 0)
            hits = [s for s in sents if pat.search(s)]
            cols.append("%d | %s" % (len(hits), " || ".join(s[:260] for s in hits[:2])))
        outl.append("\t".join(base + ["Y"] + cols))
    open(out, "w").write("\n".join(outl) + "\n")
    print("wrote", out, len(outl) - 1)


main()
