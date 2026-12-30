"""Sensitivity to an external erythroid template. This is not a deconvolution or a blood-volume estimate."""
from carrier import *
def main(files,cache):
 markers=['KLF1','GYPA','SLC4A1','ERMAP','ALAS2']
 targets=['PRDX2','SLC25A39','SLC6A1','SRXN1','ATP6V1A','GSS']
 audit=[];source=[];out=[];ref=[]
 for path in ('blood.gz','bloodcnt.gz'):
    with gzip.open(cache/path,'rt')as f:
        it=csv.reader(f,delimiter='\t')
        header=next(it)[1:]
        tab={}
        for r in it:
            if r[0].upper() not in targets+markers:continue
            g=r[0].upper()
            assert g not in tab
            tab[g]=np.array(r[1:],float)
    source.append((path,sha(cache/path)))
    if path=='blood.gz':
        rpkm={g:2**v for g,v in tab.items()};samples=header
    else:
        cnt=tab;assert samples==header
 for g in markers+targets:
    if g in cnt and g in rpkm:
        ref.extend((a,g,v,n) for a,v,n in zip(header,rpkm[g],cnt[g]))
 write('erythroid_inputs','file sha256',source)
 write('erythroid_reference','sample gene exp2_reported_log2_RPKM counts',ref)
 m={ (v['group'],v['library'],v['feature'].upper()):float(v['value']) for v in tsv('coding_sample.tsv')}
 for group,labs,z,tr,a,b in data(files):
    if not tr:continue
    c,k=[[i for i,n in enumerate(labs)if n.startswith(p)]for p in (a,b)]
    for i in c+k:
        audit.append([group,labs[i],*[z[g][i]if g in z else None for g in markers]])
    # Summed templates tolerate individual zeros and platform differences. Upper limit is obtained by assigning
    # every sentinel molecule to that external source. Also drop one sentinel and try each replicate.
    for omitted in ['none']+markers:
        choose=[g for g in markers if g!=omitted and g in rpkm and g in z]
        sentinel=sum(z[g] for g in choose)
        denom=sum(rpkm[g]for g in choose)
        for g in targets:
            if g not in rpkm:continue
            for typ in ['complete','all']:
                y=z[g] if typ=='all' else np.array([m.get((group,u,g),0)for u in labs])
                gap=y[c].mean()-y[k].mean()
                if gap<=0:continue
                for st,sl in [('all',slice(None)),('latest',slice(9,12))]:
                    ratio=rpkm[g][sl]/denom[sl]
                    # Worst permitted directional effect for this stress test: zero blood in KO.
                    bound=np.minimum(y[c],sentinel[c]*max(ratio)).mean()
                    out.append([group,omitted,g,typ,st,len(choose),min(ratio),max(ratio),gap,bound,bound/gap,gap/(sentinel[c].mean()*max(ratio)) if sentinel[c].mean() else None])
 write('erythroid_p17','group library '+' '.join(markers),audit)
 write('erythroid_sensitivity','group omitted gene feature reference n_markers min_ratio max_ratio gap max_attributed fraction multiplier_needed_at_least',out)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
