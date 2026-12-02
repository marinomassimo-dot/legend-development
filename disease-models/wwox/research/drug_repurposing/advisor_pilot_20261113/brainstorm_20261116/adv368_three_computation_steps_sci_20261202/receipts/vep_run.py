import json, subprocess, sys
D = "/home/desktop/.claude/jobs/e79ea6a5/tmp/"
hg = [l.strip() for l in open(D + "ctrl_list.txt") if l.strip()]
subprocess.run(["python3", "-I", D + "vep.py", D + "data/vep_all.json"] + hg)
d = json.load(open(D + "data/vep_all.json"))
print(len(d), "entries")
for e in d:
    tcs = [t for t in e.get("transcript_consequences", []) if "spliceai" in t]
    acc = e["input"].split(":")[0].split(".")[0]
    pick = [t for t in tcs if t["transcript_id"].startswith(acc)] or tcs
    if not pick:
        print(e["input"], "NO SPLICEAI", e.get("most_severe_consequence")); continue
    t = pick[0]; s = t["spliceai"]
    mx = max(s[k] for k in ("DS_AG", "DS_AL", "DS_DG", "DS_DL"))
    print(f"{e['input']:26} {e['seq_region_name']}:{e['start']} {e['allele_string']} aa={t.get('amino_acids')} p={t.get('protein_start')} ex={t.get('exon')} AG={s['DS_AG']} AL={s['DS_AL']} DG={s['DS_DG']} DL={s['DS_DL']} max={mx}")
