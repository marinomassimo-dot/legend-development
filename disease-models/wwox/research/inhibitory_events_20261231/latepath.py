"""Preserve stimulus identities for two three-cell mouse pathways. Recovery gaps in ms."""
from neighbor import read
from choices import rows
from ordinals import save
from pathlib import Path
from statistics import median
import sys
def run(out):
    dst=[];tot=[]
    for mid,tar in [(16650,16656),(22821,22822)]:
        m,e=read(mid),read(tar)
        a,b=[{(p[0],p[2]):p for p in d['response']} for d in [m,e]]
        t,=[r for r in e['routes'] if r[14]==mid]
        for x in rows(out/'relay_times.tsv'):
            if int(x['middle'])!=mid or x['strict']!='1' or x['next_ms']=='NA':continue
            rec=int(x['rec']);p=int(x['in_pair'])
            u,=[r for r in m['routes']if r[2]==p]
            assert u[13]==t[12] and u[12]==0 and u[13]==1
            q={(v[3],v[7]):v for v in m['pulses'] if v[0]==rec}
            assert q=={(v[3],v[7]):v for v in e['pulses']if v[0]==rec}
            onset=q[0,8][9]
            y=min((v for v in q.values() if v[3]==1 and v[9]>onset),key=lambda r:r[9])
            lag=round((y[9]-onset)*1000,3)
            assert lag==float(x['next_ms'])
            seen=[v for v in q.values() if v[3]==0 and v[9]<y[9]]
            f=a[p,q[0,8][6]]
            g=b.get((t[2],y[6]))
            ok=int(bool(g and g[5]=='ic' and g[10] and g[11]!=None))
            dst.append([u[1],rec,int(float(x['gap'])),mid,tar,p,t[2],y[7]+1,lag,round(1000*(y[9]-max(v[9]for v in seen)),3),
                        len(seen),sum(v[12]==1 for v in seen),y[10]*1e12,y[12],1000*(y[13]-y[9])if y[13] else 'NA',-f[11]*1e6,int(g!=None),ok,-g[11]*1e6 if ok else 'NA'])
        for gap in (125,250,500,1000,4000):
            r=[v for v in dst if v[3]==mid and v[2]==gap]
            z=[v for v in r if v[-2]]
            tot.append([mid,gap,len(r),r[0][7],r[0][9],sum(v[11]==12 for v in r),sum(v[13]==1 for v in r),len(z),median(v[15]for v in z)if z else 'NA',median(v[-1]for v in z)if z else 'NA'])
    save(out/'latepath.tsv','slice sync gap middle end in_pair out_pair next_number from_probe from_last prior prior_spikes pA nspikes latency_ms input_uV observed usable output_uV',dst)
    save(out/'latepath_summary.tsv','middle gap n next_number from_last all12 spike1 valid median_in_uV median_out_uV',tot)
if __name__=='__main__':run(Path(sys.argv[1]))
