import os, re, sys
base = "disease-models/wwox/research/drug_repurposing/continuous_compounds"
terms = {
 "Q230P": r"Q230P", "G137E": r"G137E", "c.410": r"c\.410", "nonsense": r"nonsense", "frameshift": r"frameshift",
 "stop/readthrough": r"premature stop|stop codon|read-through|readthrough", "P47T": r"P47T", "missense": r"missense",
 "GSE156243": r"GSE156243", "GSE158681": r"GSE158681", "GSE158682": r"GSE158682", "GSE158684": r"GSE158684", "GSE215425": r"GSE215425",
 "germline/global null": r"global null|global knockout|germline|Wwox-null|Wwox null|null mouse",
 "Obeid ECoG": r"Obeid", "patient fibroblast": r"patient fibroblast|disease fibroblast|fibroblast line",
}
dirs = sorted(d for d in os.listdir(base) if os.path.isdir(os.path.join(base, d)))
res = {t: set() for t in terms}
nfiles = 0
for d in dirs:
    for root, _, files in os.walk(os.path.join(base, d)):
        for f in files:
            if not f.endswith((".md", ".tsv", ".py", ".txt", ".json")):
                continue
            try:
                txt = open(os.path.join(root, f), errors="ignore").read()
            except Exception:
                continue
            nfiles += 1
            for t, p in terms.items():
                if re.search(p, txt):
                    res[t].add(d)
print("dossier dirs", len(dirs), "files read", nfiles)
for t, s in res.items():
    print(t, len(s), sorted(s) if len(s) <= 12 else "")
alld = set().union(res["GSE156243"], res["GSE158681"], res["GSE158682"], res["GSE158684"], res["GSE215425"])
print("any of five GSE:", len(alld), "none:", len(dirs) - len(alld))
