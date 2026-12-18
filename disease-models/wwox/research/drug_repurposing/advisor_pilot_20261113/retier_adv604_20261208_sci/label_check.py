#!/usr/bin/env python3
"""ADV-604: safety headings from current US labelling, with no amount of any kind kept.

Queries the public openFDA drug-label endpoint (generic drug name only; no personal data) and keeps,
per compound: whether a boxed warning exists and its first words (the title), the numbered
subsection titles of Warnings and Precautions, and sentences of the indications / pediatric-use
sections that name an age. Every sentence carrying a unit of amount or exposure is dropped before
anything is written, so no dose, regimen or concentration can reach the output.

Usage: python3 -I label_check.py <out.tsv>
"""
import json
import re
import sys
import time
import urllib.parse
import urllib.request

NAMES = ["ethosuximide", "memantine", "amantadine", "dextromethorphan", "clemastine", "topiramate",
         "lacosamide", "levetiracetam", "cannabidiol", "brivaracetam", "oxcarbazepine", "rufinamide",
         "zonisamide", "pyridoxine", "clobazam", "clonazepam", "lamotrigine"]
UNIT = re.compile(r"\d\s*(mg|mcg|µg|μg|g/|ml|mL|ng|%\s*w|mmol|µmol|μmol|mg/kg)\b|mg/kg|per kg|AUC|Cmax")


def get(search):
    url = "https://api.fda.gov/drug/label.json?" + urllib.parse.urlencode({"search": search, "limit": 25})
    req = urllib.request.Request(url, headers={"User-Agent": "label-check"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r).get("results", [])
    except urllib.error.HTTPError as e:
        return [] if e.code == 404 else (_ for _ in ()).throw(e)


def pick(results, name):
    """Prefer a single-ingredient reference (NDA/BLA) label, then the richest generic one."""
    single = [r for r in results
              if [s.lower() for s in r.get("openfda", {}).get("substance_name", [])][:2]
              and len(r["openfda"]["substance_name"]) == 1
              and name in r["openfda"]["substance_name"][0].lower()]

    def rank(r):
        app = (r.get("openfda", {}).get("application_number") or [""])[0]
        sections = sum(k in r for k in ("boxed_warning", "warnings_and_cautions", "warnings",
                                        "pediatric_use", "indications_and_usage"))
        return (app.startswith(("NDA", "BLA")), "warnings_and_cautions" in r, sections,
                r.get("effective_time", ""))
    return max(single, key=rank) if single else None


def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.;])\s+(?=[A-Z0-9•(])", " ".join(text))]


def ages(text):
    keep = []
    for s in sentences(text):
        if UNIT.search(s) or len(s) > 330:
            continue
        if re.search(r"(years?|months?) of age|aged? \d|\d+ (years?|months?)\b|not been established|"
                     r"pediatric patients", s):
            keep.append(s)
    return " / ".join(dict.fromkeys(keep))[:700]


def headings(text):
    """First seven words of each numbered subsection 5.x (title plus the start of its first sentence)."""
    joined = " ".join(text)
    out = {}
    # not "(5.2)" and not "( 5.2 )": those are cross-references, not subsection starts
    parts = re.split(r"(?<!\()(?<!\( )(?<![\d.,])\b5\.(\d{1,2})\s+(?=[A-Z])", " " + joined)
    for num, chunk in zip(parts[1::2], parts[2::2]):
        head = " ".join(chunk.split()[:7])
        if not UNIT.search(head) and not re.search(r"\d\s*mg", head):
            out.setdefault(int(num), head)
    return " | ".join(out[k] for k in sorted(out))[:1500]


print_rows = []
for name in NAMES:
    results = get(f'openfda.substance_name:"{name}"')
    r = pick(results, name)
    time.sleep(0.5)
    if r is None:
        print_rows.append([name, "NO SINGLE-INGREDIENT LABEL RETURNED", "", "", "", "", "", ""])
        continue
    boxed = " ".join(r.get("boxed_warning", []))
    boxed_title = re.split(r"(?<=[a-z\)])\s+(?=[A-Z][a-z]+\s)|\.\s", boxed)[0][:200] if boxed else ""
    app = (r["openfda"].get("application_number") or ["unapproved/monograph"])[0]
    warn = r.get("warnings_and_cautions") or r.get("warnings") or []
    print_rows.append([
        name, app, r.get("effective_time", ""), r.get("set_id", ""),
        boxed_title if boxed else "none in this label",
        headings(warn),
        ages(r.get("indications_and_usage", [])),
        ages(r.get("pediatric_use", [])),
    ])

with open(sys.argv[1], "w") as fh:
    fh.write("compound\tapplication\teffective_time\tset_id\tboxed_warning_title\t"
             "warning_subsections\tindication_age_sentences\tpediatric_use_sentences\n")
    for row in print_rows:
        fh.write("\t".join(c.replace("\t", " ").replace("\n", " ") for c in row) + "\n")
print("rows", len(print_rows))
