"""Exploratory BIN1, same material and gated populations as VL1/7. No terminal assignment."""
import gzip,sys,re,json,zlib
from collections import defaultdict
from common import *
from match import Screen
from nuclear_balance import gate
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'axonal_reserve_20261225'))
from fetch import get
cache=Path(sys.argv[1]);files=Path(sys.argv[2])
gtf=files/'coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz'
cds=defaultdict(list)
with gzip.open(gtf,'rt') as f:
 for line in f:
    if 'gene_name "Bin1"' not in line or '\tCDS\t' not in line:continue
    r=line.split('\t')
    m=dict(re.findall(r'(\w+) "([^"]+)"',r[-1]))
    t=m['transcript_id']+'.'+m['transcript_version']
    assert r[0]=='18' and r[6]=='+'
    cds[t].append((int(r[3]),int(r[4])))
ref={}
with gzip.open(cache/'refseq.mm10.gz','rt') as f:
 for line in f:
    if '\tBin1\t' not in line:continue
    r=line.split('\t')
    if not r[1].startswith('NM_'):continue
    assert r[2:4]==['chr18','+']
    x=[(max(int(r[6])+1,int(a)+1),min(int(r[7]),int(b))) for a,b in zip(r[9].strip(',').split(','),r[10].strip(',').split(',')) if int(b)>int(r[6]) and int(a)<int(r[7])]
    x[-1]=(x[-1][0],x[-1][1]-3)
    ref[r[1]]=x
short,long=sorted(cds,key=lambda t:len(cds[t]))
rows=[]
for nm,x in sorted(ref.items()):
    a=[t for t,u in cds.items() if x==sorted(u)]
    rows.append([nm,','.join(a) or '-',len(x),sum(b-a+1 for a,b in x),','.join(str(a) for a,b in x if (a,b) not in cds[short]) or '-'])
save('traffic_annotation.tsv','mm10 r92 exons CDS_bases extra_start',rows)
def fold(a,b):
 return b.mean()/a.mean() if len(a) and len(b) and a.mean()>0 else np.nan
rows=[]
for acc,arms in [('GSE158681',[('Syn_H','S_Ctrl_','S_KO_'),('Nestin_H','N_Ctrl_','N_KO_'),('global_H','WT_','KO_')]),('GSE158682',[('Syn_C','CRTX_S_Ctrl_','CRTX_S_KO_')])]:
    path,=(files/'geo'/acc).glob('*TPM_Table.txt.gz')
    with gzip.open(path,'rt') as f:
        it=csv.reader(f,delimiter='\t')
        names=next(it)[3:]
        v={r[0]:np.array(r[3:],float) for r in it if r[0] in cds}
    for reg,c,g in arms:
        for name,y in [('long',v[long]),('short',v[short]),('total',v[long]+v[short]),('long_fraction',v[long]/(v[long]+v[short]))]:
            a,b=[y[[n.startswith(h) for n in names]] for h in (c,g)]
            loo=[fold(np.delete(a,i),b) for i in range(len(a))]+[fold(a,np.delete(b,i)) for i in range(len(b))]
            rows.append([reg,name,len(a),len(b),a.mean(),b.mean(),fold(a,b),min(loo),max(loo)])
save('traffic_tissue.tsv','region basis n_ctrl n_loss ctrl loss fold omit_min omit_max',rows)
mat=np.load(cache/'nuclear.npz')
z,d,names,arm=(mat[g] for g in ('z','d','names','arm'));names=names.tolist()
rows=[]
for a,w in gate(z,d,names,arm):
 for gene in ['BIN1','SV2A']:
    q=z[names.index(gene)]
    b=(q*1.e6/d)@w
    rows.append([*a,gene,*[q[i>0].sum() for i in w.T],*b,b[1]/b[0] if b[0] else np.nan])
save('traffic_pool.tsv','gate cutoff match ctrl loss support gene ctrl_umi loss_umi ctrl_cpm loss_cpm fold',rows)
p=cache/'mosaic'
index=json.loads((p/'index.json').read_text())
get(p,'Bin1.bin','exprMatrix.bin',index['Bin1'])
s=Screen(p/'routes.npz');c=np.load(p/'routes.npz')
meta={i['name']:i for i in json.loads((p/'dataset.json').read_text())['metaFields']}
def load(k):return np.frombuffer(gzip.decompress((p/(k+'.gz')).read_bytes()),meta[k]['arrType'].lower())
def labels(k):return [a for a,n in meta[k]['valCounts']]
keep=np.isin(load('gene_target'),[labels('gene_target').index(g) for g in ['Wwox','Non_target','Safe_target']])&np.isin(load('region_level2'),[labels('region_level2').index(k) for k in ('Isocortex','HIP')])&np.isin(load('neuron_type'),[labels('neuron_type').index(k) for k in ('GABA','Glut')])
assert np.array_equal(load('gene_target')[keep],s.tag) and np.array_equal(load('numRNAUMIs')[keep],s.dep)
b=zlib.decompress((p/'Bin1.bin').read_bytes());pos=2+int.from_bytes(b[:2],'little')
assert b[2:pos]==b'Bin1'
v=np.expm1(np.frombuffer(b,dtype='<f4',offset=pos)[keep].astype(float))*s.dep/10000
assert np.max(abs(v-np.rint(v)))<.001
s.cols=np.column_stack([np.rint(v),c['Sv2a'],c['Wwox']])*1e6/s.dep[:,None]
inh=c['inh']
s.sites.update(ex=s.cx&~inh,all=s.cx&inh,hipEx=~s.cx&~inh,hip=~s.cx&inh)
rows=[]
for site in s.sites:
 for state in ([0,1] if site=='PV' else [0]):
    s.strata(site,5,state)
    idx,w=s.matched('Wwox')
    a,n=s.by_litter(idx,w)
    present=n[0]>0
    z=a[:,present]/n[:,present,None]
    for j,key in enumerate(['Bin1','Sv2a','Wwox']):
        u=z[:,:,j].mean(1)
        vals=np.array([np.delete(z[:,:,j],i,axis=1).mean(1) for i in range(z.shape[1])])
        for k,ct in enumerate(['non','safe'],1):
            fold=u[0]/u[k];loo=vals[:,0]/vals[:,k]
            rows.append([site,state,key,ct,len(idx[0]),sum(w[0]),len(set(s.cat[idx[0],0])),z.shape[1],fold,loo.min(),loo.max()])
save('traffic_mosaic.tsv','site state gene control retained support mice litters fold omit_min omit_max',rows)
save('traffic_inputs.tsv','feature sha256',[['Bin1.bin',digest(p/'Bin1.bin')]])
