"""Descriptive comparators matched using controls and external profiles only.
One row per other gene for transcript-share matching. No inference from counted genes."""
from iso import *
from mixture import read
from cargo import genes
import xlrd
def reference(cache,profile=False):
    # Old mm9 RefSeq assignments. Sum within symbol, mean by sample and class.
    x=defaultdict(list)
    for r in read('pure.tsv'):
        if r['context']=='WC':continue
        f=cache/(r['sample']+'.xls.gz')
        w=xlrd.open_workbook(file_contents=gzip.open(f,'rb').read(),on_demand=True)
        s=w.sheet_by_name('isoform FPKM');v=defaultdict(float)
        for i in range(1,s.nrows):
            g=s.cell_value(i,0)
            try:v[g]+=float(s.cell_value(i,2))
            except ValueError:raise
        assert abs(v['Atp6v0a1']-float(r['total']))<1e-5
        x[r['context']].append(v)
        w.release_resources()
    assert len(x)==7 and all(len(a)==2 for a in x.values())
    genes0=set.intersection(*(set(b)for a in x.values() for b in a))
    vals={g:[sum(b[g] for b in a)/len(a) for a in x.values()]for g in genes0}
    assert list(x)[1]=='Neuron'
    if profile:return list(x),{g:np.array(v)/sum(v) for g,v in vals.items() if min(v)>=0 and sum(v)>0}
    return {g:v[1]/sum(v) for g,v in vals.items() if min(v)>=0 and sum(v)>0}
def coding(root):
    path=root/'coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz'
    ok={};gids=defaultdict(set)
    with gzip.open(path,'rt')as f:
        for l in f:
            if '\ttranscript\t' not in l or 'gene_name "' not in l or 'transcript_biotype "protein_coding"' not in l:continue
            if 'cds_start_NF' in l or 'cds_end_NF' in l:continue
            a=dict(re.findall(r'(\w+) "([^"]+)"',l.split('\t')[-1]))
            g=a['gene_name'];gids[g].add(a['gene_id'])
            ok[a['transcript_id']+'.'+a['transcript_version']]=g
    return {t:g for t,g in ok.items()if len(gids[g])==1}
def table(root,acc,tx):
    m=defaultdict(dict)
    with gzip.open(next((root/'geo'/acc).glob('*TPM_Table.txt.gz')),'rt')as f:
        it=csv.reader(f,delimiter='\t');names=next(it)[3:]
        for r in it:
            t=r[0]
            if t in tx:m[tx[t]][t]=(float(r[1]),np.array(r[3:],float))
    return m,names
def make(m,ref,c,k):
    whole=[];parts=[]
    for g,d in sorted(m.items()):
        if g not in ref:continue
        y=np.stack([a for l,a in d.values()])
        x=y.sum(0)
        if min(x[c])<=0:continue
        leng=np.array([l for l,a in d.values()])
        avg=x[c].mean();ml=(leng@y[:,c]).sum()/x[c].sum()
        if ml<=0:continue
        def logeffect():
            return np.log2(x[k]).mean()-np.log2(x[c]).mean() if min(x[k])>0 else -np.inf
        whole.append((g,'-',avg,ml,ref[g],len(d),0.,logeffect()))
        if len(d)<2 or min(x[k])<=0:continue
        for t,(l,a) in sorted(d.items()):
            share=np.divide(a,x,out=np.full_like(a,np.nan),where=x>0)
            if l<=0 or min(share[c])<=0 or max(share[c])>=1:continue
            parts.append((g,t,avg,l,ref[g],len(d),share[c].mean(),share[k].mean()-share[c].mean()))
    return whole,parts
def match(data,queries,site,typ):
    a=np.array([r[2:] for r in data])
    # One unit of distance = twofold in TPM, length or path count, 0.20 class fraction, 0.10 initial share.
    metric=np.c_[np.log2(a[:,0]),np.log2(a[:,1]),a[:,2]/.20,np.log2(a[:,3]),a[:,4]/.10]
    for g in queries:
        t='ENSMUST00000044721.12' if typ=='path' else '-'
        ii=[i for i,r in enumerate(data) if r[:2]==(g,t)]
        if not ii:
            print('not represented',site,typ,g)
            continue
        i,=ii
        for mode,cols in [('full',[0,1,2,3,4]),('simple',[0,1,4])]:
            dist=np.linalg.norm(metric[:,cols]-metric[i,cols],axis=1)
            use=[];seen=set(genes)
            for j in np.argsort(dist,kind='stable'):
                gene=data[j][0]
                if gene in seen:continue
                seen.add(gene);use.append(j)
                if len(use)==100:break
            for n in [20,50,100]:
                idx=use[:n];assert len(idx)==n
                x=a[idx,-1];d=a[i,-1]
                results.append([site,typ,g,mode,n,*a[i],dist[idx].max(),np.median(x),d-np.median(x),sum(x<=d),sum(np.isneginf(x)),*np.median(a[idx,:-1],axis=0)])
            if mode=='full' and (g=='Atp6v0a1' or site=='Syn_H'):
                for j in use[:20]:matches.append([site,typ,g,*data[j],dist[j]])
def run(root,cache):
    tx=coding(root);ref=reference(cache/'ref')
    for acc,groups in [('GSE158681',['Syn_H','Nestin_H','global_H']),('GSE158682',['Syn_C'])]:
        m,names=table(root,acc,tx)
        for site in groups:
            samples=[r['sample'] for r in read('a1_tpm.tsv') if r['group']==site and r['category']=='total']
            c=[names.index(n) for n in samples if 'Ctrl' in n or n.startswith('WT')]
            k=[names.index(n) for n in samples if 'KO' in n]
            whole,parts=make(m,ref,c,k)
            for kind,data,q in [('gene',whole,genes),('path',parts,['Atp6v0a1'])]:
                match(data,q,site,kind)
    save('neighborhood.tsv','site kind gene mode n TPM bp neuron paths frac change distance median excess lower_equal zeroK med_TPM med_bp med_neuron med_paths med_frac',results)
    save('neighbors.tsv','site kind gene neighbor transcript TPM bp neuron paths frac change distance',matches)
results=[];matches=[]
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
