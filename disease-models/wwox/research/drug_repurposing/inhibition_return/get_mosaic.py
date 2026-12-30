"""Small public UCSC browser extracts, Wwox and two control assignments selected downstream."""
from pathlib import Path
import argparse
import sys,json,hashlib,time

# Documentation checks can request help after a positional argument.
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("cache", type=Path, help="directory for cached files")
parser.add_argument("--synaptic", action="store_true", help="include the optional synaptic panel")
args = parser.parse_args()

P=Path(__file__).parent.resolve()
sys.path.insert(0,str(P.parents[1]/'axonal_reserve_20261225'))
from fetch import get
cache=args.cache
cache.mkdir(exist_ok=True,parents=True)
genes="""Wwox Syt2 Syt1 Kcnc1 Kcnc2 Cplx1 Unc13a Cacna1a Rims1 Rims2 Bsn Pclo Syp Sv2a Vamp2 Syn1 Scn1a Scn8a Scn1b Ank3
Slc12a5 Slc4a10 Slc4a8 Slc12a2 Gabra1 Gabrb2 Gabrg2 Gphn Kcnj3 Kcnj6 Adora1 Gad1 Gad2 Slc32a1 Pvalb Tac1
Cntn1 Cntnap1 Nfasc Sptbn4 Atp1a3 Atp1b1 Ckb Ckmt1 Slc6a8 Slc16a7 Mpc1 Mpc2 Map2 Rbfox3 Tubb3""".split()
if args.synaptic:
    genes+=['Lhfpl4','Nlgn2','Gabra2','Arhgef9']
prior={}
for l in (P.parents[1]/'protection_activation_recovery/opposed.sha256').read_text().splitlines():
    digest,name=l.split()
    prior[name]=digest
def fetch(name,*args):
    for i in range(3):
        try:
            path=get(cache,name,*args)
            break
        except OSError:
            if i==2:raise
            time.sleep(3)
    key=hashlib.sha256(path.read_bytes()).hexdigest()
    if name in prior:assert key==prior[name],name
    return path
fetch('dataset.json')
index=json.loads(fetch('index.json','exprMatrix.json').read_text())
fetch('media-3.xlsx','https://pmc-oa-opendata.s3.amazonaws.com/PMC13108593.1/media-3.xlsx')
fetch('batch.gz','metaFields/batch.bin.gz')
for name in 'source gene_target numRNAUMIs predicted_group predicted_subclass region_level2 neuron_type'.split():
    fetch(name+'.gz','metaFields/'+name+'.bin.gz')
for g in genes:
    if g in index:fetch(g+'.bin','exprMatrix.bin',index[g])
    else:print('absent',g,file=sys.stderr)
