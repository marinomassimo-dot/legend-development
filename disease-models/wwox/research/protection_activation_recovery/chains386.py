"""NeMO audit. GTF CACHE OUT. Corrected BED12 alignments only. No raw read export."""
from ages386 import *
import numpy as np,hashlib,gzip,re
from work373 import dump
from collections import defaultdict,Counter
def annotation(gtf):
    assert hashlib.sha256(gtf.read_bytes()).hexdigest()=='2d60a8dd1ce98c88dbd4419f40044ecd55f0faa644d2da233683f827641d4b6b'
    seq=defaultdict(list)
    with gzip.open(gtf,'rt')as f:
        for l in f:
            if 'gene_name "Unc13a";'not in l and 'gene_name "Stxbp1";'not in l:continue
            u=l.split('\t')
            if u[2]!='exon':continue
            t=re.search('transcript_id "([^"]+)',u[8])[1]
            seq[t].append((int(u[3])-1,int(u[4])))
    return {k:sorted(v)for k,v in seq.items()}
def reads(c,s,g,meta):
    f=c/(s+'_'+g+'.bed.gz')
    h=f.with_suffix('.audit').read_text().strip().split('\t')
    raw=gzip.open(f,'rb').read()
    assert h[0:2]==[s,g]and hashlib.sha256(raw).hexdigest()==h[-1]
    assert int(h[-2])==len(raw.splitlines())
    meta.append(h)
    for l in raw.decode().splitlines():
        p=l.split('\t')
        assert p[0]=='chr'+str(bw.spec[g][0])and p[5]==bw.spec[g][3]
        sizes=list(map(int,p[10].rstrip(',').split(',')))
        pos=list(map(int,p[11].rstrip(',').split(',')))
        left=int(p[1]);right=int(p[2])
        blocks=[(left+a,left+a+b)for a,b in zip(pos,sizes)]
        assert len(blocks)==int(p[9]) and blocks[-1][1]==right and blocks[0][0]==left
        yield blocks,p[3]
def junctions(seq):
    return [(x[1],y[0])for x,y in zip(seq,seq[1:])]
def main(gtf,c,out):
    seq=annotation(gtf)
    a,b=[seq['ENSMUST00000'+k]for k in ['030170','177517']]
    target=(71633438,71633495)
    assert b[3]==target and a[1:3]==b[1:3]and a[3:-1]==b[4:-1]
    assert a[0][0]==71624416 and b[0][0]==71629053
    left,right=b[2][1],b[4][0]
    meta=[];log=[];ends=[];detail=[]
    for s in bw.files:
        rows=[];fraction=[]
        for blocks,name in reads(c,s,'Unc13a',meta):
            j=junctions(blocks)
            ia=(left,right)in j
            ib=(left,target[0])in j and (target[1],right)in j
            if not (ia or ib):continue
            assert ia!=ib
            key='skip'if ia else'include'
            end=blocks[0][0]
            ref=junctions(a if ia else b)
            n=2 if ia else 3
            k=j.index(ref[2])
            chain=0
            while k+chain<len(j)and chain+2<len(ref)and j[k+chain]==ref[2+chain]:chain+=1
            prev=(k==2 and j[:2]==ref[:2])
            reach=blocks[0][1]==a[0][1]and prev
            rows.append((key,end,chain,reach,len(ref),j==ref))
        for mode,cond in [('bridge',lambda t:True),('terminal',lambda t:t[3]),('plus10',lambda t:t[3]and t[2]>=10),('whole',lambda t:t[-1])]:
            for key in ('include','skip'):
                xs=[t[1] for t in rows if cond(t)and t[0]==key]
                x=np.array(xs)
                hist=Counter(xs)
                log.append([s,mode,key,len(xs),sum(x<b[0][0]-50),sum(abs(x-b[0][0])<=50),sum(abs(x-a[0][0])<=50),sum(x>b[0][0]+50),len(hist)])
                if hist:
                    k,n=hist.most_common(1)[0]
                    ends.append([s,mode,key,len(xs),k,n,int(np.median(xs))])
    dump(out/'chains386.tsv','sample filter path n longer50 near_short50 near_long50 shorter50 distinct_ends',log)
    dump(out/'ends386.tsv','sample filter path n mode coordinate_count median',ends)
    dump(out/'bed386.tsv','sample gene bytes start end slice_sha256 inversions largest_reverse rows local_sha256',meta)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
