"""Public mouse summary tables, Fig. 3, PMID 37774097.
python3 wake255.py SOURCE_DIR OUT
Use source-42240750.prism from https://doi.org/10.6084/m9.figshare.24076485.v1
Inputs are aggregate per-mouse values. No time series are reconstructed.
"""
from pathlib import Path
import numpy as np
from dual253 import exclusion
from ph242 import save
import io,csv,zipfile,hashlib,sys,json,itertools
PIN='8112faa2fcd2fce0bf2b40c4849779a08018820ee2ac5327388fbaa8e1a3daa3'
codes={0:'wake_pct',1:'NREM_pct',2:'REM_pct',5:'power',6:'C',7:'D',8:'E',9:'U',10:'V',11:'Z',12:'distance'}
def read(base):
    src=base/'source-42240750.prism'
    assert hashlib.sha256(src.read_bytes()).hexdigest()==PIN
    result={}
    with zipfile.ZipFile(src)as z:
        def js(n):return json.loads(z.read(n))
        doc=js('document.json')['sheets']
        for k,code in codes.items():
            w=js('data/sheets/'+doc['data'][k]+'/sheet.json')['table']
            assert w['format']=='column'
            raw=list(csv.reader(io.StringIO(z.read('data/tables/'+w['uid']+'/data.csv').decode())))
            assert not any(v[0]for v in raw)
            for i,t in enumerate(w['dataSets']):
                d=js('data/sets/'+t+'.json')
                title=d['title']
                assert float(title if isinstance(title,str) else title['string'])==2.5+i%2
                assert len(d['replicates'])==1
                ex=exclusion(d['replicates'][0])
                vals=[float(v[i+1]) for j,v in enumerate(raw) if j not in ex and v[i+1]]
                nm=code+str(i//2+1) if code=='power' else code
                result.setdefault(nm,[]).append(np.array(vals))
    return result
def summarize(out,m):
    tab=[];cov=[];bound=[];rates=[];delta=[]
    for k,(x,y) in m.items():
        tab.append([k,len(x),len(y),x.mean(),y.mean(),np.median(x),np.median(y),min(x),max(x),min(y),max(y)])
        loo=[y.mean()-(x.sum()-u)/(len(x)-1)for u in x]+[(y.sum()-u)/(len(y)-1)-x.mean()for u in y]
        delta.append([k,y.mean()-x.mean(),min(loo),max(loo)])
    for i in (0,1):
        phase=2.5+i
        frac=sum(m[k][i] for k in ('wake_pct','NREM_pct','REM_pct'))
        cov.append([phase,len(frac),frac.mean(),min(frac),max(frac),max(abs(100-frac))])
        for a,b in itertools.product('CDE','UVZ'):
            x,y=np.sort(m[a][i]),np.sort(m[b][i])
            if len(x)!=len(y):continue
            # Mean percent time over a 120-minute recording, sharp marginal bounds.
            # No assumed correspondence of the recorded sequence across separate tables.
            bound.append([phase,a,b,len(x),x@y[::-1]/len(x)/1.2,x@y/len(x)/1.2])
        for a in ('C','D'):
            counts=m[a][i]
            assert np.all(counts==counts.round())
            n=len(counts)
            # If one count is missing, any one mouse can be removed from wake occupancy.
            v=m['wake_pct'][i]*1.2
            assert len(v)-n in (0,1)
            lo,hi=np.sort(v)[:n].sum(),np.sort(v)[-n:].sum()
            total=n*120;num=counts.sum()
            assert lo>0 and hi<total and num>n
            # Segments observed. At most one left and one right censor per window.
            rates.append([phase,a,n,num,lo,hi,lo/num,hi/num,
                          (num-n)/hi,num/lo,(num-n)/(total-lo),num/(total-hi)])
    save(out/'state255.tsv','column n_L n_H mean_L mean_H median_L median_H min_L max_L min_H max_H',tab)
    save(out/'delta255.tsv','column mean_H_minus_L one_omission_min one_omission_max',delta)
    save(out/'total255.tsv','mM n mean_pct min_pct max_pct max_abs_deviation_rows_not_linked',cov)
    save(out/'bounds255.tsv','mM count duration n min_implied_pct max_implied_pct',bound)
    save(out/'rate255.tsv','mM count_as_wake n segments occupied_min_lo occupied_min_hi min_per_segment_lo min_per_segment_hi exits_per_wake_min_lo exits_per_wake_min_hi entries_per_other_min_lo entries_per_other_min_hi',rates)
if __name__=='__main__':summarize(Path(sys.argv[2]),read(Path(sys.argv[1])))
