"""One independent whole-brain library in mm9. Lift only one continuous ungapped region."""
import sys,gzip
from pathlib import Path
from bulk import save
def run(folder,out):
    lo,hi=115274000,115283000
    blocks=[]
    for s in gzip.open(folder/'chain.gz','rt'):
        t=s.split()
        if not t:continue
        if t[0]=='chain':
            key=t
            a,b=int(t[5]),int(t[10])
            continue
        length=int(t[0])
        if key[2]=='chr6' and a<hi and a+length>lo:
            blocks.append((a,a+length,b,key[7],key[9],key[-1]))
        if len(t)==3:
            a+=length+int(t[1]);b+=length+int(t[2])
    print(blocks[:6])
    assert len(blocks)==1
    a,end,b,chrom,strand,ident=blocks[0]
    assert chrom=='chr6' and strand=='+' and a<=lo and end>=hi
    offset=b-a
    obs=[]
    for source in ['sites.clustered','alignments.sum']:
        for line in gzip.open(folder/(source+'.bed.gz'),'rt'):
            c,x,y,desc,n,strand,*_=line.split()
            if c==chrom and lo<int(y)-offset<=hi and strand=='+':
                obs.append([source,ident,offset,x,y,int(y)-offset,desc,n])
    save(out/'cleave.tsv','source chain add_to_mm10 mm9_start0 mm9_end mm10_end tag score',obs)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
