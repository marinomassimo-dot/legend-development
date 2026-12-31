"""Denominators and robustness. No independent repetition assumed between images."""
from source import *
d=Path(sys.argv[1]);out=[]
for tag,cols,end in [(7,'IJK',147),('7-figsupp1','EFG',198)]:
    q=sheet(d,tag)
    for c in cols:
        values=[v for k,v in q.items() if k.rstrip('0123456789')==c and isinstance(v,float) and int(k[1:])<end]
        assert len(values)==q[c+str(end)]
        out.append(dict(panel=tag,col=c,arm=q[c+('7' if tag==7 else '9')],n=len(values),mean=st.mean(values),median=st.median(values),low=min(values),high=max(values)))
save('surface.tsv',out)
q=sheet(d,3)
lo=[]
for col,n in [('AE',37),('AG',21)]:
    a=sorted(column(q,col,10))
    lo.append(dict(col=col,N=len(a),subset=n,smallest=st.mean(a[:n]),largest=st.mean(a[-n:]),KOoverLargest=st.mean(column(q,'AF',10))/st.mean(a[-n:])))
save('subset.tsv',lo)
