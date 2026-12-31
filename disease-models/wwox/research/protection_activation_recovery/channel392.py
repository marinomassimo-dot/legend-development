"""Public data, same inputs as location388. Run from repository root with OUT."""
from location388 import *
def main(out):
    paths,genes=prepare();idx={k:i for i,k in enumerate(genes)}
    res=[]
    def record(a,c,sex):
        p,ctrl,full,low=series(a,c,sex).T
        log=np.zeros_like(a);pos=(a>0).all(1);log[pos]=np.log(a[pos])
        reverse=np.exp(-log)
        high=-series(reverse,c,sex)[:,3]
        res.append(np.stack([p,ctrl,full,low,high],1))
    for study,c,data in design(paths,set(genes)):
        print(study,flush=True)
        a=np.zeros((len(idx),len(c)))
        for g,kind,l,y in data.values():
            if kind=='protein_coding':a[idx[g]]+=y
        record(a,c,None)
    names,z=counts()
    keep=np.array([s.startswith('HPC_')for s in names]);m,sex,w,o=labels(np.array(names)[keep])
    a=np.stack([z[k][keep]if k in z else np.zeros(sum(keep))for k in genes])
    record(a,~m,sex)
    keys,raw=reference();lookup=dict(zip(keys,raw.mean(axis=2)))
    g=np.stack([lookup.get(k,np.zeros(len(CELL)))for k in genes])
    pc=g/g.sum(axis=1,keepdims=True).clip(min=1e-9)
    rows=[];refdata=[];pairs=[]
    for gene in 'KCNB1 KCNB2 VAPA VAPB KCNC1 SLC6A1 SLC6A11 GAD2 SLC32A1 GAD1 SYT2 SYP NPTN GPHN SLC12A5 ATP1A3'.split():
        ref=idx[gene];typ=pc[ref].argmax()
        distance=np.linalg.norm(np.sqrt(pc)-np.sqrt(pc[ref]),axis=1)
        for tag,scope in [('syn',[0,3]),('syn_plus_p47t',[0,3,4]),('hip',[0,1,2]),('p47t',[4])]:
            p,ctrl,full,low,high=np.stack([res[k]for k in scope]).transpose(2,1,0)
            if not p[ref].all():continue
            base=p.astype(bool).all(1)&(np.arange(len(genes))!=ref)
            valid=base&(pc.argmax(1)==typ)&(g.sum(1)>0)
            near=(abs(ctrl-ctrl[ref])<np.log(2)).all(1)
            order=np.where(valid&near)[0][np.argsort(distance[valid&near],kind='stable')]
            if tag=='syn':
                for i in [ref,*order[:10]]:refdata.append([gene,genes[i],CELL[typ],pc[i,typ],distance[i],*np.exp(full[i])])
            for group,mask in [('level',base&near),('cell',valid),('cell_level',valid&near),('top100',np.isin(np.arange(len(genes)),order[:100]))]:
                if not mask.sum():continue
                for kind,v in [('full',full),('least_loss',np.maximum(high,full))]:
                    a=v[mask];y=v[ref]
                    rows.append([gene,tag,group,kind,CELL[typ],mask.sum(),np.exp(y.max()),np.exp(np.median(a.max(1))),sum(a.max(1)<=y.max()),sum((a<=y).all(1)),*np.exp([min(y),max(y)])])
    for i,seriesdata in enumerate(res):
        for gene in 'SLC6A1 SLC6A11 GAD1 GAD2 SLC32A1 KCNB1 KCNB2'.split():
            for den in 'none SYP GAD2 SLC32A1'.split():
                if den==gene:continue
                x=seriesdata[idx[gene]]
                if not x[0]:continue
                pairs.append([i,gene,den,np.exp(x[2]-(seriesdata[idx[den],2]if den!='none'else 0)),np.exp(x[3]),np.exp(x[4])])
    dump(out/'cell392.tsv','gene group universe definition cell others max_ratio median_max other_lower_max other_lower_each minimum maximum',rows)
    dump(out/'near392.tsv','target gene cell share distance hip cortex',refdata)
    dump(out/'gat392.tsv','study gene reference ratio numerator_omit_low numerator_omit_high',pairs)
if __name__=='__main__':main(Path(sys.argv[1]))
