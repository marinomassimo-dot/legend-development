"""Event count equalization with the original high/low label retained.
python3 thin211.py CACHE OUTPUT. 99 draws per window.
"""
from rel211 import *
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def thin(folder,out):
    rng=np.random.default_rng(20261230)
    raw=[]
    for i,src,T,v in load(folder):
        if T<1800:continue
        sub=[part(v,j*300,(j+1)*300)for j in range(6)]
        ids=set.intersection(*[eligibility(x,30)for x in sub])
        if len(ids)<2:continue
        for j in range(3):
            a,b=sub[2*j:2*j+2];counts=[min(len(x),len(y))for x,y in zip(a,b)]
            def drop(w):
                return [np.sort(rng.choice(x,m,replace=False))if j in ids and len(x)>m else x for j,(m,x)in enumerate(zip(counts,w))]
            k=np.sign(sum(map(len,b))-sum(map(len,a)))
            def delta(x,y):return float(k*(mm(y,300,[.01],ids)-mm(x,300,[.01],ids))[0])
            base=delta(a,b)
            z=np.array([delta(drop(a),drop(b)) for h in range(99)])
            keep=sum(counts[r]for r in ids)
            total=sum(len(a[r])+len(b[r])for r in ids)
            raw.append([i,src,.1,10,0,j+1,len(ids),mm(part(v,j*600,j*600+600),600,[.01],ids)[0],total/600,np.median(z),base,2*keep/total,np.mean(z<0),*np.quantile(z,[.025,.975])])
    save(out,'thin','record source hz ms common period channels original_sttc common_rate median_signed original_signed fraction_retained below_zero q025 q975',raw)
    save(out,'standardized','n sources rho_sttc12 rho_sttc13 rho_rate12 rho_rate13 rho_delta12 rho_delta13 same12 opposite12 tied12 same13 opposite13 tied13 always_lower always_higher expected lowersrc highersrc expsrc min_excess_drop max_excess_drop',[calc(raw)])
    print('sign changes',sum(r[9]*r[10]<0 for r in raw),'retained median',np.median([r[11]for r in raw]),'mixed signs',sum(r[13]<0<r[14]for r in raw))
if __name__=='__main__':thin(Path(sys.argv[1]),Path(sys.argv[2]))
