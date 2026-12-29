"""Evaluate protein features compatible with public P17 Kcnc1 transcript estimates.
Use protein-coding CDS, GRCm38 release 92. Biotype and motif checks only.
"""
from iso181 import *
from pathlib import Path
import numpy as np
from itertools import product

def readpath(cache):
    check(cache)
    paths=defaultdict(list);cds=defaultdict(list)
    with gzip.open(cache/'gtf.gz','rt') as f:
        for line in f:
            if 'gene_name "Kcnc1"' not in line or 'transcript_biotype "protein_coding"' not in line:continue
            t=line.rstrip().split('\t')
            if t[2] not in ('exon','CDS'):continue
            assert t[6]=='+'
            tx=re.search('transcript_id "([^"]+)',line)[1]
            (paths if t[2]=='exon' else cds)[tx].append((int(t[3]),int(t[4])))
    seqs={t:s for t,s in fasta(cache/'Mus_musculus.GRCm38.cdna.all.fa.gz') if t in paths}
    assert set(paths)==set(cds)==set(seqs)
    genetic=dict(zip(map(''.join,product('TCAG',repeat=3)),'FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG'))
    ans={}
    for t in sorted(cds):
        s=seqs[t]
        exons=sorted(paths[t])
        coding=[];offset=0
        for a,b in exons:
            for x,y in sorted(cds[t]):
                if a<=x<=y<=b:
                    coding.append(s[offset+x-a:offset+y-a+1])
            offset+=b-a+1
        assert offset==len(s)
        c=''.join(coding)
        assert len(c)==sum(y-x+1 for x,y in cds[t]) and len(c)%3==0
        pep=''.join(genetic[c[i:i+3]] for i in range(0,len(c),3))
        assert pep[0]=='M' and '*' not in pep
        motif=pep.find('EDCPHI')+1
        ans[t]=(pep,exons,motif,len(s))
    return ans

def coal(cache,out):
    info=readpath(cache)
    ids=sorted(info,key=lambda x:len(info[x][0]))
    assert len(ids)==2
    short,long=[info[i][0]for i in ids]
    assert len(short)==511 and len(long)==585 and 'EDCPHI' not in short and long.find('EDCPHI')==516
    assert long[502]=='S' and short[502]!='S'
    write_table(out/'tails192.tsv','transcript amino_acids motif_1based Ser503 cDNA_nt sequence_sha256 exon_coordinates_1based',[
        [i,len(p),motif,int(p[502]=='S'),n,hashlib.sha256(p.encode()).hexdigest(),','.join(f'{a}-{b}' for a,b in ex)]
        for i,(p,ex,motif,n) in sorted(info.items())])
    rows=[]
    for region,num in [('CTX',2),('HPC',1)]:
        path,=list(cache.glob('GSE15868'+str(num)+'*TPM*gz'))
        with gzip.open(path,'rt') as f:
            rd=csv.reader(f,delimiter='\t')
            names=next(rd)[3:]
            data={r[0].split('.')[0]:list(map(float,r[1:])) for r in rd if r[0].split('.')[0] in ids}
        assert set(data)==set(ids)
        mat=np.array([data[t] for t in ids])
        assert (mat[:,0]==[info[t][3] for t in ids]).all()
        groups=[('S',list(range(4)),[4,5,6])] if num==2 else [('S',[0,1],[2,3,4]),('N',[5,6],[7,8]),('global',[11,12,13],[9,10])]
        for mod,ctrl,loss in groups:
            ks=ctrl+loss
            assert all(('Ctrl' in names[i] or 'WT' in names[i]) for i in ctrl) and all('KO' in names[i] for i in loss)
            m=len(ctrl);n=len(ks)
            for mode in ('TPM','mass_proxy'):
                x=mat[:,2:][:,ks]
                if mode=='mass_proxy':x=x*mat[:,1:2]
                y=x[1]/x.sum(0)
                c=y[:m];k=y[m:]
                delta=k.mean()-c.mean()
                diff=[np.delete(k,i-m).mean()-c.mean() if i>=m else k.mean()-np.delete(c,i).mean() for i in range(n)]
                alt=[]
                for group in itertools.combinations(range(n),m):
                    control=np.isin(np.arange(n),group)
                    alt.append(y[~control].mean()-y[control].mean())
                def geo(z):
                    if z.min()<=0:return 'NA'
                    return round(float(2**(np.log2(z[m:]).mean()-np.log2(z[:m]).mean())),6)
                rows.append([region,mod,mode,m,n-m,*[round(float(r),6)for r in [c.mean(),k.mean(),delta,min(diff),max(diff),min(c),max(c),min(k),max(k)]],
                                 sum(abs(a)>=abs(delta)-1e-10 for a in alt),len(alt),geo(x[1]),geo(x[0]),geo(x.sum(0))])
    write_table(out/'ksplice192.tsv','region model scale controls loss ctrl_share loss_share delta omit_low omit_high min_ctrl max_ctrl min_loss max_loss abs_ge assignments long_raw_fold short_raw_fold total_raw_fold',rows)
if __name__=='__main__':coal(*map(Path,sys.argv[1:]))
