"""Public WWOX RNA sensitivities. See README for the required GEO input layout."""
import argparse
import contextlib
import csv
import gzip
import hashlib
import importlib.util
import io
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('p47t', type=Path, help='Directory containing the two public GSE215425 downloads')
parser.add_argument('output', type=Path, help='Destination directory')
args = parser.parse_args()
import numpy as np

here = Path(__file__).resolve().parent
reader = here.parent/'drug_repurposing/redox_lipid_recovery_20261225/replay.py'
spec = importlib.util.spec_from_file_location('public_reader', reader)
r = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r)
inputs = r.check_inputs()
args.output.mkdir(exist_ok=True, parents=True)
r.HERE = args.output
genes = """NAMPT NMRK1 NMRK2 NMNAT1 NMNAT2 NMNAT3 SARM1 SLC29A1 SLC29A2 NT5E CD38 PNP SLC12A8
SLC25A51 SIRT3 SIRT4 SIRT5 IDH2 SOD2 NADK2 NADK
PARP1 PARP2 PARG ADPRHL2 XRCC1 POLB HK1 HK2
MPC1 MPC2 SLC16A7 PDHA1 LDHA LDHB SLC6A8 CKB CKMT1
CS MDH2 SDHA TOMM20 VDAC1 SYN1 SNAP25 SYT1 MAP2""".split()
r.GENES = genes
write = r.write
def select(name, columns, rows):
    if name == 'background.tsv':
        return
    if name == 'bulk.tsv':
        rows = [t for t in rows if t[:2] != ['GSE156243','CKMT1']]
    write(name, columns, rows)
r.write = select
with contextlib.redirect_stdout(io.StringIO()):
    r.nuclei(inputs)
    r.bulk(inputs)
ref = {'mito':'CS MDH2 SDHA TOMM20 VDAC1', 'neuron':'SYN1 SNAP25 SYT1 MAP2',
       'cycling':'PCNA MCM2 MCM3 MCM4 MCM5 MCM6 MCM7 MKI67'}
pairs = """NMRK1/NAMPT NMNAT2/NMRK1 NMNAT2/NAMPT SARM1/NMNAT2 SIRT3/SLC25A51
PARP1/PARG PARP1/XRCC1 PARP1/PCNA PARP1/MKI67 PARG/XRCC1 MPC1/MPC2""".split()
def gm(a):
    return np.exp(np.mean(np.log(a),axis=0))
def read(p):
    with gzip.open(p,'rt') as f:
        return list(csv.reader(f,delimiter='\t'))
def sha(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()
files = sorted(args.p47t.glob('GSE215425*.gz'))
h9 = Path('files/geo/GSE126075/GSE126075_TPMexpression_all_genes_all_samples_merged.txt.gz')
pinned = {n:s for s,n in (v.split() for v in (here/'extra.sha256').read_text().splitlines())}
assert len(files)==2 and all(sha(p)==pinned[p.name] for p in [h9,*files])
m = read(files[0])
titles = next(t[1:] for t in read(files[1]) if t and t[0]=='!Sample_title')
assert m[0][2:]==titles and len(titles)==37
symbol = [row[1].upper() for row in m[1:]]
mat = np.array([row[2:] for row in m[1:]],float)
salmon = read(next(p for p in inputs if 'Salmon' in p.name))
assert salmon[0][1:]==['cko1','cko2','cko3','cko4','cwt1','cwt2']
cage = read(h9)
assert cage[0]==['Gene','hNSC','Neurons','hNSC_WWOX_del','Neurons_WWOX_del']
aliases={'MCART1':'SLC25A51','BRP44L':'MPC1'}
records=[]
sex_check=[]
def analyze(model,names,A,loss):
    # All rows for size factors, unique symbols for comparisons.
    keep=set(genes+['CKMT1A','CKMT1B']+['PCNA','MKI67']+ref['cycling'].split())
    g={s:v for s,v in zip(names,A) if s in keep and names.count(s)==1 and min(v)>0}
    if model=='organoid':
        g['CKMT1A+B']=g.pop('CKMT1A')+g.pop('CKMT1B')
    assert loss.any() and (~loss).any()
    def estimates(skip):
        ix = np.arange(len(loss))!=skip
        ko=loss[ix]
        v=A[:,ix]
        pos=v[v.min(1)>0]
        if model.startswith('H9'):
            center=np.array([1.,np.median(pos[:,1]/pos[:,0])])
        else:
            center=np.median(pos/gm(pos.T)[:,None],axis=0)
        refs={'center':center}
        for k,rgenes in ref.items():
            if all(a in g for a in rgenes.split()):
                refs[k]=gm([g[a][ix] for a in rgenes.split()])
        def fold(a,b):
            y=a[ix]/b
            return gm(y[ko])/gm(y[~ko])
        out={(s,k):fold(v,r) for s,v in g.items() for k,r in refs.items()}
        for name in pairs:
            s,t=name.split('/')
            if s in g and t in g:
                out[s,t]=fold(g[s],g[t][ix])
        return out
    base=estimates(-1)
    loo=[estimates(i) for i in range(len(loss))] if len(loss)>2 else []
    if model in ('PFC','HPC','CTX'):
        sexes=np.array([titles[i].split('_')[-1][0] for i in sel])
        good=A[A.min(1)>0]
        sf=np.median(good/gm(good.T)[:,None],axis=0)
        for gene,y in sorted(g.items()):
            w=y/sf
            def strat(label):
                return gm(w[loss & (sexes==label)])/gm(w[~loss & (sexes==label)])
            sex_check.append([model,gene,strat('M'),strat('F')])
    for key,v in sorted(base.items()):
        z=[x[key] for x in loo] or ['NA']
        records.append([model,*key,v,min(z),max(z)])
for region in ['PFC','HPC','CTX','CB']:
    sel=[i for i,t in enumerate(titles) if t.startswith(region+'_')]
    analyze(region,symbol,mat[:,sel],np.array(['P47T/P47T' in titles[i] for i in sel]))
analyze('organoid',[x[0] for x in salmon[1:]],np.array([t[1:] for t in salmon[1:]],float),np.arange(6)<4)
for j,label in enumerate(['H9-progenitor','H9-neuron']):
    analyze(label,[aliases.get(x[0],x[0]) for x in cage[1:]],
            np.array([t[1:] for t in cage[1:]],float)[:,[j,j+2]],np.array([False,True]))
r.write('contrasts.tsv','model gene reference fold omit_low omit_high',records)

write('sex_check.tsv','region gene male female',sex_check)

# Post hoc sensitivities within the single paired nuclear dataset.
# Exact class and maturation indicators held fixed within each depth grouping.
def nuclear(arm):
    def source(suffix):
        return gzip.open(next(p for p in inputs if f"_{arm}_filtered_{suffix}" in p.name),'rt')
    with source('features') as f:
        names = [x.split('\t')[1].upper() for x in f]
    with source('matrix') as f:
        n, m, size = map(int,next(x for x in f if not x.startswith('%')).split())
        a,b,v = np.fromstring(f.read(),dtype=np.int32,sep=' ').reshape(-1,3).T
    assert len(names)==n and len(v)==size
    a,b = a-1,b-1
    dep=np.bincount(b, weights=v,minlength=m)
    wanted=genes + (' '.join(r.CLASSES.values())+' '+r.STATE).split()
    ids=np.full(n,-1)
    ids[[names.index(k) for k in wanted]]=np.arange(len(wanted))
    mask=ids[a]>=0
    z=np.zeros((m,len(wanted)))
    np.add.at(z,(b[mask],ids[a[mask]]),v[mask])
    return dep,z,wanted

d0,x0,w=nuclear('ctrl')
d1,x1,w1=nuclear('ko')
assert w==w1
depth=np.r_[d0,d1]
z=np.vstack([x0,x1])
ko=np.arange(len(depth))>=len(d0)
def hits(group):
    return z[:,[w.index(k) for k in group.split()]]>0
gates=[hits(x).sum(1)>=2 for x in r.CLASSES.values()]
exc=hits(r.CLASSES['exc'])
states=hits(r.STATE)
stage=np.column_stack([states[:,:2].any(1),states[:,2:]])
out=[]
for bins, minimum, markers in [(5,500,2),(10,500,2),(5,1000,3)]:
    eligible=(depth>=minimum)&(exc.sum(1)>=markers)&(np.sum(gates,axis=0)==1)
    band=np.searchsorted(np.quantile(depth[eligible],np.arange(1,bins)/bins),depth,side='right')
    code=(band*16+exc@2**np.arange(4))*32+stage@2**np.arange(5)
    sizes=[np.bincount(code[eligible & (ko==l)], minlength=bins*512) for l in [0,1]]
    common=np.minimum(*sizes)
    for name,subset in [('all',np.ones(len(depth),bool)), ('Prox1_detected',states[:,3]), ('other',~states[:,3])]:
        signals=[]
        for l in [0,1]:
            j=np.flatnonzero(eligible & subset & (ko==l) & (common[code]>0))
            wt=common[code[j]]/sizes[l][code[j]]
            y=z[j,:len(genes)]
            signals.append((wt@(y/depth[j,None])/wt.sum(),(wt@y)/(wt@depth[j]),y.sum(0),wt.sum()))
        a,b=signals
        assert np.isclose(a[3],b[3])
        for h,gene in enumerate(genes):
            def ratio(i):
                return b[i][h]/a[i][h] if a[i][h] else 'NA'
            out.append([bins,minimum,markers,name,gene,round(a[3]),int(a[2][h]),int(b[2][h]),ratio(0),ratio(1)])
write('sensitivity.tsv','bins depth markers prox1_subset gene overlap umi_ctrl umi_ko mean_cpm_fold pooled_fold',out)
