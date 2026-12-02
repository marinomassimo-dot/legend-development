import re
import sys
import urllib.request

OUT = sys.argv[1]
ACC = {
    "WWOX": "Q9NZC7", "WBP2": "Q6ICG7", "ERBB4": "Q15303", "TP73": "O15350", "WBP1": "Q96G27",
    "DVL2": "O14641", "JUN": "P05412", "EZR": "P15311", "RUNX2": "Q13950", "SMAD3": "P84022",
    "SMAD4": "Q13485", "HYAL2": "Q12891", "ITCH": "Q96J02", "TP53": "P04637", "GSK3B": "P49841",
    "MAPK8": "P45983", "TMEM207": "Q6UWW9", "NFKBIA": "P25963",
}
lines = []
seqs = {}
for g, a in ACC.items():
    url = f"https://rest.uniprot.org/uniprotkb/{a}.fasta"
    req = urllib.request.Request(url, headers={"User-Agent": "legend-research-client/1.0"})
    try:
        txt = urllib.request.urlopen(req, timeout=40).read().decode()
    except Exception as e:  # a failure is a result
        lines.append(f"{g}\t{a}\tFETCH_FAILED\t{e}")
        continue
    head, *body = txt.strip().split("\n")
    seq = "".join(body)
    seqs[g] = seq
    lines.append(f"{g}\t{a}\t{len(seq)}\t{head[:110]}")
lines.append("")
w = seqs.get("WWOX", "")
if w:
    lines.append("WWOX residues: Y33=%s G137=%s Q230=%s Y287=%s" % (w[32], w[136], w[229], w[286]))
    lines.append("GxxxGxG matches (1-based start): " + str([m.start() + 1 for m in re.finditer(r"(?=G...G.G)", w)]))
    lines.append("window 125-145: " + w[124:145])
    lines.append("window 224-236: " + w[223:236])
    lines.append("window 28-40: " + w[27:40])
for g, s in seqs.items():
    if g == "WWOX":
        continue
    can = [m.start() + 1 for m in re.finditer(r"(?=PP.Y)", s)]
    deg = [m.start() + 1 for m in re.finditer(r"(?=[LP]P.Y)", s)]
    lines.append(f"PPxY {g}: canonical {can} ; [LP]Px Y degenerate-or-canonical {deg}")
open(OUT, "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
