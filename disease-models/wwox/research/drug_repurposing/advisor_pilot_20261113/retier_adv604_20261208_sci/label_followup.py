#!/usr/bin/env python3
"""ADV-604: second pass for labels in the older format (no numbered warning subsections).

Same public openFDA endpoint and same rule as label_check.py: a sentence that carries a unit of
amount or exposure is dropped before it is printed.

Usage: python3 -I label_followup.py <out.txt>
"""
import json
import re
import sys
import urllib.parse
import urllib.request

UNIT = re.compile(r"\d\s*(mg|mcg|µg|μg|g/|ml|mL|ng|mmol)\b|mg/kg|per kg|AUC|Cmax")


def get(search, limit=60):
    url = "https://api.fda.gov/drug/label.json?" + urllib.parse.urlencode({"search": search, "limit": limit})
    req = urllib.request.Request(url, headers={"User-Agent": "label-check"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)["results"]


def sentences(r, *keys):
    text = " ".join(x for k in keys for x in r.get(k, []))
    return [s.strip() for s in re.split(r"(?<=\.)\s+(?=[A-Z])", text) if s.strip() and not UNIT.search(s)]


def show(out, title, items, pattern, limit=300):
    out.write(f"== {title}\n")
    hits = [s for s in items if re.search(pattern, s, re.I) and len(s) < limit]
    for s in dict.fromkeys(hits[:12]):
        out.write(f" - {s}\n")


def stamp(r):
    return f"{r.get('openfda', {}).get('application_number', ['-'])[0]} effective {r.get('effective_time')}"


with open(sys.argv[1], "w") as out:
    r = get('openfda.application_number:"NDA012380"')[0]
    show(out, "ethosuximide warnings " + stamp(r), sentences(r, "warnings"),
         r"blood|lupus|Stevens|dermatolog|liver|renal|suicid|Drug Reaction")
    r = get('openfda.application_number:"ANDA077634"')[0]
    show(out, "zonisamide warnings " + stamp(r), sentences(r, "warnings_and_cautions", "warnings"),
         r"oligohidrosis|metabolic acidosis|Stevens|fatalit|hyperthermia", 240)
    r = [x for x in get('openfda.substance_name:"amantadine"')
         if "influenza" in " ".join(x.get("indications_and_usage", [])).lower()][0]
    show(out, "amantadine immediate release " + stamp(r), sentences(r, "indications_and_usage", "pediatric_use"),
         r"pediatric|children|years of age")
    rs = [x for x in get('openfda.substance_name:"dextromethorphan"')
          if len(x.get("openfda", {}).get("substance_name", [])) == 1]
    txt = " ".join(v for x in rs[:15] for k in ("dosage_and_administration", "warnings", "do_not_use")
                   for v in x.get(k, []))
    found = sorted(set(re.findall(r"child(?:ren)?\s+under\s+\d+(?:\s+years)?[^.;:]{0,25}", txt, re.I)))
    out.write("== dextromethorphan over-the-counter age statements (age words only)\n - " + " | ".join(found[:6]) + "\n")
    r = get('openfda.application_number:"ANDA077147"')[0]
    show(out, "clonazepam " + stamp(r), sentences(r, "indications_and_usage", "pediatric_use"),
         r"Lennox|seizure disorder|long-term|development")
print("written")
