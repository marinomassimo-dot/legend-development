"""Cross-model transfer screen. No assumption of cell fractions or proportional translation.
python3 panel200.py IG1_CACHE WORKBOOK_CACHE OUTPUT
"""
from general194 import *
from reader198 import tables
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def panels():
    p=Path(__file__).parent/'plan200.md'
    assert digest(p)=='35ddf1fc40187212f2ac6fb88d9a7992a5ef2f3767e5711b3a33ab758c2245f1'
    return {s.split(' · ')[0].split()[1]:s.split(' · ')[1].split()for s in p.read_text().splitlines()if s.startswith('- ')}
def proteome(d):
    sheets=dict(tables(d,'200.sha256'))
    raw,norm,contr=[sheets[k] for k in ('raw data','data normalized','Contrasts')]
    assert len(raw)==len(norm)==len(contr)==3603
    assert [norm[1][k]for k in 'HIJKDEFG']==[f'{g}~{i+1}'for g in ['Ctrl','cKO']for i in range(4)]
    values=defaultdict(list);published=defaultdict(list);xraw=defaultdict(list)
    for i,r in list(norm.items())[1:]:
        assert r['A']==raw[i]['A']==contr[i]['A']
        g=r['C']
        if not re.fullmatch('[a-zA-Z0-9._-]+',g):continue
        if not all(isinstance(z.get(k),float)for k in 'HIJKDEFG'for z in [r,raw[i]]):continue
        xx=np.array([r[k]for k in 'HIJKDEFG'])
        yy=np.array([raw[i][k]for k in 'HIJKDEFG'])
        assert min(yy)>0
        values[g].append(xx)
        xraw[g].append(np.log2(yy))
        published[g].append((r['A'],contr[i]['G'],contr[i]['N']))
    return values,xraw,published
def countRNA(cache):
    check(cache,'ig1.sha256')
    names={};comp={}
    with gzip.open(cache/'gtf.gz','rt')as f:
        for l in f:
            if '\ttranscript\t' not in l or 'gene_name "'not in l or 'transcript_biotype "protein_coding"'not in l:continue
            t=l.split('transcript_id "')[1].split('"')[0]
            names[t]=l.split('gene_name "')[1].split('"')[0]
            comp[t]=('cds_start_NF'not in l and 'cds_end_NF'not in l)
    for num in (1,2):
        with gzip.open(next(cache.glob('GSE15868'+str(num)+'*TPM*gz')),'rt')as f:
            rd=csv.reader(f,delimiter='\t')
            ids=next(rd)[3:]
            counts={r[0].split('.')[0]:np.array(r[3:],float) for r in rd if r[0].split('.')[0]in names}
        for scope in ('coding','complete'):
            g=defaultdict(lambda:np.zeros(len(ids)))
            for t,x in counts.items():
                if scope=='coding'or comp[t]:g[names[t]]+=x
            for key,(n,a,b) in models.items():
                if n!=num:continue
                assert all(('Ctrl'in ids[i]or'WT'in ids[i])for i in a)and all('KO'in ids[i]for i in b)
                yield key,scope,len(a),{s:np.log2(z[a+b])for s,z in g.items()if min(z[a+b])>0}
def run(cache,d,out):
    gs=panels();tgt=sum(gs.values(),[])
    p,r,a=proteome(d)
    proteins={g:h[0]for g,h in p.items()if len(h)==1}
    mean={g:np.mean(h,axis=0)for g,h in p.items()}
    y=np.stack([z[0]for g,z in r.items()if g in proteins])
    shift=np.median(y,axis=0)
    raw={g:z[0]-shift for g,z in r.items()if g in proteins}
    vals=[];joint=[];cmp=[];mt=[];group=[]
    for g in p:
        for xx,(entry,level,fdr)in zip(p[g],a[g]):
            re=xx[4:].mean()-xx[:4].mean()
            assert abs(re-level)<1e-8
            if g in tgt:vals.append([g,entry,len(p[g]),level,re,2**re,fdr])
    print('quantified',len(p),'unique',len(proteins),'panel',len(tgt))
    save(out,'proteins','gene id entries article_log2FC recomputed fold FDR',sorted(vals))
    def vector(q):
        return np.mean(np.stack(q),axis=0)
    def test(x,w):
        t=w@x;n=len(x)
        return [t[0],2**t[0],2**min(t[1:n+1]),2**max(t[1:n+1]),sum(abs(t[n+1:])>=abs(t[0])-1e-10),len(t[n+1:])]
    def refs(signals,allowed):
        v=lambda k:[g for g in gs[k]if g in allowed]
        rn={'unscaled':[],'myelin':v('Myelin'),'noMog':[g for g in v('Myelin')if g!='Mog'],'axon':v('Axonal')}
        return {key:(hl,vector([signals[k]for k in hl])if hl else 0)for key,hl in rn.items()}
    def summary(data,w):
        return {g:(w@z)[0]for g,z in data.items()}
    def background(key,signals,w):
        pair=gs['Proposed']
        if not set(pair)<=set(signals):return
        pool=sorted(set(signals)-set(tgt))
        base=np.stack([signals[g]for g in pool])
        vs=base.mean(1);df=base@w[0]
        u,b=pair
        obs=[signals[s]@w[0]for s in pair]
        for k in (25,50,100,200):
            i,j=[np.argsort(abs(vs-signals[s].mean()),kind='stable')[:k]for s in pair]
            mask=i[:,None]!=j[None,:]
            change=(df[i,None]+df[j][None,:])/2
            mt.append([key,k,*obs,int(mask.sum()),int((change[mask]<=np.mean(obs)).sum()),int(((df[i,None]<=obs[0])&(df[j][None,:]<=obs[1])&mask).sum()),np.median(change[mask])])
    for key,scope,m,data in [('Kir','unique',4,proteins),('Kir','aggregate',4,mean),('Kir','raw_median',4,raw),*countRNA(cache)]:
        common=set(mean if scope=='aggregate'else proteins)&set(data)
        n=len(next(iter(data.values())))
        w=diffmat(n,m)
        wp=diffmat(8,4)
        background(key+'_'+scope,data,w)
        pairs=refs(data,common)
        rp=refs(mean,common)
        for k,gl in gs.items():
            shared=[g for g in gl if g in common]
            group.append([key,scope,k,len(gl),len(shared),','.join(shared),','.join(g for g in gl if g not in shared)or'-'])
            if not shared:continue
            for tag,(sub,offset)in pairs.items():
                if k=='Myelin'and tag in ('myelin','noMog')or k=='Axonal'and tag=='axon':continue
                now=vector([data[g]for g in shared])-offset
                prot=vector([mean[g]for g in shared])-rp[tag][1]
                joint.append([key,scope,k,tag,len(shared),*test(now,w),*test(prot,wp)[:2]])
        for g in tgt:
            if g not in data:continue
            for tag,(sub,offset)in pairs.items():
                if g in sub:continue
                cmp.append([key,scope,g,tag,*test(data[g]-offset,w)])
    save(out,'matched','model neighbors GLUT1 MCT1 total as_low_mean both_as_low pair_median',mt)
    save(out,'common','model scale module planned shared included omitted',group)
    save(out,'module','model scale module reference shared log2 fold omit_min omit_max extreme labels corresponding_Kir_log2 corresponding_Kir_fold',joint)
    save(out,'univariate','model scale gene reference log2 fold omit_min omit_max extreme labels',cmp)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
