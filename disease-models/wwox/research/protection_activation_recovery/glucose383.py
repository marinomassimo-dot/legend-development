"""Public mouse mosaic, UCLA/UCSC browser. CACHE OUT. Uses same inputs/arms as 347.
The extra hashes pin the additional features. Do not equate transcript with uptake."""
import modifier347 as core
from pathlib import Path
import tempfile,hashlib,sys,json
PANEL='Slc2a4 Slc2a3 Slc2a1 Prkaa1 Prkaa2 Tbc1d1 Tbc1d4 Slc16a7 Mpc1 Mpc2 Gad2 Gad1 Slc32a1 Syt2 Syt1 Kcnb1 Kcnc1'.split()
def acquire(c):
    core.statecell.inputs(c)
    idx=json.loads((c/'index.json').read_text())
    lines=[]
    for gene in PANEL:
        assert gene in idx,gene
        name=gene+'.bin'
        core.statecell.get(c,name,'exprMatrix.bin',idx[gene])
        lines.append(hashlib.sha256((c/name).read_bytes()).hexdigest()+'  '+name+'\n')
    return ''.join(lines)
def fetch(c):
    assert acquire(c)==Path(__file__).with_suffix('.sha256').read_text()
    old=core.statecell.inputs
    try:
        core.statecell.inputs=lambda p:PANEL
        return core.statecell.load_arms(c)
    finally:core.statecell.inputs=old
if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:3])
    with tempfile.TemporaryDirectory() as folder:
        core.load=fetch
        core.summarize(cache,Path(folder))
        (out/'glucose383.tsv').write_bytes((Path(folder)/'modifier347.tsv').read_bytes())
