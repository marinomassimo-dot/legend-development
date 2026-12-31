"""Audit triggered voltage means without template fitting or outcome-dependent sign selection."""
from pathlib import Path
import numpy as np
from collections import defaultdict
import sys,os,json
from choices import rows
from ordinals import save
from quietraw import selection
from quiet import pairs
spans=[('response',3,10),('early',2,5),('late',10,16),('baseline',-10,-2),('proximal',-6,-1)]
def trace(x,r):
    hz=r['rate'];k=round(.11*hz)
    def ix(t):return k+round(hz*t/1000)
    def wind(ch,l,h):return x[:,ch,ix(l):ix(h)].astype(float)
    out={}
    for i,tag in [(0,'first'),(7,'eight'),(8,'probe')]:
        u=wind(0,-.5,1.3)[i]
        out[tag+'_peak']=u.max()
        out[tag+'_rise']=np.diff(u).max()*hz/1000
        out[tag+'_latency']=1e3*(r['ts'][i]-r['on'][i])
        out[tag+'_dc']=np.ptp(wind(3,-10,16)[i])
        out[tag+'_ref']=wind(1,-10,-2)[i].mean()
        for shift in ([0] if tag=='eight'else [0,-40,-80]):
            v={name:wind(1,l+shift,h+shift)[i].mean()for name,l,h in spans}
            for w in ('response','early','late','near'):
                net=v['proximal' if w=='near'else 'baseline']-v['response'if w=='near'else w]
                out[tag+'_'+w+'_'+str(-shift)]=net*1000
    out['minimum_peak']=wind(0,-.5,1.3).max(axis=1).min()
    out['minimum_rise']=np.diff(wind(0,-.5,1.3),axis=1).max(axis=1).min()*hz/1000
    out['max_dc']=np.ptp(wind(3,-10,16),axis=1).max()
    out['sham_dc']=np.ptp(wind(3,-90,16)[[0,8]],axis=1).max()
    out['pre_sender_dc']=np.ptp(wind(2,-90,-10)[[0,8]],axis=1).max()
    assert np.isfinite(list(out.values())).all()
    return out
def fetch(dest,partial=False):
    base=Path(os.environ['A'])/'quiet';result={};prov=[]
    ss=selection()
    for name,lst in sorted(ss.items()):
        meta=base/(name+'.json');p=base/(name+'.npz')
        if not meta.exists():
            if partial:continue
            raise FileNotFoundError(meta)
        audit=json.loads(meta.read_text())
        if not p.exists():
            prov.append([name,len(lst),audit.get('size','NA'),audit.get('etag','NA'),'NA',0,audit.get('skip',audit.get('error','unknown'))])
            continue
        assert audit['multipart8'] and audit['audit']['records']==len(lst)
        prov.append([name,len(lst),audit['size'],audit['etag'],audit['sha256'],1,'ok'])
        with np.load(p)as z:
            meta=json.loads(str(z['meta']))
            assert len(meta)==len(lst)
            for x,r in zip(lst,meta):
                assert all(x[k]==r[k]for k in x)
                code=(r['A'],r['rec'])
                assert code not in result
                result[code]=dict(exp=name,sweep=r['sweep'],hz=r['rate'],err=r['maxerr'],**trace(z['%s_%s'%code],r))
    tab=[]
    for r in rows(dest/'rec_self.tsv'):
        code=(int(r['A']),int(r['rec']))
        if code not in result:continue
        obs=result[code]
        tab.append(dict(**{k:r[k]for k in ['cls','slice','target','A','rec','gap','t','pv','hold']},**obs))
    assert len(tab)==len(result)
    save(dest/'quiet_provenance.tsv','experiment eligible bytes etag sha256 verified status',prov)
    if tab:
        save(dest/'voltage.tsv',' '.join(tab[0]),[list(x.values())for x in tab])
    return tab
def analyze(dest,tab):
    combo=[];agg=[]
    for cls in ('ex','in'):
        for cap in (float('inf'),60):
            q=defaultdict(list)
            for r in tab:
                if r['cls']!=cls:continue
                q[(r['slice'],r['target'],r['A']),float(r['gap'])==1000.].append(r)
            h=defaultdict(list)
            xs=[];nm=[];m=0
            for key,arm in sorted(q):
                if not arm or (key,False)not in q:continue
                a,b=(q[key,t]for t in (True,False))
                def tt(s):return np.array([[float(r['t'])]for r in s])
                i,j=pairs(tt(a),tt(b),cap)
                if not len(i):continue
                m+=1;d=[]
                for l,s in zip(i,j):
                    u,v=a[l],b[s]
                    z={k:float(u[k])-float(v[k])for k in u if k in ['t','hold']or k.startswith(('first_','eight_','probe_'))}
                    for w in ('response','early','late','near'):
                        for shift in (0,40,80):
                            label=w+'_'+str(shift)
                            z['adj_'+label]=z['probe_'+label]-z['first_'+label]
                        for w2 in ('probe','adj'):
                            z[w2+'_'+w+'_vsSham']=z[w2+'_'+w+'_0']-np.mean([z[w2+'_'+w+'_'+s] for s in ('40','80')])
                    combo.append([cls,cap,*key,u['rec'],v['rec'],u['t'],v['t']])
                    nm=list(z);d.append(list(z.values()))
                h[key[:2]].append(np.mean(d,0))
            g=defaultdict(list)
            for key,l in h.items():g[key[0]].append(np.mean(l,0))
            if not g:continue
            count=sum(v[0]==cls and v[1]==cap for v in combo)
            for key,l in g.items():xs.append(np.mean(l,0))
            for measure,vec in zip(nm,np.array(xs).T):
                omit=[np.median(np.delete(vec,i))for i in range(len(vec))]if len(vec)>1 else ['NA']
                agg.append([cls,cap,len(xs),len(h),m,count,measure,np.median(vec),np.mean(vec),sum(vec>0),min(omit),max(omit)])
    save(dest/'voltage_pairs.tsv','cls cap slice target pair long short long_s short_s',combo)
    save(dest/'voltage_summary.tsv','cls cap slices targets routes matched measure median mean positive omit_min omit_max',agg)
if __name__=='__main__':
    dest=Path(sys.argv[1])
    tab=fetch(dest,'partial'in sys.argv)
    if tab:analyze(dest,tab)
