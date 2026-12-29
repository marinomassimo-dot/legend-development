"""Reference counts by annotated transcript, not the authors' direct exon PSI.
python3 extract195.py IG1_CACHE 193_SCRATCH 195_CACHE OUTPUT.
"""
from cellage195 import *
def selected(ig):
    panel=annotated(ig)
    targets=set(g for k,g in panel)|{'ENSMUSG00000058975'}
    return panel,targets
def model(d,targets):
    paths=defaultdict(list); names={}
    with gzip.open(next(d.glob('gencode.vM21.annotation*.gz')),'rt')as f:
        for l in f:
            if '\texon\t' not in l:continue
            g=l.split('gene_id "')[1].split('.')[0]
            if g not in targets:continue
            t=l.split('transcript_id "')[1].split('.')[0]
            tag=l.split('transcript_name "')[1].split('"')[0]
            key=(g,tag)
            if key in names:assert names[key][0]==t
            names[key]=(t,'transcript_type "protein_coding"' in l)
            a=l.split('\t',6)
            paths[key].append((int(a[3]),int(a[4])))
    return names,paths
def loadmatrix(d,targets):
    rd=lambda f:gzip.open(d/(f+'.gz'),'rt')
    with rd('barcodes.tsv')as f: bar=[l.strip().split('::') for l in f]
    assert all(len(k)==6 for k in bar)
    with rd('features.tsv')as f:features=[(r[0].split('.')[0],r[1]) for r in csv.reader(f,delimiter='\t')]
    want=[(j,k) for j,k in enumerate(features,1) if k[0] in targets]
    keys=[k for j,k in want]
    assert len(set(keys))==len(keys)
    lut={str(j):i for i,(j,k) in enumerate(want)}
    matrix=np.zeros((len(want),len(bar)))
    with rd('matrix.mtx')as f:
        sizes=next(l for l in f if not l.startswith('%')).split()
        assert tuple(map(int,sizes[:2]))==(len(features),len(bar))
        for n,l in enumerate(f,1):
            t,_,other=l.partition(' ')
            if t not in lut:continue
            col,value=other.split()
            matrix[lut[t],int(col)-1]+=float(value)
        assert n==int(sizes[2])
    return np.array(bar),keys,matrix
def feature(ig,d,out):
    check(ig,'ig1.sha256')
    check(d,'long195.sha256')
    check(d,'model195.sha256')
    panel,targets=selected(ig)
    names,paths=model(d,targets)
    bar,k,mat=loadmatrix(d,targets)
    lookup=defaultdict(list)
    for i,(g,t) in enumerate(k):lookup[g].append(i)
    print('aggregate entries',len(k),'transcript name matches',sum(x in names for x in k))
    meta=[];arr=[]
    for gene,key,(exon,gid) in zip(list(genes)+['Kcnc1'],list(ids)+['b_tail'],panel+[('chr7_46435158_46435346_+','ENSMUSG00000058975')]):
        a,b=map(int,exon.split('_')[1:3])
        # Include the exact alternative exon or span its full coordinates within an intron.
        total=mat[lookup[gid]].sum(0)
        pair=[[],[]]
        for j in lookup[gid]:
            if k[j] not in names or not names[k[j]][1]: continue
            ps=sorted(paths[k[j]])
            if (a,b) in ps: pair[0].append(j)
            elif any(x[1]<a and y[0]>b for x,y in zip(ps,ps[1:])): pair[1].append(j)
            elif gene=='Kcnc1' and names[k[j]][0]=='ENSMUST00000025202':pair[1].append(j)
        # Kcnc1 is a terminal event. Retain the two specific model paths only.
        if gene=='Kcnc1':
            for j,tid in enumerate(['ENSMUST00000160433','ENSMUST00000025202']):
                assert len(pair[j])==1 and names[k[pair[j][0]]][0]==tid
        meta.append([gene,key,exon,gid,*[','.join(k[l][1] for l in c) or 'NA' for c in pair],len(lookup[gid])])
        arr.append([mat[u].sum(0) for u in pair]+[total])
    save(out,'modelmap','gene event exon geneID included excluded total_paths',meta)
    np.savez_compressed(d/'agg195.npz',labels=bar,counts=np.array(arr))
def demonstrate(d,out):
    z=np.load(d/'agg195.npz')
    meta=z['labels'];m=z['counts']
    focus=['Nptn','Gabrg2','Grin1','Atp2b3','Slc25a25','Kcnc1']
    rows=read('modelmap195.tsv')
    rr=[];ds=[]
    for i,r in enumerate(rows):
        if r['gene'] not in focus:continue
        name=r['gene']
        if name=='Grin1':name='N1' if r['exon'].startswith('chr2_25311343') else 'C1'
        for reg,ct in product(regs,cts):
            vs=[]
            for age in points:
                take=(meta[:,0]==age)&(meta[:,2]==reg)&(meta[:,4]==ct)
                mice=sorted(set(meta[take,1]))
                raw=np.stack([m[i][:,take&(meta[:,1]==s)].sum(1) for s in mice])
                assert len(mice)==2,(reg,age,ct,mice)
                f=fraction(raw[:,0],raw[:,1])
                n=raw[:,:2].sum(1)
                a,b,t=raw.sum(0)
                vs.append((f,n))
                rr.append([name,reg,ct,age,*n,*f,a,b,t,(a+b)/t if t else np.nan])
            e,l=vs[:2]
            dif=(l[0][:,None]-e[0][None,:]).ravel()
            ds.append([name,reg,ct,min(np.r_[e[1],l[1]]),l[0].mean()-e[0].mean(),dif.min(),dif.max()])
    save(out,'agg','event region type age support1 support2 share1 share2 incl excl gene coverage',rr)
    save(out,'band','event region type min_mass P21_minus_P14 min_pair max_pair',ds)
if __name__=='__main__':
    ig,scratch,d,out=map(Path,sys.argv[1:])
    feature(ig,d,out)
    demonstrate(d,out)
