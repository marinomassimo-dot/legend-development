"""Public untreated WWOX RNA. Sensitivity to cell definition and per-gene support."""
import csv, gzip, hashlib, sys
from pathlib import Path
from collections import defaultdict
import numpy as np

P = Path(__file__).parent
genes = """Ggt1 Ggt5 Anpep Dpep1 Slc1a1 Arl6ip5 Slc1a4 Slc7a11 Slc15a2 Slc6a9
Gclc Gclm Gss Gsr Gpx1 Abcc1 Slc25a39 Slc25a40 Ctns Mfsd12 Lamp1 Lamp2 Rab5a
Rab7 Ctsb Ctsd Atp6v1a Chac1 Chac2 Ggct""".split()
tags = dict(ex="Slc17a7 Camk2a Satb2", inh="Gad1 Gad2 Slc32a1", ol="Olig2 Sox10",
            ast="Aqp4 Aldh1l1 Slc1a2", alt="Gja1 Slc1a3 Glul Sox9 Aldoc S100b Itpr2 Gpc5",
            vas="Cldn5 Flt1 Kdr Pecam1 Esam Slco1a4 Rgs5 Pdgfrb Abcc9 Kcnj8 Acta2",
            im="C1qa Cx3cr1 Tyrobp", pl="Ttr Aqp1 Foxj1 Kl", early="Dcx Sox11",
            react="Gfap Vim Serpina3n C3 Lcn2", sub="Calb1 Prox1 Wfs1 Grik4",
            subI="Sst Pvalb Vip Reln")
def save(name, cols, rows):
    with (P/(name+'.tsv')).open('w') as f:
        w=csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(cols.split())
        w.writerows(rows)

def read(root,arm,files):
    def source(ext):
        p=root/'geo/GSE158684'/('GSE158684_'+arm+'_filtered_'+ext+'.gz')
        files.append([p.name,hashlib.sha256(p.read_bytes()).hexdigest()])
        return gzip.open(p,'rt')
    with source('features.tsv') as f:
        features=[r.split('\t')[1] for r in f]
    want=set(genes+' '.join(tags.values()).split())
    assert all(features.count(g)==1 for g in want),[g for g in want if features.count(g)!=1]
    with source('matrix.mtx') as f:
        nf,n,k=map(int,next(l for l in f if not l.startswith('%')).split())
        a=np.fromstring(f.read(),dtype=int,sep=' ').reshape(-1,3)
    assert nf==len(features) and k==len(a)
    depth=np.bincount(a[:,1]-1,weights=a[:,2],minlength=n)
    ids={features.index(g)+1:g for g in want}
    sel=a[np.isin(a[:,0],list(ids))]
    m={}
    for i,g in ids.items():
        b=sel[sel[:,0]==i]
        m[g]=np.bincount(b[:,1]-1,weights=b[:,2],minlength=n)
    hits={t:sum((m[g]>0).astype(int) for g in v.split()) for t,v in tags.items()}
    return depth,m,hits

def strata(data,cell,mode):
    d,m,h=data
    ok=(d>=500)
    state=[]
    clean=(h['vas']+h['im']==0)&(h['pl']<2)
    if cell=='ast':
        count=h['ast']+h['alt']
        ok &= (count>=3)&clean&(h['ex']+h['inh']+h['ol']==0)
        state=[h['react']>0,count>=5]
        if mode=='strict':
            ok &= (h['ast']>=1)&(h['alt']>=1)&(h['pl']==0)
    else:
        other='inh' if cell=='ex' else 'ex'
        ok &= (h[cell]>=2)&(h[other]+h['ast']+h['ol']==0)
        state=[h['early']>0]+[m[g]>0 for g in tags['sub' if cell=='ex' else 'subI'].split()]
        if mode=='strict':
            ok &= clean&(h['alt']==0)
    if mode in ('balance','depthTtr'):
        state=([m['Ttr']>0] if mode=='depthTtr' else state+[m['Ttr']>0])
    if mode=='noPlex':
        ok &= h['pl']==0
    if mode=='noTtr':
        ok &= m['Ttr']==0
    if mode=='noMix':
        ok &= (h['vas']+h['im']+h['pl']==0)
    bins=defaultdict(list)
    for i in np.flatnonzero(ok):
        bins[(int(2*np.log2(d[i]/500)),)+tuple(int(x[i]) for x in state if mode!='depth')].append(i)
    return bins

def safe(x,y):
    return round(float(x/y),5) if y>0 else 'NA'

def compare(arms,cell,mode):
    if mode=='subtract':
        arms=[(d-m['Ttr'],m,h) for d,m,h in arms]
    bins=[strata(a,cell,mode) for a in arms]
    keys=sorted(set(bins[0])&set(bins[1]))
    mass=np.array([min(len(b[k]) for b in bins) for k in keys])
    if mass.sum()==0:
        print('No overlap', cell, mode, [sum(map(len,b.values())) for b in bins])
        return
    values=[]; counts=[]
    for b,(d,m,h) in zip(bins,arms):
        I=np.concatenate([b[k] for k in keys])
        x=np.column_stack([m[g] for g in genes]+[d])
        counts.append((len(I),x[I].sum(axis=0).astype(int),(x[I]>0).sum(axis=0)))
        values.append(np.stack([x[b[k]].mean(axis=0) for k in keys])*mass[:,None])
    v=np.stack(values)
    def rate(x,j):
        return safe(x[1,j]*x[0,-1],x[0,j]*x[1,-1])
    for j,g in enumerate(genes):
        omit=[rate(np.delete(v,i,axis=1).sum(axis=1),j) for i in range(len(keys))]
        good=[a for a in omit if a!='NA']
        yield [cell,mode,g,len(keys),mass.sum(),*[row[0] for row in counts],
               *[row[1][j] for row in counts],*[row[2][j] for row in counts],
               *[row[1][-1] for row in counts],rate(v.sum(axis=1),j),
               min(good,default='NA'),max(good,default='NA'),len(good)]
def human(root,files):
    p,=(root/'geo/GSE156243').glob('*count_table.txt.gz')
    files.append([p.name,hashlib.sha256(p.read_bytes()).hexdigest()])
    with gzip.open(p,'rt') as f:
        r=csv.reader(f,delimiter='\t')
        labels=next(r)[1:]
        total=np.zeros(len(labels))
        z=defaultdict(lambda:np.zeros(len(labels)))
        for row in r:
            x=np.array(row[1:],float)
            total+=x
            z[row[0]]+=x
    c=[i for i,l in enumerate(labels) if l.startswith('cwt')]
    k=[i for i,l in enumerate(labels) if l.startswith('cko')]
    assert len(c)==2 and len(k)==4
    rows=[]
    for g in genes:
        name='RAB7A' if g=='Rab7' else g.upper()
        if name not in z:continue
        y=z[name]*1e6/total
        def avg(ix,drop):
            return np.mean([y[i] for i in ix if i!=drop])
        eff=[safe(avg(k,i),avg(c,i)) for i in [-1]+c+k]
        valid=[x for x in eff[1:] if x!='NA']
        rows.append([name,*y[c+k].round(5),*eff[:1],min(valid,default='NA'),max(valid,default='NA'),len(valid)])
    save('organoids','gene '+' '.join(labels[i] for i in c+k)+' ratio omitMin omitMax finite',rows)

if __name__=='__main__':
    root=Path(sys.argv[1])
    files=[]
    arms=[read(root,arm,files) for arm in ['ctrl','ko']]
    details=[]
    for arm,a in enumerate(arms):
        d,m,h=a
        for cell in ['ast','ex','inh']:
            b=strata(a,cell,'final')
            shared=set(b)&set(strata(arms[1-arm],cell,'final'))
            I=np.concatenate([b[i] for i in sorted(shared)])
            for label,flag in [('all',d>0),('Ttr',m['Ttr']>0),('plex',h['pl']>=1),('multiPlex',h['pl']>=2),('vas',h['vas']>=1),('alt',h['alt']>=1)]:
                idx=I[flag[I]]
                details.append([arm,cell,label,len(idx),int((m['Slc15a2'][idx]>0).sum()),int(m['Slc15a2'][idx].sum()),int(m['Gss'][idx].sum())])
    save('mixture','arm gate marker nuclei positive_pept2 UMI_pept2 UMI_gss',details)
    save('cells','gate model gene bins mass nC nK uC uK hitC hitK totalC totalK ratio omitMin omitMax finite',
         [r for cell in ['ex','inh','ast'] for mode in ['final','depth','strict','noPlex','noTtr','noMix','balance','depthTtr','subtract'] for r in compare(arms,cell,mode)])
    human(root,files)
    save('inputs','file sha256',files)
