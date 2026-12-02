import json, csv
D = "/home/desktop/.claude/jobs/e79ea6a5/tmp/"
vep = {e["input"]: e for e in json.load(open(D + "data/vep_all.json"))}
bd = {r["input"]: r for r in json.load(open(D + "data/bdgp_scores.json"))}
ab = {r["input"]: r for r in json.load(open(D + "data/ucsc_extra.json"))}
# (input, class, side, outcome(A=aberrant,N=not aberrant), source, PMID, note)
S1 = ("Alport COL4A5 last-nucleotide set, minigene (+3 in vivo)", "35005319")
S2 = ("Alport COL4A5 first-nucleotide set, minigene", "38400605")
C = [
 ("NM_000495.5:c.1165G>A","donor_last","A",S1),("NM_000495.5:c.1423G>A","donor_last","A",S1),
 ("NM_000495.5:c.1948G>T","donor_last","A",S1),("NM_000495.5:c.1948G>A","donor_last","A",S1),
 ("NM_000495.5:c.2244G>T","donor_last","A",S1),("NM_000495.5:c.2509G>A","donor_last","A",S1),
 ("NM_000495.5:c.2677G>C","donor_last","A",S1),("NM_000495.5:c.2677G>A","donor_last","A",S1),
 ("NM_000495.5:c.2767G>C","donor_last","A",S1),("NM_000495.5:c.3373G>A","donor_last","A",S1),
 ("NM_000495.5:c.3790G>A","donor_last","A",S1),("NM_000495.5:c.3924G>C","donor_last","A",S1),
 ("NM_000495.5:c.3997G>A","donor_last","A",S1),("NM_000495.5:c.4069G>C","donor_last","A",S1),
 ("NM_000495.5:c.4069G>A","donor_last","A",S1),("NM_000495.5:c.4688G>A","donor_last","A",S1),
 ("NM_000495.5:c.4976G>A","donor_last","A",S1),
 ("NM_000495.5:c.891A>T","donor_last","N",S1),("NM_000495.5:c.3106G>A","donor_last","N",S1),("NM_000495.5:c.4297G>A","donor_last","N",S1),
 ("NM_000495.5:c.2678G>C","acc_first","A",S2),("NM_000495.5:c.2918G>A","acc_first","A",S2),
 ("NM_000495.5:c.3017G>T","acc_first","N",S2),("NM_000495.5:c.3107G>T","acc_first","N",S2),
 ("NM_000693.4:c.666G>A","donor_last","A",("ALDH1A3 patient fibroblast RT-PCR","24568872")),
 ("NM_000275.3:c.2139G>A","donor_last","A",("OCA2 hybrid minigene","24361966")),
]
rows = []
for inp, cls, out, src in C:
    v = vep[inp]; t = [x for x in v["transcript_consequences"] if x["transcript_id"].startswith(inp.split(".")[0]) and "spliceai" in x][0]["spliceai"]
    mx = max(t[k] for k in ("DS_AG", "DS_AL", "DS_DG", "DS_DL"))
    b = bd[inp]
    a = ab[inp]["abSplice"]
    rows.append(dict(variant=inp, cls=cls, outcome=out, source=src[0], pmid=src[1], pos=f"{v['seq_region_name']}:{v['start']}",
                     spliceai_max=mx, bdgp_wt=b["wt"], bdgp_mut=b["mut"], abSplice=a))
# targets
T = [("NM_016373.4:c.410G>A","target","acc_first"),("NM_016373.4:c.516+1G>A","held_analogue","donor_intron1"),("NM_016373.4:c.953C>T","held_negative_S318L","deep_exonic")]
for inp, cls, side in T:
    v = vep[inp]; t = [x for x in v["transcript_consequences"] if x["transcript_id"].startswith(inp.split(".")[0]) and "spliceai" in x][0]["spliceai"]
    mx = max(t[k] for k in ("DS_AG", "DS_AL", "DS_DG", "DS_DL"))
    b = bd.get(inp, {"wt": None, "mut": None})
    rows.append(dict(variant=inp, cls=cls, outcome="NOT MEASURED" if cls == "target" else ("exon 5 loss (blood RNA, abstract-level, PMID 38407561)" if "516" in inp else "no anomaly (leukocyte RT-PCR, PMID 30356099)"),
                     source="held", pmid="", pos=f"{v['seq_region_name']}:{v['start']}", spliceai_max=mx, bdgp_wt=b["wt"], bdgp_mut=b["mut"], abSplice=ab[inp]["abSplice"]))
with open(D + "data/control_table.tsv", "w") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter="\t"); w.writeheader(); w.writerows(rows)
ctrl = [r for r in rows if r["outcome"] in ("A", "N")]
def stats(sel, label):
    A = [r for r in ctrl if sel(r) and r["outcome"] == "A"]; N = [r for r in ctrl if sel(r) and r["outcome"] == "N"]
    print(f"--- {label}: aberrant n={len(A)}, not aberrant n={len(N)}")
    for thr in (0.2, 0.5):
        sa = sum(r["spliceai_max"] >= thr for r in A); sn = sum(r["spliceai_max"] >= thr for r in N)
        print(f"  SpliceAI max >= {thr}: aberrant {sa}/{len(A)}, not aberrant {sn}/{len(N)}")
    lo = [r for r in ctrl if sel(r) and r["spliceai_max"] < 0.2]
    print("  SpliceAI max < 0.2: n=%d, of which aberrant %d, not aberrant %d" % (len(lo), sum(r["outcome"] == "A" for r in lo), sum(r["outcome"] == "N" for r in lo)))
    for thr in (0.5,):
        sa = sum(r["bdgp_mut"] < thr for r in A); sn = sum(r["bdgp_mut"] < thr for r in N)
        print(f"  BDGP mut < {thr}: aberrant {sa}/{len(A)}, not aberrant {sn}/{len(N)}")
    fa = [1 - r["bdgp_mut"] / r["bdgp_wt"] for r in A]; fn = [1 - r["bdgp_mut"] / r["bdgp_wt"] for r in N]
    print("  BDGP relative drop aberrant:", [round(x, 2) for x in fa]); print("  BDGP relative drop not aberrant:", [round(x, 2) for x in fn])
    print("  BDGP mut aberrant:", sorted(r["bdgp_mut"] for r in A)); print("  BDGP mut not aberrant:", sorted(r["bdgp_mut"] for r in N))
stats(lambda r: True, "all controls")
stats(lambda r: r["cls"] == "acc_first", "acceptor first base")
stats(lambda r: r["cls"] == "donor_last", "donor last base")
for r in rows[-3:]:
    print(r)
