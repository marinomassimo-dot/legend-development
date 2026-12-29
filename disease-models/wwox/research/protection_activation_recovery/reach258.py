"""Conditional geometry for full transcripts and nominal junction support, without interpreting actual reads."""
from pathlib import Path
import math,csv,gzip,sys,hashlib
import numpy as np
from collections import defaultdict
from interaction249 import dump
def geometry(source,o):
    chains=defaultdict(list)
    for line in (source/'gencode.vM21.Slc4a4.gtf').read_text().splitlines():
        p=line.split('\t')
        if p[2]!='exon':continue
        name=p[8].split('transcript_name "')[1].split('"')[0]
        chains[name].append(tuple(map(int,p[3:5])))
    after={}
    rec=[]
    for n,path in sorted(chains.items()):
        ex=sorted(path);v=sum(b-a+1 for a,b in ex)
        for i,(l,r) in enumerate(zip(ex,ex[1:])):
            if not (89228987<=l[1]<=89234876):continue
            k=sum(b-a+1 for a,b in ex[i+1:])
            if l[1]==89228987:after[n]=k
            rec.append([n,v,l[1],r[0],k,v-k])
    dump(o/'reach258.tsv','model length donor_end acceptor_start from_3prime from_5prime',rec)
    return after
def sensitivity(after,o):
    out=[]
    for iso in ['Slc4a4-207','Slc4a4-202','Slc4a4-203']:
        d=after[iso]-after['Slc4a4-208']
        for scale in [500,1000,1500,2000,3000,4000,8000]:
            f=math.exp(d/scale)
            out.append([iso,d,scale,f,f/(1+f)])
    dump(o/'loss258.tsv','included excess_nt decay_scale_nt C_over_included_capture C_fraction_from_equal_mix',out)
def support(cache,o):
    g=Path(__file__).with_name('ig1.sha256').read_text().splitlines()[1].split()
    assert hashlib.file_digest(open(cache/g[1],'rb'),'sha256').hexdigest()==g[0]
    with gzip.open(cache/g[1],'rt')as f:
        keys=next(f).strip().split('\t')[3:];den=np.zeros(len(keys));s=den.copy()
        for row in f:
            k,l,eff,*val=row.rstrip().split('\t')
            x=np.array(val,float);den+=float(eff)*x;s+=x
            if k.split('.')[0]=='ENSMUST00000156238':c=x
    assert np.allclose(s,1e6,rtol=.001)
    rows=[]
    for name,value,weighted,total in zip(keys,c,den,s):
        for length in (50,75):
            for anchor in (8,12,16):
                sites=length-2*anchor+1
                rate=sites*value/weighted
                rows.append([name,value,weighted/total,length,anchor,sites,1/(rate*1e6),-math.log(.05)/(rate*1e6),20e6*rate,math.exp(-20e6*rate),50e6*rate,math.exp(-50e6*rate)])
    dump(o/'chance258.tsv','library C_tpm mean_eff_len read bases_per_side starts million_per_expected_one million_for_p95 expected20 pzero20 expected50 pzero50',rows)
if __name__=='__main__':
    source,cache,out=map(Path,sys.argv[1:])
    sensitivity(geometry(source,out),out);support(cache,out)

