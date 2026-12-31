"""Public mouse Kv2–VAP comparison. Run from repository root as in 388. TRAP GTF NUC OUT."""
from immune388 import *
from local388 import read,blocks
from trap390 import source
from collections import defaultdict, Counter
import hashlib
main='KCNB1 KCNB2 VAPA VAPB STX1A STX1B AMIGO1 KCNS3 KCNC1 ATP2A2 RYR2 MPC2 SYT2'.split()
refs={'neural':'SYN1 SYT1 SNAP25 RBFOX3','ER':'CANX CALR SEC61A1 HSPA5','bouton':'SYP STX1A VAMP2 SYN1','maturity':'PVALB KCNC1 SYT2','inhib':'GAD1 GAD2 SLC32A1'}
def test(trap,gtf,q,out):
    need=set(main+' '.join(refs.values()).split())
    an=defaultdict(list)
    assert hashlib.sha256(gtf.read_bytes()).hexdigest()=='2d60a8dd1ce98c88dbd4419f40044ecd55f0faa644d2da233683f827641d4b6b'
    with gzip.open(gtf,'rt')as f:
        for l in f:
            if '\tCDS\t' not in l:continue
            u=l.split('\t'); k=re.search('gene_name "([^"]+)',u[8])
            if not k or k[1].upper() not in main:continue
            tid=re.search('transcript_id "([^"]+)',u[8])[1]
            an[tid].append((u[0],int(u[3]),int(u[4]),u[6]))
    items=[];trans=[]
    for study,c,data in design(pinned()[1],need):
        for kind in ('coding','all','longest'):
            d=defaultdict(lambda:np.zeros(len(c)))
            groups=defaultdict(list)
            for tid,(g,b,l,y)in data.items():
                length=sum(k-j+1 for ch,j,k,s in an[tid])
                if kind=='all'or b=='protein_coding':
                    groups[g].append((length,tid,y))
            for g,ar in groups.items():
                longest=max(z[0]for z in ar)
                for le,tid,y in ar:
                    if kind=='longest'and g in main and (not le or le!=longest):continue
                    d[g]+=y
                    if g in main and kind=='coding':
                        trans.append([study,g,tid,le,le==longest,np.mean(y[c]),np.mean(y[~c])])
            items.append((study,kind,c,None,dict(d)))
    _,raw=source(trap)
    for k,data in raw.items():items.append(('GSE223038',k,np.arange(8)>=4,None,data))
    names,z=counts()
    for r in REGIONS:
        sel=np.array([s.startswith(r+'_')for s in names]);m,sex,w,o=labels(np.array(names)[sel])
        items.append((r,'deposited',~m,sex,{g:z[g][sel] for g in need if g in z}))
    import immune388 as mod
    panels.clear();panels.update(refs);mod.interest=main
    rows=[];missing=[]
    for name,k,c,sex,d in items:
        rows.extend(analyze(name,k,d,c,sex))
        for g in sorted(need-set(d)):missing.append([name,k,g])
    dump(out/'complex391.tsv','study scale gene ref controls treated control_mean treated_mean control_min control_max treated_min treated_max ratio omissions low high',rows)
    dump(out/'coding391.tsv','study gene transcript CDS_nt longest mean_ctrl mean_treated',trans)
    dump(out/'absent391.tsv','study scale missing',missing)
    gs,idx,a,ko,hist=read(q)
    def hit(ls):return (a[[idx[k]for k in ls.split()]]>0).sum(0)
    inh=hit(blocks['inhib']);exc=hit(blocks['excit'])
    fast=hit('PVALB SYT2 KCNC1 KCNC2 ACAN')
    kv=hit('KCNB1 KCNB2')>0;vap=hit('VAPA VAPB')>0
    z=[]
    for arm,mask in [('ctrl',~ko),('del',ko)]:
        for name,c in [('all',mask),('Pvalb',hit('PVALB')>0),('fastI',(inh>=2)&(fast>=2)&(exc<2)),('inh',(inh>=2)&(exc<2)),('exc',(inh<2)&(exc>=2))]:
            sel=mask&c
            for g in main:
                assert hist[g]==1
                y=a[idx[g]]
                z.append([arm,name,g,sum(sel),int((y[sel]>0).sum()),y[sel].sum(),sum(sel&kv),sum(sel&vap),sum(sel&kv&vap),sum(sel&kv&vap&(y>0))])
    dump(out/'together391.tsv','arm type gene cells positive count kv_any vap_any both both_with_gene',z)
if __name__=='__main__':test(*map(Path,sys.argv[1:]))
