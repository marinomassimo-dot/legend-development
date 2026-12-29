"""Public UCSC data, byte ranges only. Use source hashes to reject updates."""
import sys,json,time,zlib,gzip,hashlib
import numpy as np
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'axonal_reserve_20261225'))
from fetch import get
from mosaic import animals
targets='Wwox Adora1 Slc4a8 Slc4a10 Slc4a4 Slc4a7 Slc4a3 Car7 Slc12a5 Kcnq2 Kcnq3 Kcnq5 Hcn1 Hcn2 Slc16a7 Mpc1 Ckb Slc6a8 Ckmt1 Snap25 Syt1 Nptx2 Slc29a1 Slc29a2 Adk Nt5e Slc9a1 Hcn4 Atp1a3'.split()
def download(d):
    d.mkdir(exist_ok=True,parents=True)
    ref=dict(reversed(t.split()) for t in (here.parent/'protection_activation_recovery/opposed.sha256').read_text().splitlines())
    if (here/'orthogonal.sha256').exists():
        ref.update(dict(reversed(t.split()) for t in (here/'orthogonal.sha256').read_text().splitlines()))
    def one(name,url,pair=None):
        for j in range(3):
            try:
                base=get(d,name,url,pair)
                break
            except (OSError,ValueError):
                if j==2:raise
                time.sleep(2**j)
        if name in ref:assert hashlib.sha256(base.read_bytes()).hexdigest()==ref[name],name
        return base
    ix=json.loads(one('index.json','exprMatrix.json').read_text())
    one('dataset.json','dataset.json')
    one('media-3.xlsx','https://pmc-oa-opendata.s3.amazonaws.com/PMC13108593.1/media-3.xlsx')
    for s in 'source batch gene_target numRNAUMIs predicted_group predicted_subclass region_level2 neuron_type'.split():
        one(s+'.gz','metaFields/'+s+'.bin.gz')
    for s in targets:
        one(s+'.bin','exprMatrix.bin',ix[s])
if __name__=='__main__': download(Path(sys.argv[1]))
