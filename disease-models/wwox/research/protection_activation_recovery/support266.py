"""One contrast per supported mouse. Positive-minus-undetected exon, same M1 rooms as 265.
This is descriptive conditional support, separate from a model adjusted for passive state.
"""
from grid266 import *
def main(q,out):
    r=[a for a in combined(q,q,'exon')[0]if a['group']=='Pvalb'and a['prep']=='room']
    r=[b for b in [add(t,q)for t in r]if b and b['bracket']and 'lat100'in b]
    rows=[]
    for group in [[],['layer'],['kind'],['kind','layer']]:
        by=defaultdict2()
        for o in r:
            key=tuple(o[k]for k in ['mouse']+group)
            by[key][int(o['Kcnq5']>0)].append(o)
        matched={k:v for k,v in by.items()if all(len(g)>0 for g in v)}
        for measure in ['lat0','lat20','lat100','N20','N100','I','off','r','v','reads']:
            pairs=[];w=[];ids=[]
            for key,(a,b) in matched.items():
                pairs.append(np.mean(col(b,measure))-np.mean(col(a,measure)))
                ids.append(key[0]);w.append(min(len(a),len(b)))
            m=countmean(np.array(pairs),np.array(ids))
            if len(m)<2:continue
            omit=(sum(m)-m)/(len(m)-1)
            rng=np.random.default_rng(20261229266)
            mean=np.mean(rng.choice(m,size=(10000,len(m)),replace=True),1)
            rows.append(['_'.join(['mouse']+group),measure,len(m),len(matched),sum(w),sum(m>0),np.mean(m),np.median(m),min(omit),max(omit),*np.quantile(mean,[.025,.975])])
    dump(out/'matched266.tsv','match outcome mice strata overlap positive mean median min_drop max_drop boot_low boot_high',rows)
def defaultdict2():
    from collections import defaultdict
    return defaultdict(lambda:[[],[]])
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
