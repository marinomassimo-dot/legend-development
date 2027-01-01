"""Public marker reference stress test. See plan370.md. From root run panel370.py CACHE OUT."""
import sys

if __name__ == "__main__":
    if any(arg in ("-h", "--help") for arg in sys.argv[1:]):
        print(__doc__)
        raise SystemExit(0)
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)

import re,csv,gzip,numpy as np,hashlib,itertools
from pathlib import Path
from collections import defaultdict, Counter
from location369 import read,save
from tissue176 import readtissue
from variant178 import counts,REGIONS,labels

CHANNELS='KCNJ8 ABCC9 KCNJ11 ABCC8'.split()
TARGET=CHANNELS+'ADORA2A ADORA1 KCNQ5 KCNMA1 CTH MPST SQOR SLC2A1'.split()
FIXED={'pericyte':['PDGFRB','RGS5','CSPG4'],'endothelial':['CLDN5','PECAM1','ESAM','KDR'],
       'contractile':['ACTA2','MYH11','TAGLN','CNN1']}
def learn(cache,out):
    d,h,m,p,z,b=read(cache,True)
    ns=Counter(g.upper() for g in d)
    keys=sorted(g for g in d if ns[g.upper()]==1)
    x=np.array([d[k] for k in keys])
    sets={'pc':h=='PC','sm':np.isin(h,['aSMC','aaSMC','vSMC']),'ec':np.isin(h,['capilEC','aEC','vEC','EC1','EC2','EC3'])}
    mice=sorted(set(m[sets['pc']]))
    assert len(mice)==2
    # EC sources are different from the two main PC preparations. All EC labels are used
    # only as a screen against high endothelial abundance. Validation below is held-out mural.
    def cpm(flag):
        return x[:,flag].sum(1)*1e6/z[flag].sum()
    ec=cpm(sets['ec'])
    panel={}
    table=[]
    for j,u in enumerate(mice):
        cell=sets['pc']&(m==u)
        sm=sets['sm']&(m==u)
        pc=cpm(cell)
        muscle=cpm(sm)
        depth=(x[:,cell]>0).mean(1)
        ranking=pc/(np.maximum(muscle,ec)+1)
        rank=sorted((i for i,k in enumerate(keys) if depth[i]>=.25 and pc[i]>=25 and not k.upper().startswith(('KCN','ABCC','ADORA','GM','MT-','RIK')) and k.upper() not in TARGET),key=lambda i:(-ranking[i],keys[i]))
        g='from'+str(1+j)
        panel[g]=[keys[i].upper() for i in rank[:10]]
        check=[cpm((m!=u)&(h==group)) for group in ('PC','aSMC','aaSMC','vSMC')]
        for i in rank[:10]+[i for i,k in enumerate(keys) if k.upper() in CHANNELS+FIXED['pericyte']]:
            table.append([g,keys[i].upper(),int(i in rank[:10]),*[round(float(k[i]),5) for k in [depth,pc,muscle,ec,ranking,*check]]])
    panel['common']=sorted(set.intersection(*map(set,panel.values())))
    save(out/'source370.tsv','training gene selected frequency pc sm ec score pc_test aSMC_test aaSMC_test vSMC_test',table)
    return {**panel,**FIXED}

def arrays(cache):
    for line in Path(__file__).with_suffix('.sha256').read_text().splitlines():
        h,n=line.split()
        assert hashlib.sha256((cache/n).read_bytes()).hexdigest()==h,n
    with gzip.open(cache/'GPL1261.annot.gz','rt') as f:
        for line in f:
            if line.startswith('!platform_table_begin'):break
        q=csv.DictReader(f,delimiter='\t',quoting=csv.QUOTE_NONE)
        ann={}
        for d in q:
            if d['ID'].startswith('!'):break
            key=d['Gene symbol']
            if re.fullmatch('[A-Za-z0-9._-]+',key or '') and key!='---':
                assert d['ID'] not in ann
                ann[d['ID']]=key.upper()
    with gzip.open(cache/'GSE15892_series_matrix.txt.gz','rt')as f:
        for line in f:
            if line.startswith('!Sample_title'):title=next(csv.reader([line],delimiter='\t'))[1:]
            if line.startswith('!series_matrix_table_begin'):break
        q=csv.reader(f,delimiter='\t')
        header=next(q)
        assert len(header)==len(title)+1
        data=defaultdict(list)
        for r in q:
            if r[0].startswith('!'):break
            if r[0] in ann:
                data[ann[r[0]]].append(np.array(r[1:],float))
    for label in ('ret','cerebrum','cerebellum'):
        ix=np.array([t.startswith('pdgfbret/') if label=='ret'else t.startswith(('R26P','Tie2Cre'))and '('+label+')'in t for t in title])
        c=np.array([t.startswith(('pdgfbret/+','R26P')) for t in title])[ix]
        assert len(c)==8 and c.sum()==4
        probes={g:np.stack(v)[:,ix] for g,v in data.items()}
        yield 'GSE15892-'+label,'GCRMA',{g:2**np.median(v,axis=0) for g,v in probes.items()},c,np.zeros(len(c)),probes

def contrasts(genes,cache):
    yield from arrays(cache)
    for study,unit,y,c,mat in readtissue(genes+['SQRDL']):
        yield study,unit,y,c,np.zeros(len(c)),{}
    names,t=counts()
    for r in REGIONS:
        keep=np.array([i.startswith(r+'_')for i in names])
        mut,sex,w,j=labels(np.array(names)[keep])
        yield 'GSE215425-'+r,'counts',{g:v[keep]for g,v in t.items()},~mut,sex,{}

def effect(x,c,s):
    return np.mean([x[(s==k)&~c].mean()-x[(s==k)&c].mean() for k in set(s)])

def weights(c,s):
    rows=[]
    for ix in [np.ones(len(c),bool),*~np.eye(len(c),dtype=bool)]:
        if all(np.any(ix&(c==g)&(s==k)) for k in set(s) for g in [True,False]):
            rows.append(np.array([effect(a[ix],c[ix],s[ix]) for a in np.eye(len(c))]))
    return np.array(rows)

def run(cache,out):
    panels=learn(cache,out)
    wanted=sorted(set(TARGET+sum(panels.values(),[])))
    results=[];components=[]
    for name,unit,d,c,s,probes in contrasts(wanted,cache):
        if ('SQOR' not in d or not np.any(d['SQOR'])) and 'SQRDL'in d:d['SQOR']=d['SQRDL']
        observed={g:np.log2(d[g]) for g in wanted if g in d and min(d[g])>0}
        w=weights(c,s)
        rows=[name,unit,int(c.sum()),int((~c).sum())]
        for g in wanted:
            p=probes.get(g,[])
            details=[2**(k @ w[0]) for k in p]
            stats=[round(float(t),6) for t in [min(d[g]),max(d[g]),2**(observed[g]@w[0])]] if g in observed else ['NA']*3
            components.append([*rows,g,int(g in observed),*stats,len(p),round(min(details),6) if details else 'NA',round(max(details),6) if details else 'NA'])
        for key,gs in panels.items():
            present=[g for g in gs if g in observed]
            vals=[*rows,key,len(gs),len(present)]
            if len(present)<3:
                results.append([*vals,'NA','NA',0,'NA','NA','NA','NA','NA'])
                continue
            base=np.stack([observed[g]for g in present])
            for target in TARGET+['vascular','neuronal']:
                group={'vascular':CHANNELS[:2],'neuronal':CHANNELS[2:]}.get(target,[target])
                if not all(g in observed for g in group):continue
                t=np.mean([observed[g] for g in group],axis=0)
                relative=2**(w@(t-base.mean(axis=0)))
                loo=[2**(w[0]@(t-np.delete(base,i,axis=0).mean(axis=0))) for i in range(len(base))]
                results.append([*vals,target,round(relative[0],6),len(w)-1,*[round(float(z),6) for z in [min(relative[1:],default=np.nan),max(relative[1:],default=np.nan),min(loo),max(loo),2**(w[0]@base.mean(0))]]])
    pre='study unit ctrl loss '
    save(out/'marginal370.tsv',pre+'gene included minimum maximum raw_ratio probes min_ratio max_ratio',components)
    save(out/'panel370.tsv',pre+'panel total usable target ratio omissions low high gene_low gene_high reference_ratio',results)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
