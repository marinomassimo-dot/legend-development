"""Public mouse and CAGE contrasts using fixed group mapping and no zero imputation."""
from compare_guides import writer
from inputs import np,sys,Path,hashlib
import csv,gzip
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'axonal_reserve_20261225'))
import transition as t
panel='Atp6v0b Atp6v0a1 Atp6v0d1 Atp6v1a Atp6v1b2 Atp6v1h Atp6v0c Sh3gl1 Sh3gl2 Syp Sv2a Vamp2 Syn1 Dnm1 Dnm2 Dnm3 Synj1 Slc38a1 Slc38a2 Gad1 Gad2 Slc32a1 Nmnat2 Sarm1 Wwox Snap25 Syt1'.split()
t.PANEL=panel
pairs=[('Atp6v0b','Atp6v1a'),('Atp6v0b','Syp Sv2a Vamp2 Syn1'),('Atp6v0b','Sv2a Vamp2 Syn1'),('Atp6v0a1 Atp6v0b Atp6v0d1','Atp6v1a Atp6v1b2 Atp6v1h'),('Dnm2','Dnm1'),('Dnm2','Sv2a Vamp2 Syn1'),('Atp6v0b','Dnm2'),('Slc38a1','Gad1')]
w=writer('comparators','series stratum n_ref n_test marker denominator minimum fold omit_low omit_high balanced_sex')
def save(study,key,mat,ko,lookup,sex):
    pos=mat.min(1)>0
    z=np.log2(mat[pos])
    size=np.log2(np.median(2**(z-z.mean(1,keepdims=True)),axis=0))
    log={g:np.log2(mat[j])-size for g,j in lookup.items() if pos[j]}
    for top,bot in [(g,'') for g in panel]+pairs:
        cols=(top+' '+bot).split()
        if not all(g in log for g in cols):continue
        L=np.mean([log[g] for g in top.split()],axis=0)
        if bot:L-=np.mean([log[g] for g in bot.split()],axis=0)
        def effect(mask):
            return 2**(L[ko&mask].mean()-L[(~ko)&mask].mean())
        om=[effect(np.arange(len(L))!=j) for j in range(len(L))]
        sx='NA' if sex is None else round(float(np.prod([effect(sex==g) for g in np.unique(sex)])**(1/len(np.unique(sex)))),5)
        w([study,key,int(sum(~ko)),int(sum(ko)),top,bot or 'size',round(float(np.min([mat[lookup[g]].min() for g in cols])),3),*np.round([effect(np.ones(len(L),bool)),min(om),max(om)],5),sx])
cache=Path(sys.argv[1])
assert list(t.inputs(cache))==(t.D/'transition.sha256').read_text().splitlines()
idmap={}
for tag in t.FILES:
    g=tag.split('_')[0]
    for block in t.read(cache,g,idmap):save(g,*block)
p=Path(sys.argv[2])/'GSE126075_TPMexpression_all_genes_all_samples_merged.txt.gz'
assert hashlib.sha256(p.read_bytes()).hexdigest()==Path('cage.sha256').read_text().split()[0]
with gzip.open(p,'rt') as f:
    r=csv.reader(f,delimiter='\t')
    hdr=next(r)
    assert hdr[1:]==['hNSC','Neurons','hNSC_WWOX_del','Neurons_WWOX_del']
    vals={row[0]:np.array(row[1:],float) for row in r}
c=writer('cage','state marker denominator min_TPM ref test ratio')
for h,k in enumerate(['hNSC','neurons']):
    for top,bot in [(g,'') for g in panel]+pairs:
        cols=(top+' '+bot).split()
        if not all(g.upper() in vals for g in cols):continue
        def get(G):return np.prod([vals[g.upper()][[h,h+2]] for g in G.split()],axis=0)**(1/len(G.split()))
        m=np.min([get(g) for g in cols])
        if m<=0:continue
        a,b=get(top)/(get(bot) if bot else 1)
        c([k,top,bot or 'TPM',*np.round([m,a,b,b/a],5)])
