import json, urllib.request
D = "/home/desktop/.claude/jobs/e79ea6a5/tmp/"
d = json.load(open(D + "data/vep_all.json"))
rows = []
def get(track, chrom, s, e):
    url = f"https://api.genome.ucsc.edu/getData/track?genome=hg38;track={track};chrom={chrom};start={s};end={e}"
    req = urllib.request.Request(url, headers={"User-Agent": "generic-research-client/1.0"})
    try:
        j = json.loads(urllib.request.urlopen(req, timeout=40).read())
    except Exception as ex:
        return "ERR " + repr(ex)[:60]
    return j.get(track, j)
out = []
for e in d:
    chrom = "chr" + str(e["seq_region_name"]); pos = e["start"]
    ref, alt = e["allele_string"].split("/")
    ab = get("abSplice", chrom, pos - 1, pos)
    sv = get("spliceVarDb", chrom, pos - 1, pos)
    abv = None
    if isinstance(ab, list):
        m = [x for x in ab if x.get("name") == f"{ref}>{alt}"]
        abv = m[0]["spliceABscore"] if m else ("posonly:" + ",".join(x.get("name") for x in ab) if ab else None)
    else:
        abv = ab
    svv = None
    if isinstance(sv, list) and sv:
        svv = [{k: x.get(k) for k in ("name", "score", "reserved") if k in x} for x in sv]
        svv = str(svv)[:160]
    elif not isinstance(sv, list):
        svv = sv
    out.append({"input": e["input"], "pos": f"{chrom}:{pos}", "allele": e["allele_string"], "abSplice": abv, "spliceVarDb": svv})
    print(e["input"], f"{chrom}:{pos}", e["allele_string"], "| AbSplice:", abv, "| SpliceVarDB:", svv)
json.dump(out, open(D + "data/ucsc_extra.json", "w"), indent=1)
