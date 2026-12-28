"""Read additional public UCSC features on the unmodified cycle 111 index."""
from statecell import HERE, get, hashlib, json, np, gzip, zlib


def expand(cache, manifest, depth):
    fields = {v["name"]: v for v in json.loads((cache/"dataset.json").read_text())["metaFields"]}
    f = fields["gene_target"]
    tags = np.frombuffer(gzip.decompress((cache/"gene_target.gz").read_bytes()), f["arrType"].lower())
    keep = np.isin(tags, [i for i,(name,_) in enumerate(f["valCounts"])
                          if name in ("Wwox","Non_target","Safe_target")])
    assert keep.sum() == len(depth)
    index = json.loads((cache/"index.json").read_text())
    for line in (HERE/manifest).read_text().splitlines():
        digest, name = line.split()
        g = name[:-4]
        path = cache/name
        if not path.exists():
            get(cache, name, "exprMatrix.bin", index[g])
        compressed = path.read_bytes()
        if hashlib.sha256(compressed).hexdigest() != digest:
            raise ValueError(name)
        b = zlib.decompress(compressed)
        start = 2+int.from_bytes(b[:2],"little")
        assert b[2:start].decode() == g
        x = np.frombuffer(b,"<f4",offset=start)[keep].astype(float)
        val = np.expm1(x)*depth/10000
        assert val.min() >= 0 and np.abs(val-np.rint(val)).max() < 0.001
        yield g, np.rint(val).astype(np.int32)

