import json, sys, urllib.request
# usage: vep.py out.json HGVS...
out = sys.argv[1]
hg = sys.argv[2:]
body = json.dumps({"hgvs_notations": hg, "SpliceAI": 1, "refseq": 1}).encode()
req = urllib.request.Request("https://rest.ensembl.org/vep/human/hgvs", data=body,
    headers={"Content-Type": "application/json", "Accept": "application/json", "User-Agent": "generic-research-client/1.0"})
try:
    r = urllib.request.urlopen(req, timeout=120)
    data = r.read()
    open(out, "wb").write(data)
    print("HTTP", r.status, len(data))
except Exception as e:
    print("ERR", repr(e), getattr(e, "read", lambda: b"")()[:300])
