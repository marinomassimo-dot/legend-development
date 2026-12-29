"""Onset vs later output, 40 public cells, 2 detectors, no additional files downloaded.
Usage: python3 drive191.py M1 WAVE_CACHE OUT
"""
from window190 import *
def local(u,d='main'):
    x=timing(u,d)
    n=u['n']
    return np.sum(x<n/6),np.sum(x>=5*n/6)

def assay(w,criterion):
    if criterion=='both':return all(local(w,d)[1]==0 for d in ('main','zero'))
    return local(w,criterion)[1]==0

def task(src,cache,out):
    inputs=list(samples(src,cache))
    table=[];inc=[];span=[]
    for group in ('Pvalb','Sst'):
        sub=[r for r in inputs if r[0]==group]
        allrows=defaultdict(list)
        for f,k,m,e,w in sub:
            pos=[u for u in w if u['q']>0]
            rho=min(u['q']for u in pos if u['events'])
            peak=maximum(w)
            p=next(i for i,t in enumerate(pos)if t is peak)
            for d in ['main','zero','both']:
                fail=np.array([assay(u,d)for u in pos])
                seq=[j for j in range(p+1,len(pos)-2) if np.all(fail[j:j+3])]
                j=seq[0] if seq else None
                if j is not None:
                    u=pos[j]
                    inc.append([f,d,u['q'],u['q']/rho,u['q']-peak['q'],u['tail'],u['tail']-u['base'],
                       int(any(~fail[j+3:])),int(local(u)[0]>0),int(u['tail']>-30),int(u['tail']>-20)])
            settings={'max':peak['q'],'2x':rho*2,'3x':rho*3,'4x':rho*4,'6x':rho*6,
                      '200':200,'400':400,'600':600,'800':800}
            for setting,q in settings.items():
                u=next((x for x in pos if x['q']==q),None)
                if u is None:continue
                a,b=local(u,'main')
                c,h=local(u,'zero')
                allrows[setting].append([q,rho,q/rho,a,b,c,h,b==0,h==0,b+h==0,b==0 and a>0,
                    b+h==0 and u['tail']>-30,b+h==0 and u['tail']>-20,
                    u['tail'],u['tail']-u['base'],int(b==0 and h>0),int(b>0 and h==0)])
        for k,r in allrows.items():
            v=np.array(r)
            fail=(v[:,9]>0)
            table.append([group,k,len(r),*[med(t)for t in v[:,:7].T],
                          *[int(t.sum())for t in v[:,7:13].T],
                          med(v[fail,13]),med(v[~fail,13]),med(v[fail,14]),
                          *[int(t.sum())for t in v[:,15:].T]])
        for d in ('main','zero','both'):
            v=np.array([r[2:] for r in inc if r[0]==group and r[1]==d])
            span.append([group,d,len(v),len(sub)-len(v),*[med(a)for a in v[:,:5].T],
                         *[int(a.sum())for a in v[:,5:].T]])
    write_table(out/'drive191.tsv','family step n current rheobase relative first late first_0 late_0 no20 no0 both no20_with_initial no_both_above30 no_both_above20 failed_tail other_tail failed_delta only0 only20',table)
    write_table(out/'span191.tsv','family criterion observed unavailable current relative above_peak tail tail_shift later_return early above30 above20',span)
if __name__=='__main__':task(*map(Path,sys.argv[1:]))
