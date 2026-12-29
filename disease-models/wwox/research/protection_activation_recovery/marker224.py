"""Profile selection without Wwox study values.
python3 marker224.py PUBLIC_M1_V1_CACHE OUT
"""
from ref223 import *
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def run(cache,out):
    meta=ex.columns(cache)
    path=cache/'GSE115746_cells_exon_counts.csv.gz'
    assert digest(path)=='5693f546dde28680d49bd7bf1255d42b0f77901aec050b94d56e54be10c00648'
    data=np.load(cache/'sample223.npz')
    available=data['depth']>0;ix=ex.match(meta)
    c=np.array([r['cell_subclass']for r in meta])
    base=['Pvalb','Sst','Vip'];cols=['Other','Lamp5','Remaining',*base,'EX','NonNeuron']
    masks={}
    for area in ex.areas:
        ids=ix[area,'IN'];sub=c[ids]
        other=~np.isin(sub,base)
        for tag in cols:
            if tag=='EX':h=ix[area,'EX']
            elif tag=='NonNeuron':
                h=np.array([i for i,r in enumerate(meta)if r['cell_class']=='Non-Neuronal' and r['dissected_region']==area and r['sequencing_qc_pass_fail']=='Pass'],int)
            else:h=ids[other if tag=='Other'else other&(sub!='Lamp5')if tag=='Remaining'else sub==tag]
            masks[area,tag]=h[available[h]]
    print({k:len(v)for k,v in masks.items()})
    with gzip.open(path,'rb')as f:
        samples=next(f).strip().decode().split(',')[1:]
        lookup={s:i for i,s in enumerate(samples)}
        ix=[np.array([lookup[meta[i]['sample_name']]for i in h],int)for h in masks.values()]
        total=np.array([data['depth'][h].sum()for h in masks.values()])
        assert np.min(total)>0
        allgenes=[];signal=[];det=[]
        for line in f:
            gene,_,l=line.partition(b',')
            g=gene.decode().strip('"')
            if g.startswith('ERCC-'):continue
            vals=np.fromstring(l,sep=',',dtype=np.int64)
            assert len(vals)==len(samples)
            allgenes.append(g)
            signal.append([vals[j].sum()for j in ix])
            det.append([np.count_nonzero(vals[j])for j in ix])
    x=np.array(signal)
    assert np.array_equal(x.sum(0),total)
    det=np.array(det);cpm=x*1e6/total
    mlist=list(masks);unique=Counter(s.upper()for s in allgenes)
    selection=[];raw=[];counts2=[]
    for group in ['Other','Lamp5']:
        rivals=['Pvalb','Sst','Vip','EX','NonNeuron']+(['Remaining']if group=='Lamp5'else [])
        def score(area):
            t=mlist.index((area,group))
            other=cpm[:,[mlist.index((area,g))for g in rivals]].max(1)
            fc=np.divide(cpm[:,t],other,out=np.full(len(x),np.inf),where=other>0)
            return fc,(cpm[:,t]>=10)&(det[:,t]>=.1*len(ix[t]))
        a,ha=score('VISp');b,hb=score('ALM')
        eligible=[i for i,g in enumerate(allgenes) if g not in genes and g and unique[g.upper()]==1 and ha[i]]
        ranked=sorted(eligible,key=lambda i:(-a[i],allgenes[i]))
        print(group,len(ranked),[allgenes[i]for i in ranked[:5]])
        counts2.append([group,len(allgenes),len(ranked)])
        for rank,i in enumerate(ranked[:20],1):
            selection.append([group,rank,allgenes[i],a[i],b[i],int(hb[i])])
            for j,(area,tag) in enumerate(mlist):
                raw.append([group,rank,allgenes[i],area,tag,len(ix[j]),det[i,j],x[i,j],total[j],cpm[i,j]])
    save(out,'top','target rank gene visual_score motor_score motor_eligible',selection)
    save(out,'screen','target n eligible',counts2)
    save(out,'marker','target rank gene area cell n positive reads depth cpm',raw)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
