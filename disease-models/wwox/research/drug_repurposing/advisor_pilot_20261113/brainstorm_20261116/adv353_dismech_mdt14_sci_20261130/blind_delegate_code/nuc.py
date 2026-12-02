import gzip,numpy as np
F='/home/desktop/legend-development/files/geo/GSE158684/GSE158684_'
G='Cyp46a1 Nr1h2 Nr1h3 Apoe Abca1 Abcg1 Ldlr Srebf2 Myrf'.split()
M={'glut':['Slc17a7','Slc17a6','Neurod6','Satb2','Prox1'],
'inh':['Gad1','Gad2','Slc32a1'],
'astro':['Aqp4','Gja1','Aldh1l1','Agt','Slc4a4'],
'OPC':['Pdgfra','Cspg4','Vcan'],
'COP/NFOL':['Bcas1','Enpp6','Bmp4','Tcf7l2'],
'MOL':['Mog','Mobp','Mag','Opalin','Mbp','Plp1'],
'micro':['C1qa','Csf1r','Cx3cr1','P2ry12','Hexb']}
names=list(M)
ORDER=['excitatory','dentate granule','inhibitory','astrocyte','OPC','COP/NFOL','mature OL','microglia','unassigned']
for arm in ['ctrl','ko']:
    sym=[l.split('\t')[1] for l in gzip.open(F+arm+'_filtered_features.tsv.gz','rt')]
    with gzip.open(F+arm+'_filtered_matrix.mtx.gz','rt') as f:
        l=f.readline()
        while l.startswith('%'): l=f.readline()
        ng,nc,nz=map(int,l.split())
        a=np.loadtxt(f,dtype=np.int64) if False else np.array(f.read().split(),dtype=np.int64).reshape(-1,3)
    assert len(a)==nz and ng==len(sym)
    r,c,v=a[:,0]-1,a[:,1]-1,a[:,2]
    tot=np.bincount(c,weights=v,minlength=nc)
    want=sorted(set(G+['Wwox']+sum(M.values(),[])))
    X={}
    for g in want:
        i=[k for k,s in enumerate(sym) if s==g]
        if len(i)!=1: print('symbol',g,len(i))
        m=np.isin(r,i); X[g]=np.bincount(c[m],weights=v[m],minlength=nc)
    L={g:np.log1p(X[g]/tot*1e4) for g in want}
    det=np.array([sum(X[g]>0 for g in M[n]) for n in names])
    frac=det/np.array([[len(M[n])] for n in names])
    mean=np.array([np.mean([L[g] for g in M[n]],axis=0) for n in names])
    score=np.where(det>=2,frac,0)
    lab=[];ties=0
    for j in range(nc):
        s=score[:,j]
        if s.max()==0: lab.append('unassigned');continue
        w=np.flatnonzero(s>=s.max()-1e-12)
        if len(w)>1: ties+=1
        n=names[w[np.argmax(mean[w,j])]]
        lab.append({'glut':'dentate granule' if X['Prox1'][j]>0 else 'excitatory','inh':'inhibitory','astro':'astrocyte','MOL':'mature OL','micro':'microglia'}.get(n,n))
    lab=np.array(lab)
    nfeat=np.bincount(c,minlength=nc)
    print('##',arm,'nuclei',nc,'genes',ng,'median UMI',np.median(tot),'median genes',np.median(nfeat),'ties',ties)
    for k in ORDER+['all']:
        m=np.ones(nc,bool) if k=='all' else lab==k
        n=m.sum()
        print(f'| {k} | {arm} | {n} | '+' | '.join(f'{(X[g][m]>0).mean():.3f} / {L[g][m].mean():.3f}' if n else '-' for g in G)+f' |  umi {np.median(tot[m]) if n else 0} multiclass {((det[:,m]>=2).sum(0)>1).mean():.2f} Wwox {(X["Wwox"][m]>0).mean():.2f}')
