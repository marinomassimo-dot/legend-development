#!/usr/bin/env python3
"""ADV-364 held-corpus scan by topic words (Three checks, clause 5): which of the report's compounds and
claims are already named in tracked LEGEND text. Text files only (md, tsv, txt, json, py), tracked tree of this
worktree, excluding the ADV-364 package itself. Prints per term: number of files, and up to 6 example paths
with the first matching line trimmed to 160 chars. Dose-like numbers in matching lines are not printed
(lines are cut at the match context and digits followed by mg/ug/uM/nM are masked)."""
import os, re, sys, json
root = sys.argv[1]
skip_dirs = {'.git', 'node_modules'}
exts = ('.md', '.tsv', '.txt', '.json', '.py', '.csv')
terms = {
 'tideglusib': r'tideglusib|AMO-02', 'TDZD-8': r'TDZD-?8', 'L803': r'L803|L807mts', 'SB216763': r'SB-?216763',
 'indirubin/BIO': r'indirubin|6-BIO|BIO-acetoxime', 'elraglusib': r'elraglusib|9-ING-41', 'LY2090314': r'LY2090314',
 'CHIR99021': r'CHIR-?99021', 'AR-A014418': r'AR-?A014418', 'TCS2002': r'TCS2002', 'SP600125/JNK inh': r'SP600125|JNK inhibitor',
 'PD98059/MEK inh': r'PD-?98059|MEK inhibitor', 'PBMC GSK3': r'PBMC.{0,80}GSK|GSK.{0,80}PBMC',
 'AAV9 WWOX': r'AAV9', 'isoorientin': r'isoorientin', 'cannabidiol': r'cannabidiol|Epidiolex', 'valproate': r'valpro',
 'metformin': r'metformin', 'lithium': r'lithium', 'band/normalisation': r'normalis(?:ation|ing) band|therapeutic band',
 'GSK3 OE/KO 6 Hz (Aourz)': r'35253420|Aourz', 'TDZD-8 kainate 25453207': r'25453207', 'Engel 30237424': r'30237424',
 'Azim Butt 21319221': r'21319221', 'Sze 15126504': r'15126504', 'Wang 22193544': r'22193544', 'Cheng 32000863': r'32000863',
 'DM1 tideglusib 32942085': r'32942085', 'CBD+KD 42102520': r'42102520', 'lithium NDI GSK3 collecting duct': r'collecting.duct.{0,120}GSK|GSK.{0,120}collecting.duct',
}
cre = {k: re.compile(v, re.I) for k, v in terms.items()}
hits = {k: [] for k in terms}
mask = re.compile(r'\b\d+(?:\.\d+)?\s?(?:mg/kg|mg|ug|µg|mM|uM|µM|nM|mmol/l|mmol/L|mEq/L)\b', re.I)
for d, ds, fs in os.walk(root):
    ds[:] = [x for x in ds if x not in skip_dirs]
    if 'adv364_gsk3b' in d:
        continue
    for f in fs:
        if not f.endswith(exts):
            continue
        p = os.path.join(d, f)
        try:
            if os.path.getsize(p) > 3_000_000:
                continue
            txt = open(p, encoding='utf-8', errors='ignore').read()
        except Exception:
            continue
        for k, rx in cre.items():
            m = rx.search(txt)
            if m:
                s = max(0, m.start() - 60); e = min(len(txt), m.end() + 100)
                ctx = mask.sub('[masked]', txt[s:e].replace('\n', ' '))[:160]
                hits[k].append((os.path.relpath(p, root), ctx))
out = {}
for k, v in hits.items():
    out[k] = {'files': len(v), 'examples': v[:6]}
    print(f"== {k}: {len(v)} files")
    for p, c in v[:6]:
        print(f"   {p} :: {c}")
json.dump(out, open(sys.argv[2], 'w'), indent=1)
