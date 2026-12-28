"""Source data Figures 6i and 6j. Animal-clustered inference unavailable here."""
from burst import tables,Path,sys,np,re,save


def extract(sheet,row,offset):
    out={}
    for key,label in sheet.items():
        col,at=re.fullmatch('([A-Z]+)([0-9]+)',key).groups()
        if int(at)==row and isinstance(label,str) and label.startswith('Unit '):
            v=sheet.get(col+str(row+offset))
            if isinstance(v,float):out[label]=v
    return out


def main(cache,out):
    d=tables(cache)
    rows=[]
    for arm,i,j in [('vehicle',7,510),('Z944',12,516),('KD',17,522)]:
        overall=extract(d['Figure 6i'],i,1)
        n,w=[extract(d['Figure 6j'],j,k) for k in (1,2)]
        ids=sorted(set(n)&set(w))
        delta=np.array([w[k]-n[k] for k in ids])
        if arm=='vehicle':
            prior=ids
            reference=delta
        change=[]
        if arm=='Z944':
            assert set(ids)<=set(prior)
            change=delta-np.array([reference[prior.index(k)] for k in ids])
            # An individual burst index lies in [-1,1]. Bound each unavailable value.
            lo,hi=[np.mean([w.get(k,b)-n.get(k,-b) for k in prior])-np.mean(reference)
                   for b in (-1,1)]
            save(out/'unit_bounds.tsv','observed_pairs missing_narrow missing_wide complete_shift zero_fill_shift lower upper',
                 [[len(ids),len(prior)-len(n),len(prior)-len(w),np.mean(change),(sum(w.values())-sum(n.values()))/len(prior)-np.mean(reference),lo,hi]])
        agg=list(overall.values())
        rows.append([arm,len(agg),np.mean(agg),np.median(agg),len(ids),
                     len(set(ids)&set(overall)),np.mean(delta),np.median(delta),
                     sum(delta>0),sum(delta==0),sum(delta<0),np.mean(change) if len(change) else 'NA',
                     int(sum(change<0)) if len(change) else 'NA'])
    save(out/'units.tsv','condition n_all mean median n_selected id_overlap mean_wide_minus_narrow median_wide_minus_narrow higher equal lower interaction_mean interaction_lower',rows)


if __name__=='__main__':
    main(*map(Path,sys.argv[1:]))
