"""ADV-548: fetch a PMC full text (Europe PMC XML, body required) into the job tmp folder and print context windows for regex patterns.
usage: pmc_grep.py <PMCID|PMID|DOI> <regex> [<regex> ...]    (prints BODY yes/NO first; a record with no body is abstract-only)"""
import sys, re, json, urllib.request, urllib.parse, html
from pathlib import Path
SRC = Path("/home/desktop/.claude/jobs/d0a774e4/tmp/src")
SRC.mkdir(parents=True, exist_ok=True)
q = sys.argv[1]


def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "legend-reader"}), timeout=60).read().decode("utf-8", "replace")


if not q.upper().startswith("PMC"):
    key = ("EXT_ID:" + q + " AND SRC:MED") if q.isdigit() else "DOI:" + q
    r = json.loads(get("https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=" + urllib.parse.quote(key) + "&format=json&resultType=lite"))["resultList"]["result"]
    print("RESOLVED", [(x.get("pmid"), x.get("pmcid"), x.get("doi"), x.get("title", "")[:60]) for x in r])
    q = r[0].get("pmcid") or ""
    if not q:
        sys.exit("no PMC id: abstract-only")
f = SRC / (q + ".xml")
if not f.exists():
    try:
        f.write_text(get("https://www.ebi.ac.uk/europepmc/webservices/rest/%s/fullTextXML" % q), encoding="utf-8")
    except Exception as e:
        print("europepmc xml failed (%s); trying NCBI efetch pmc" % e)
        f.write_text(get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&rettype=xml&id=" + q[3:]), encoding="utf-8")
x = f.read_text(encoding="utf-8")
body = re.search(r"<body>(.*)</body>", x, re.S)
txt = re.sub(r"<[^>]+>", " ", x)
txt = html.unescape(re.sub(r"\s+", " ", txt))
print("PMC", q, "xml bytes", len(x), "BODY", "yes" if body else "NO", "plain chars", len(txt))
for pat in sys.argv[2:]:
    ms = list(re.finditer(pat, txt, re.I))
    print("== /%s/ hits %d" % (pat, len(ms)))
    for m in ms[:4]:
        print("   ...", txt[max(0, m.start() - 220): m.end() + 260], "...")
