import os,re,sys,hashlib,zipfile,xml.etree.ElementTree as ET
from pathlib import Path
import numpy as np
def sheet(p,n,j):
    f=p/f'42255_2020_289_MOESM{n}_ESM.xlsx'
    with zipfile.ZipFile(f) as z:
        ss=[''.join(t.itertext()) for t in ET.fromstring(z.read('xl/sharedStrings.xml'))]
        t=ET.fromstring(z.read(f'xl/worksheets/sheet{j}.xml'))
        data={c.get('r'):ss[int(c.findtext('{*}v'))] if c.get('t')=='s' else float(c.findtext('{*}v')) for c in t.findall('.//{*}c') if c.findtext('{*}v') is not None}
    return data

# Compare ordinal epochs. Never interpolate the anomalous 260 s timestamp.
def extract(d,label,rows):
    cols=[k[:-1] for k,v in d.items() if re.fullmatch('[A-Z]+1',k) and v==label]
    x=np.array([[d[c+str(i)] for i in rows] for c in cols],float)
    assert np.isfinite(x).all()
    return x

def row(f,*xs):
    print(*(f'{v:.6g}' if isinstance(v,(np.floating,float)) else v for v in xs),sep='\t',file=f)

if __name__=='__main__':
    p=Path(sys.argv[1])
    for n,h in [(3,'78322d42f64093be76eb63ce764aad17f0790e3d7f423a757376846b4f7fa820'),
                (12,'ed522004dc2e8aee5d7f8a9572303a86b09bb116a52518cc5730130d35c103c8')]:
        assert hashlib.sha256((p/f'42255_2020_289_MOESM{n}_ESM.xlsx').read_bytes()).hexdigest()==h
    d=sheet(p,3,5)
    with open('reserve.tsv','w') as f,open('history.tsv','w') as g:
        row(f,'panel','arm','n','unique_vectors','epoch','start','after_start_mean','last','last_3_minus_2','n_last_3_lt_2')
        row(g,'arm','window','n_matched','first_3_lt_90pct_initial','last_3_lt_90pct_2','mean_first_change','mean_last_change','n_joint')
        for c in 'BC':
            x=np.array([d[c+str(i)] for i in range(3,37) if c+str(i) in d])
            assert len(x)==d[c+'39'] and abs(x.mean()-d[c+'37'])<1e-6
            row(f,'1k',d[c+'2'],len(x),'NA',1,'NA',x.mean(),'NA','NA','NA')
        for j,fig,labels,shape in [
                (1,'7a',['ddH2O','Activator','Inhibitor'],(1,20)),
                (7,'7h',['GoAT2','GoAT3'],(3,20)),
                (8,'7j',['GFP-Control','GFP-Myosin6','GFP-E'],(3,5))]:
            d=sheet(p,12,j)
            idx=list(range(2,22)) if j==1 else sorted(int(k[1:]) for k,v in d.items() if re.fullmatch('A[0-9]+',k) and isinstance(v,float))
            assert j!=8 or [d['A'+str(i)] for i in idx]==[0,3,4,7,12,133,136,137,140,145,266,260,270,273,278]
            for label in labels:
                v=extract(d,label,idx)
                x=v.reshape(-1,*shape)
                assert np.allclose(x[:,0,0],1)
                for t in range(shape[0]):
                    delta=x[:,2,-1]-x[:,1,-1] if t==2 else None
                    row(f,fig,label,len(x),len(np.unique(v,axis=0)),1+t,x[:,t,0].mean(),x[:,t,1:].mean(),x[:,t,-1].mean(),delta.mean() if t==2 else 'NA',int((delta<0).sum()) if t==2 else 'NA')
                if j!=8:continue
                for a in [.05,.10,.15,.20,1e4]:
                    m=x[np.abs(x[:,1,0]-1)<=a+1e-9]
                    drop1=m[:,2,0]<.9
                    drop2=m[:,2,-1]<.9*m[:,1,-1]
                    row(g,label,a if a<1 else 'all',len(m),drop1.sum(),drop2.sum(),(m[:,2,0]-m[:,1,0]).mean(),(m[:,2,-1]-m[:,1,-1]).mean(),(drop1&drop2).sum())
