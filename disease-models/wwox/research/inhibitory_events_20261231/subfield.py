"""External mouse marker transfer. Do not equate origin of a transcript with terminal localization."""
from capture import *
from lineage import code
group=['DG','Mossy','CA3','CA2','CA1']
bins=np.array([0,0,1,2,2,3,4,4])
orig=['dg_d','dg_v','ca4','ca3_d','ca3_v','ca2','ca1_d','ca1_v']
test='Wwox Adora1 Grin2b Grin2a Grin1 Gria1 Gria2 Gabrd Gabra5 Gabrb2 Slc6a1 Slc6a11 Gja1 Gjb6 Slc1a2 Syt1 Snap25 Syn1 Hcn1 Kcnq2'.upper().split()
validation='Wfs1 Grik4 Prox1 C1ql2 Amigo2 Calb1 Dcx Sox11'.upper().split()
avoid=set((' '.join([*A.values(),*B.values(),extended,*targets,*test,*validation])).upper().split())
def external(src,nuc,genes):
    f=src/'GSE74985_mergedCount.txt.gz'
    assert hashlib.sha256(f.read_bytes()).hexdigest()=='fc092d3ecf4f556b538cf54aeace8fea27e21f186565c3c060cb0689413250db'
    with gzip.open(nuc/'GSE158684_ctrl_filtered_features.tsv.gz','rt') as h:
        names={r[0]:r[1].upper() for r in csv.reader(h,delimiter='\t')}
    counts=Counter(names.values())
    with gzip.open(f,'rt')as h:
        q=csv.reader(h,delimiter='\t')
        assert next(q)[1:]==[name+'_'+str(i) for name in orig for i in [1,2,3]]
        ids=[];data=[]
        for row in q:
            ids.append(row[0]);data.append([float(t)for t in row[1:]])
    m=np.array(data);norm=m/m.sum(0)*1e6
    label=np.array([names.get(i,'-') for i in ids])
    eligible=np.array([counts[u]==1 and u not in avoid and not u.startswith(('GM','MT-','RPL','RPS'))for u in label])
    ref=norm.reshape(-1,8,3).mean(2)
    rows=[];gd={}
    for i,c in enumerate(group):
        v=ref[:,bins==i].min(1);other=ref[:,bins!=i].max(1)
        ratio=(v+1)/(other+1)
        best=[k for k in np.argsort(-ratio,kind='stable') if eligible[k]and v[k]>=20 and ratio[k]>1][:60]
        gd[c]=[label[j]for j in best]
        for j,k in enumerate(best):
            rows.append(dict(cls=c,rank=j+1,gene=label[k],minimum=v[k],competitor=other[k],ratio=ratio[k]))
    assert len(set.union(*(set(v)for v in gd.values())))==sum(map(len,gd.values()))
    held=[]
    for gene in validation+test:
        idx=np.flatnonzero(label==gene)
        if len(idx)!=1:continue
        held.append(dict(gene=gene,**dict(zip(orig,ref[idx[0]]))))
    return gd,rows,held
def memberships(genes,z,L,gd,n,margin):
    hits=np.stack([(z[[genes.index(k)for k in gd[c][:n]]]>0).sum(0).A1 for c in group])
    win=np.array(group)[hits.argmax(0)]
    runner,score=np.sort(hits,axis=0)[-2:]
    ok=(L=='Exc')&(score>=2)&(score-runner>=margin)
    return np.where(ok,win,'unassigned'),score
def run(src,nuc,out):
    genes,z,g=load(nuc);d,X,h=arrays(genes,z)
    for k in test+validation:
        X[k]=z[genes.index(k)].toarray().ravel()
    gd,panels,ref=external(src,nuc,genes)
    L=dict(assign(h))['AB3']
    states=code(X['DCX']+X['SOX11'],X['CALB1'])
    qc=[];values=[]
    for n,margin in [(30,1),(15,1),(60,1),(30,2)]:
        lab,hits=memberships(genes,z,L,gd,n,margin)
        for u in group+['unassigned']:
            ok=(L=='Exc')&(lab==u)
            if not ok.any():continue
            for j in (0,1):
                take=ok&(g==j)
                if not take.any():continue
                qc.append(dict(top=n,margin=margin,cls=u,arm=j,n=int(take.sum()),mean_hits=hits[take].mean(),umi=d[take].mean(),
                       **{q:np.mean((X[q][take]>0).astype(float))for q in validation}))
            for tag,state in [('depth',0),('state',states),('burden',states*3+np.minimum(hits//3,2))]:
                _,w,t=weights(ok,d,g,5,state)
                if not t:continue
                for m in test:
                    r=[stats(X[m],d,(w>0)&(g==j),w) for j in (0,1)]
                    values.append(dict(top=n,margin=margin,cls=u,mode=tag,weight=t,gene=m,**combine(*r,['hit','positive','cpm'])))
    for k,seq in [('reference',ref),('markers',panels),('validation',qc),('contrasts',values)]:
        dump(out/('subfield_'+k+'.tsv'),[serial(r)for r in seq])
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
