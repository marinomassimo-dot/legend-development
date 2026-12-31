"""Look for a late output beyond the fixed window, including prestimulus drift and database controls."""
from pathlib import Path
import numpy as np
from ordinals import save
from neighbor import read
from choices import rows
import json,sys,os
from scipy.stats import spearmanr
def run(out):
    folder=Path(os.environ['A'])/'relay'
    data={x['sync']:x for x in rows(out/'latepath.tsv')}
    raw={x['sync']:x for x in rows(out/'relayvolt.tsv')}
    seq=[];curves=[];agg=[]
    p={(r[0],r[3],r[2]):r for k in (16656,22822) for r in read(k)['response']}
    for f in sorted(folder.glob('*.json')):
        with np.load(f.with_suffix('.npz'))as q:
            for z in json.loads(str(q['meta'])):
                k=z['sync'];x=data[k];v=q[k].astype(float);fac=int(z['rate']/1000)
                c=raw[k]
                def window(a,b):return v[:,:,(110+a)*fac:(110+b)*fac]
                rr=read(int(x['middle']))
                yp,=[s for s in rr['pulses']if s[0]==int(k) and s[3]==1 and s[7]==int(x['next_number'])-1]
                g=p[int(x['out_pair']),int(k),yp[6]]
                extra=[-g[j]*1e6 if g[j]!=None else np.nan for j in (11,14,16,17)]
                seq.append([x['slice'],k,int(x['gap']),int(c['command']),int(x['next_number']),float(c['middle']),*extra])
                base=window(-10,-2).mean(2)
                for j in range(-95,15):
                    defl=1e3*(base-window(j,j+4).mean(2))
                    local=1e3*(window(j-13,j-5).mean(2)-window(j,j+4).mean(2))
                    curves.append([x['slice'],k,int(x['next_number']),j,*[a[i,b]for a in [defl,local]for i,b in [(8,1),(8,2),(9,2)]]])
    def med(x):return float(np.median(x)) if np.isfinite(x).all()else 'NA'
    pairs=[]
    for s in sorted({v[0]for v in seq}):
        for num in (1,9):
            chosen=[v for v in seq if v[0]==s and v[4]==num]
            inp=np.array([v[5]for v in chosen])
            fit=np.array([v[-4:]for v in chosen])
            controls=[med(x)for x in [*fit.T,fit[:,0]-fit[:,1],fit[:,2]-fit[:,3]]]
            path=[]
            for j in range(-95,15):
                w=[v for v in curves if v[0]==s and v[2]==num and v[3]==j]
                assert [v[1]for v in w]==[v[1]for v in chosen]
                d=np.array([v[4:]for v in w])
                path.append([j,*np.median(d,axis=0),spearmanr(inp,d[:,2]).statistic])
                agg.append([s,num,len(w),*path[-1]])
            a=np.array(path)
            for i,n in enumerate(['middle','direct','late']):
                post=a[(a[:,0]>=2)]
                prev=a[a[:,0]<=-15]
                j=post[:,1+i].argmax()
                pairs.append([s,num,n,len(chosen),*controls,post[j,0],post[j,i+1],np.median(post[:,i+1]),min(post[:,-1]),max(post[:,-1]),max(post[:,i+4]),max(prev[:,i+4]),sum(prev[:,i+4]>=max(post[:,i+4]))])
    save(out/'relaytime.tsv','slice pulse n start mid direct late mid_shift direct_shift late_shift rho_late',agg)
    save(out/'relayscale.tsv','slice pulse track n final_fit background alt_fit alt_background difference alt_difference peak_start peak median min_rho_late max_rho_late high_matched_pre high_shifted_pre shifted_ge',pairs)
if __name__=='__main__':run(Path(sys.argv[1]))
