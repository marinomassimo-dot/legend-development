"""Public UCSC mosaic. Same selections and marginal counts as 347 for additional features."""
from pathlib import Path
import modifier347 as core
import numpy as np
import hashlib,sys,json
import tempfile


def load(cache):
    # Reuse the full earlier validation and the same three arms for new features.
    base=original(cache)
    def extra(root):
        genes=[]
        idx=json.loads((root/'index.json').read_text())
        for line in Path(__file__).with_name('extra359.sha256').read_text().splitlines():
            h,name=line.split()
            p=root/name
            genes.append(name[:-4])
            if not p.exists():
                core.statecell.get(root,name,'exprMatrix.bin',idx[name[:-4]])
            assert hashlib.sha256(p.read_bytes()).hexdigest()==h,name
        return genes
    old=core.statecell.inputs
    try:
        core.statecell.inputs=extra
        ext=core.statecell.load_arms(cache)
    finally:
        core.statecell.inputs=old
    for i in range(len(base)):
        if i not in (0,4):assert np.array_equal(base[i],ext[i])
    return (base[0]+ext[0],*base[1:4],np.column_stack((base[4],ext[4])),*base[5:])


original=core.load
if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:3])
    with tempfile.TemporaryDirectory() as folder:
        core.load=load
        core.summarize(cache,Path(folder))
        (out/'arms359.tsv').write_bytes((Path(folder)/'modifier347.tsv').read_bytes())
