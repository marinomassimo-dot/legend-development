import json, sys, re, urllib.request, urllib.parse
D = "/home/desktop/.claude/jobs/e79ea6a5/tmp/"
UA = {"User-Agent": "generic-research-client/1.0"}
comp = str.maketrans("ACGT", "TGCA")
def rc(s): return s.translate(comp)[::-1]
def seq(chrom, s0, e):
    url = f"https://api.genome.ucsc.edu/getData/sequence?genome=hg38;chrom={chrom};start={s0};end={e}"
    j = json.loads(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read())
    return j["dna"].upper()
def bdgp(text, which):
    data = urllib.parse.urlencode({"organism": "human", "which": which, "reverse": "no", "min_donor": "0.01", "min_acc": "0.01", "text": text}).encode()
    r = urllib.request.urlopen(urllib.request.Request("https://www.fruitfly.org/cgi-bin/seq_tools/splice.pl", data=data, headers=UA), timeout=60)
    return r.read().decode("utf8", "replace")
if __name__ == "__main__":
    # test: COL4A5 c.2678G>C chrX:108621803 (1-based), strand +
    chrom, pos, ref, alt = "chrX", 108621803, "G", "C"
    w = seq(chrom, pos - 1 - 40, pos + 40)  # 0-based start, 81 nt, variant at index 40
    assert w[40] == ref, (w[40], ref)
    m = w[:40] + alt + w[41:]
    for name, s in (("WT", w), ("MUT", m)):
        out = bdgp(">" + name + "\n" + s, "acceptors")
        txt = re.sub(r"<[^>]+>", " ", out)
        print(name, s)
        print(txt[:1500])
