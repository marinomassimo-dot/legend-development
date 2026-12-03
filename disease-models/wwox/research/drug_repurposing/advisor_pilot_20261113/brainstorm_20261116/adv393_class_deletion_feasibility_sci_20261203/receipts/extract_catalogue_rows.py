"""ADV-393: extract the catalogue statements used in the result from the raw pages saved outside git.

Raw third-party pages are NOT copied into the repository; they sit in the job temp folder given as argv[1].
Run: python3 -I extract_catalogue_rows.py <raw_dir> > catalogue_extracts_20261203.tsv
Fetch times (UTC, 2026-12-03): MGI report and pages 19:27-19:35, IMSR reports 19:28-19:32, JAX pages 19:29-19:34, IMPC 19:2x.
"""
import csv, hashlib, html, json, os, re, sys

RAW = sys.argv[1]
out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
out.writerow(["id", "object", "field", "value_as_returned", "source", "raw_file_sha256_prefix"])

def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]

def text(path):
    t = open(path, encoding="utf8", errors="ignore").read()
    t = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(t))

def uni(x):
    try:
        x = x.encode().decode("unicode_escape", errors="ignore")
    except Exception:
        pass
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(x)))

n = 0
def row(obj, field, val, src, path):
    global n
    n += 1
    out.writerow([f"C{n:03d}", obj, field, val, src, sha(path)])

# 1. MGI phenotypic allele report, Wwox rows
p = os.path.join(RAW, "mgi", "phenoallele.rpt")
for line in open(p, encoding="utf8"):
    c = line.rstrip("\n").split("\t")
    if len(c) > 7 and c[6] == "MGI:1931237":
        row(c[1], "MGI_PhenotypicAllele.rpt row: id | name | type | attributes | PMID | synonym",
            " | ".join([c[0], c[2], c[3], c[4], c[5], c[10] if len(c) > 10 else ""]),
            "https://www.informatics.jax.org/downloads/reports/MGI_PhenotypicAllele.rpt", p)

# 2. MGI allele detail pages: IMSR counts, location
for a, nm in [("MGI_5499851", "Wwox<tm2Ria>"), ("MGI_4415791", "Wwox<tm1Mald>"), ("MGI_7377501", "Wwox<em2Gpt>")]:
    p = os.path.join(RAW, "mgi", a + ".html")
    s = text(p)
    m = re.search(r"Mouse Strains: (.{0,40}?) Cell Lines: (.{0,30}?) Carrying any Wwox Mutation: (.{0,50}?) References", s)
    row(nm, "MGI allele page IMSR block", m.group(0) if m else "NOT FOUND", f"https://www.informatics.jax.org/allele/{a.replace('_', ':')}", p)
    m = re.search(r"Genetic Position: .{0,60}", s)
    if m:
        row(nm, "MGI allele page location", m.group(0), f"https://www.informatics.jax.org/allele/{a.replace('_', ':')}", p)
    m = re.search(r"Mutation details :.{0,260}", s)
    if m:
        row(nm, "MGI allele page mutation details", m.group(0), f"https://www.informatics.jax.org/allele/{a.replace('_', ':')}", p)

# 3. IMSR report rows
p = os.path.join(RAW, "imsr", "wwox_states.tsv")
seen = set()
for r in csv.reader(open(p, encoding="utf8"), delimiter="\t"):
    if len(r) > 13 and r[8].startswith("Wwox<") and (r[1], r[4]) not in seen:
        seen.add((r[1], r[4]))
        row(r[1], "IMSR report.txt (gene-level query MGI:1931237, states archived/embryo/live/ovaries/sperm): strain | repository | state | allele",
            " | ".join([r[2], r[3], r[4], r[8]]), "https://www.findmice.org/report.txt?gaccid=MGI:1931237", p)
p = os.path.join(RAW, "imsr", "al_MGI_4415791.tsv")
for r in csv.reader(open(p, encoding="utf8"), delimiter="\t"):
    if len(r) > 13 and r[1] != "Strain ID":
        row(r[1], "IMSR report.txt (allele-level query MGI:4415791): strain | repository | state | url", " | ".join([r[2], r[3], r[4], r[13]]),
            "https://www.findmice.org/report.txt?gaccid=MGI:4415791", p)
        break
p = os.path.join(RAW, "imsr", "wwox_all.tsv")
for r in csv.reader(open(p, encoding="utf8"), delimiter="\t"):
    if len(r) > 13 and r[4] == "ES Cell" and ("KOMP" in r[2]) and r[1] != "Strain ID":
        row(r[1], "IMSR report.txt ES-cell state: line | repository | state", " | ".join([r[2], r[3], r[4]]),
            "https://www.findmice.org/report.txt?gaccid=MGI:1931237 (states incl. ES Cell)", p)

# 4. IMSR rows for drivers
for a, nm in [("MGI_2176055", "Syn1-Cre"), ("MGI_2684610", "Emx1-Cre"), ("MGI_4418713", "Gad2-IRES-Cre"), ("MGI_3590684", "Pvalb-Cre"),
              ("MGI_4838416", "Sst-IRES-Cre"), ("MGI_5141270", "Vgat-ires-Cre"), ("MGI_2177650", "Camk2a-Cre T29-1"), ("MGI_3773076", "Nkx2.1-Cre")]:
    p = os.path.join(RAW, "imsr", "cre_" + a + ".tsv")
    seen = set()
    for r in csv.reader(open(p, encoding="utf8"), delimiter="\t"):
        if len(r) > 13 and r[1] != "Strain ID" and (r[1], r[4]) not in seen:
            seen.add((r[1], r[4]))
            row(nm, "IMSR report.txt allele-level: strain | repository | state", " | ".join([r[2], r[3], r[4]]),
                f"https://www.findmice.org/report.txt?gaccid={a.replace('_', ':')}", p)

# 5. MGI driver locations
for a, nm in [("MGI_2176055", "Syn1-Cre"), ("MGI_2684610", "Emx1-Cre"), ("MGI_4418713", "Gad2-IRES-Cre"), ("MGI_3590684", "Pvalb-Cre"),
              ("MGI_4838416", "Sst-IRES-Cre"), ("MGI_5141270", "Vgat-ires-Cre"), ("MGI_2177650", "Camk2a-Cre T29-1"), ("MGI_3773076", "Nkx2.1-Cre")]:
    p = os.path.join(RAW, "mgi", "c_" + a + ".html")
    s = text(p)
    m = re.search(r"Location: .{0,150}?(Alliance|Transgene origin)", s)
    row(nm, "MGI allele page location", m.group(0)[:200] if m else "NOT FOUND", f"https://www.informatics.jax.org/allele/{a.replace('_', ':')}", p)
p = os.path.join(RAW, "mgi", "rosa.html")
m = re.search(r"Genetic Map Chromosome \d+, [\d.]+ cM", text(p))
row("Gt(ROSA)26Sor", "MGI marker page genetic map", m.group(0) if m else "NOT FOUND", "https://www.informatics.jax.org/marker/MGI:104735", p)

# 6. JAX pages
def jax(stock):
    p = os.path.join(RAW, "jax", f"s{stock}.html")
    t = open(p, encoding="utf8", errors="ignore").read()
    ti = re.search(r"<title[^>]*>([^<]*)</title>", t)
    sn = re.search(r'"strainName":"([^"]*)"', t)
    av = re.search(r'"availabilityLabel":"([^"]*)","availabilityTagLine":"([^"]*)","availabilityHoverText":(null|"[^"]*"),"availabilitySummaryText":"([^"]*)"', t)
    po = re.findall(r'"productDropdownLabel":"([^"]*)"', t)
    return p, t, (ti.group(1) if ti else ""), (uni(sn.group(1)) if sn else ""), av, po

for stock, nm in [("028057", "JAX 028057 Wwox flox"), ("003966", "JAX 003966 Syn1-Cre"), ("005628", "JAX 005628 Emx1-Cre"), ("010802", "JAX 010802 Gad2-IRES-Cre"),
                  ("017320", "JAX 017320 Pvalb-Cre"), ("013044", "JAX 013044 Sst-IRES-Cre"), ("016962", "JAX 016962 Vgat-ires-Cre"),
                  ("028862", "JAX 028862 Vgat-ires-Cre (C57BL/6J)"), ("005359", "JAX 005359 Camk2a-Cre T29-1"), ("008661", "JAX 008661 Nkx2.1-Cre"),
                  ("007914", "JAX 007914 Ai14"), ("007909", "JAX 007909 Ai9"), ("007677", "JAX 007677 G42"), ("027395", "JAX 027395 Pvalb-tdTomato"),
                  ("003718", "JAX 003718 GIN"), ("007576", "JAX 007576 mT/mG")]:
    p, t, ti, sn, av, po = jax(stock)
    src = f"https://www.jax.org/strain/{stock}"
    row(nm, "page title | strain name", f"{html.unescape(ti)} | {sn}", src, p)
    if av:
        row(nm, "availability label | tagline | hover | summary", " | ".join([uni(av.group(1)), uni(av.group(2)), uni(av.group(3)), uni(av.group(4))]), src, p)
    row(nm, "product options", "; ".join(po[:6]), src, p)

# JAX description sentences (exact, from the page's embedded JSON)
keys = {
    "028057": [r"homozygous for the floxed allele are viable and fertile[^.]*\.", r"EIIA-Cre; Stock No\. 003724[^.]*\.[^.]*\.", r"phenotype of these C57BL/6-congenic Wwox flox mice could vary[^.]*\.",
               r"Typically, eight or more animals are produced\.[^.]*\.", r"Heterozygous or Wildtype for Wwox", r"2 carriers minimum", r"Typically mice are recovered in 12-16 weeks\."],
    "005628": [r"Recombination occurs in approximately 88% of the neurons[^.]*\.", r"expressed in a subset of male germline cells\.", r"Not available for ordering yet[^.]*\."],
    "010802": [r"Gad2 expression from the Gad2-IRES-Cre allele has not been evaluated\.", r"did not examine cre expression in tissues other than brain\."],
    "017320": [r"Recombination occurs in more than 90% of neurons that express parvalbumin[^.]*\.", r"use of male PV-Cre mice may result in unwanted germline recombination[^.]*\."],
    "013044": [r"significantly diminished endogenous Sst expression[^.]*\."],
    "016962": [r"Typically mice are recovered in 12-16 weeks\."],
    "005359": [r"Cre recombinase expression in the forebrain, predominantly in the CA1 pyramidal cell layer in the hippocampus during the third to fourth postnatal week\."],
    "008661": [r"first detectable Cre recombinase expression in double mutant offspring is observed on embryonic day \(E\)10\.5 in the basal telencephalon\."],
    "003966": [r"transgene expression is active in the male germline[^.]*\.", r"Female germline expression may also be observed\."],
}
for stock, pats in keys.items():
    p, t, *_ = jax(stock)
    big = uni(t)
    for pat in pats:
        m = re.search(pat, big)
        row(f"JAX {stock}", "page sentence (regex hit)", m.group(0)[:330] if m else "NOT FOUND: " + pat, f"https://www.jax.org/strain/{stock}", p)

# 7. IMPC gene record
p = os.path.join(RAW, "impc", "wwox_gene.json")
d = json.load(open(p))["response"]["docs"][0]
for k in ["marker_symbol", "mgi_accession_id", "chr_name", "es_cell_production_status", "null_allele_production_status", "assignment_status", "phenotyping_data_available"]:
    row("IMPC gene Wwox", k, str(d.get(k)), "https://www.ebi.ac.uk/mi/impc/solr/gene/select?q=marker_symbol:Wwox", p)
print(f"# rows: {n}", file=sys.stderr)
