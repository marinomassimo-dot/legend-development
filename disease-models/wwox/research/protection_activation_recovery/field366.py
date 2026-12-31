"""Public Wwox guide subtype break-down on the exact matched support of 365. CACHE OUT [mos.npz].
Retain strata, depth bands and controls. No expression floor or added count."""
from subunit365 import load,grouping,GENES,Path,sys,dump,np,json

def main(cache,out,orig=None):
    d=load(cache,orig)
    names=[a[0]for a in next(q for q in json.load(open(cache/'dataset.json'))['metaFields']if q['name']=='predicted_subclass')['valCounts']]
    targets=['Wwox','Abcc8','Trpm4','Kcnj11','Kcnq5','Kcnb1']
    x=d['raw'][:,[d['genes'].index(g) for g in targets]]
    rows=[];ratios=[]
    for region,m in [('hipE',d['hip']&d['exc']), ('PV',d['ctx']&d['inh']&d['pv'])]:
        for bins in [5,3,10]:
            sets=grouping(d,m,bins)
            group=np.array([names[d['cat'][t[0][0],3]].split()[0]for t in sets])
            w=np.array([min(map(len,t))for t in sets])
            cell=np.stack([[1e6*(x[k]/d['depth'][k,None]).mean(0) for k in t]for t in sets])
            pooled=np.stack([[np.r_[x[k].mean(0),d['depth'][k].mean()]for k in t]for t in sets])
            sub=[('all',w>0)]
            if region=='hipE':
                for label in ('016','017','025','037'):
                    sub.extend([(label,group==label),('omit'+label,group!=label)])
            for label,valid in sub:
                if not any(valid):continue
                ix=np.concatenate([t[0]for t,z in zip(sets,valid) if z])
                prefix=[region,bins,label,len(ix),int(w[valid].sum()),len(np.unique(d['animal'][ix])),len(np.unique(d['litter'][ix]))]
                raw=(w[valid,None,None]*pooled[valid]).sum(0)
                for unit,y in [('per_cell',np.average(cell[valid],axis=0,weights=w[valid])),
                               ('pooled',1e6*raw[:,:-1]/raw[:,[-1]])]:
                    for j,g in enumerate(targets):
                        value=y[:,j]
                        ref=value[1:].mean()
                        rows.append([*prefix,unit,g,x[ix,j].sum(),*value,value[0]/ref if ref>0 else np.nan])
                    def ratio(a,k):
                        if np.any(a<=0):return np.nan
                        return np.sqrt(a[0]*a[1])/a[2] if k==1 else a[1]/a[0]
                    for ref,ctrl in [('N',y[1]),('S',y[2]),('avg',y[1:].mean(0))]:
                        v=np.divide(y[0],ctrl,out=np.full_like(ctrl,np.nan),where=ctrl>0)
                        ratios.append([*prefix,unit,ref,*v,ratio(v[1:4],1),ratio(v[[1,4]],2)])
    h='region bins part tagged weight mice litters unit '
    dump(out/'field366.tsv',h+'gene umi_tag cpm_tag cpm_N cpm_S vs_avg',rows)
    dump(out/'joint366.tsv',h+'ref '+' '.join(targets)+' geometric_AT_K Kcnq5_Abcc8',ratios)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
