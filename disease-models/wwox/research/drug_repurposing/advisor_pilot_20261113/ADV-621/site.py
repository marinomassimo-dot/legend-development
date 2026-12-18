import json, sys, collections
job = sys.argv[1]
W = json.load(open(job + "/ref/targets.json"))["genes"]["WWOX"]
c = W.find("CATGGCAGCGCTGCGCTACG") + 17
rc = lambda s: s.translate(str.maketrans("ACGT", "TGCA"))[::-1]
L16, R16 = W[c-16:c], W[c:c+16]
L8, R8 = W[c-8:c], W[c:c+8]
for n in (40, 41, 42, 43, 44, 45):
    reads = []
    for s in open(f"{job}/out/site_{n}.txt").read().split():
        for r in (s, rc(s)):
            if L16 in r or R16 in r: reads.append(r); break
    seg = collections.Counter(); other = collections.Counter(); short = 0
    for r in reads:
        # sequence between the 8 nt left and 8 nt right of the cut, when both are present
        i = r.find(L8); j = r.find(R8, i + 8) if i >= 0 else -1
        if i >= 0 and j >= 0 and j - i - 8 < 30: seg[r[i+8:j] or "(none: reference)"] += 1; continue
        # otherwise say what the read does next to its exact 16-mer
        if L16 in r:
            tail = r[r.find(L16)+16:]
            if len(tail) >= 8: other["after left: " + tail[:14]] += 1
            else: short += 1
        else:
            head = r[:r.find(R16)]
            if len(head) >= 8: other["before right: " + head[-14:]] += 1
            else: short += 1
    spanning = sum(seg.values())
    print(f"SRR124535{n}: reads with a 16-mer {len(reads)}; with both 8-nt flanks {spanning}: {dict(seg.most_common(8))}; short overhang {short}")
    for k, v in other.most_common(10): print("     ", v, k)

# inserted-T length per library with short anchors (7 nt left, 5 nt right); added after the first listing
import re
print("inserted T length -> reads")
for n in (40, 41, 42, 43, 44, 45):
    tally = collections.Counter()
    for s in open(f"{job}/out/site_{n}.txt").read().split():
        for r in (s, rc(s)):
            m = re.search(W[c-8:c-1] + r"(T+)" + W[c:c+5], r)
            if m: tally[len(m.group(1)) - 1] += 1; break
    print(f"SRR124535{n}", dict(sorted(tally.items())))
# stop codon of each allele
B = "TCAG"; AA = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
code = {x+y+z: AA[16*i+4*j+k] for i, x in enumerate(B) for j, y in enumerate(B) for k, z in enumerate(B)}
atg = W.find("ATGGCAGCG")
for name, s in (("reference", W), ("+T", W[:c] + "T" + W[c:]), ("+TTTT", W[:c] + "TTTT" + W[c:])):
    p = "".join(code[s[i:i+3]] for i in range(atg, len(s) - 2, 3))
    print(name, "stop at codon", p.index("*") + 1)
