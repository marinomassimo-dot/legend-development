#!/usr/bin/env python3 -I
"""ADV-409 route R5 (post hoc, PubMed connector full text saved to a JSON file): list the articles in the file and print
keyword-in-context windows for one article (selected by index) around pre-onset terms and extra regex.
Usage: ft_kwic.py <json_file> <index> [extra_regex] [window] [max_windows]"""
import json, re, sys
d = json.load(open(sys.argv[1]))["articles"]
i = int(sys.argv[2])
if i < 0:
    for k, a in enumerate(d):
        print(k, a.get("pmc_id") or a.get("pmcid") or a.get("identifiers"), len(json.dumps(a)), list(a.keys())[:8])
    sys.exit()
a = d[i]
txt = json.dumps(a.get("full_text", a), ensure_ascii=False)
txt = re.sub(r"\\n|\\t", " ", txt); txt = re.sub(r"<[^>]+>", " ", txt); txt = re.sub(r"\s+", " ", txt)
extra = sys.argv[3] if len(sys.argv) > 3 else ""
win = int(sys.argv[4]) if len(sys.argv) > 4 else 280
mx = int(sys.argv[5]) if len(sys.argv) > 5 else 12
pat = r"pre-?seizure|presymptomatic|pre-?symptomatic|pre-?epilep|before (the )?(first |onset|seizure|spontaneous)|prior to (the )?(first |onset|seizure|spontaneous)|pre-?onset|seizure onset|onset of (spontaneous )?seizures|first seizure|blind"
if extra: pat += "|" + extra
last = -10**9; n = 0
for m in re.finditer(pat, txt, re.I):
    if m.start() - last < win: continue
    last = m.start(); n += 1
    print(f"[{m.start()}] ..." + txt[max(0, m.start() - win):m.end() + win] + "...\n")
    if n >= mx: break
print("chars", len(txt), "windows", n, "blind-mentions", len(re.findall("blind", txt, re.I)))
