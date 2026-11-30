import gzip,itertools,sys,numpy as np
F='/home/desktop/legend-development/files/'
G='Cyp46a1 Nr1h2 Nr1h3 Apoe Abca1 Abcg1 Ldlr Srebf2 Myrf'.split()
t2g={};nover={}
for l in gzip.open(F+'reference_ensembl_r92/Mus_musculus.GRCm38.cdna.all.fa.gz','rt'):
    if l.startswith('>'):
        p=l[1:].split(); s=[x[12:] for x in p if x.startswith('gene_symbol:')]
        g=[x[5:] for x in p if x.startswith('gene:')][0]
        t2g[p[0]]=(s[0] if s else None,g); nover[p[0].split('.')[0]]=(s[0] if s else None,g)
def table(path):
    with gzip.open(path,'rt') as f:
        h=f.readline().rstrip('\n').split('\t'); rows=[l.rstrip('\n').split('\t') for l in f]
    return h,rows
def run(label,mat,cols,ctl,ko):
    idx=[cols.index(c) for c in ctl+ko]; n=len(idx); k=len(ko)
    for g in G:
        key=g if g in mat else g.upper()
        if key not in mat: print(label,g,'NOT FOUND'); continue
        x=mat[key][idx]; y=np.log2(x+1)
        obs=y[len(ctl):].mean()-y[:len(ctl)].mean()
        c=tot=0
        for s in itertools.combinations(range(n),k):
            m=np.zeros(n,bool); m[list(s)]=1
            d=y[m].mean()-y[~m].mean(); tot+=1; c+=abs(d)>=abs(obs)-1e-12
        print(f'| {label} | {g} | {len(ctl)}/{len(ko)} | {x[:len(ctl)].mean():.2f} | {x[len(ctl):].mean():.2f} | {obs:+.3f} | {c}/{tot} |')
for path,tag in [('geo/GSE158682/GSE158682_Wwox_neuronal_Del_Cortex_RNA_TPM_Table.txt.gz','cortex'),('geo/GSE158681/GSE158681_Wwox_mutant_Hippo_RNA_TPM_Table.txt.gz','hippo')]:
    h,rows=table(F+path); cols=h[3:]
    V=np.array([r[3:] for r in rows],float)
    mat={};ex=nv=un=0;unm=np.zeros(len(cols));ntx={}
    for r,v in zip(rows,V):
        t=r[0]
        if t in t2g: s=t2g[t][0];ex+=1
        elif t.split('.')[0] in nover: s=nover[t.split('.')[0]][0];nv+=1
        else: un+=1;unm+=v;continue
        if s is None: continue
        mat[s]=mat.get(s,0)+v; ntx[s]=ntx.get(s,0)+1
    print('##',tag,'rows',len(rows),'exact',ex,'noversion',nv,'unmapped',un)
    print('colsum',dict(zip(cols,V.sum(0).round())))
    print('unmapped TPM',dict(zip(cols,unm.round())))
    print('ntx',{g:ntx.get(g) for g in G})
    for g in G+['Wwox']: print(' val',g,list(zip(cols,mat[g].round(2).tolist())))
    pre=lambda p:[c for c in cols if c.startswith(p)]
    if tag=='cortex': run('cortex',mat,cols,pre('CRTX_S_Ctrl'),pre('CRTX_S_KO'))
    else:
        run('hippo S',mat,cols,pre('S_Ctrl'),pre('S_KO'))
        run('hippo N',mat,cols,pre('N_Ctrl'),pre('N_KO'))
        run('hippo KO/WT',mat,cols,pre('WT_'),pre('KO_'))
h,rows=table(F+'geo/GSE156243/GSE156243_CWT_2_CKO_4_Salmon_gene_count_table.txt.gz')
V=np.array([r[1:] for r in rows],float); cpm=V/V.sum(0)*1e6
mat={}
for r,v in zip(rows,cpm): mat[r[0]]=mat.get(r[0],0)+v
names=[r[0] for r in rows]
print('## organoid',h,'genes',len(rows),'dup names',len(names)-len(set(names)),'libsize',V.sum(0).round())
for g in G+['WWOX']: print(' val',g,mat.get(g.upper(),np.array([])).round(2).tolist())
run('organoid',mat,h[1:],['cwt1','cwt2'],['cko1','cko2','cko3','cko4'])
