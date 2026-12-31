"""Healthy mouse reference. Corrected alignments only, no cell ID export.
mm10 BED12 intervals converted to closed base coordinates.
"""
import gzip,sys,hashlib
from pathlib import Path
from windows import bw
from bulk import save
from collections import Counter
up=[(115135460,115236014),(115236071,115237255),(115237346,115239359),(115239515,115244146),
    (115244235,115254163),(115254225,115254590),(115254732,115261655),(115261729,115262522),
    (115262624,115263832),(115263981,115274196)]
def parse(row):
    x=row.split('\t')
    n=int(x[1])
    blocks=[(n+v+1,n+v+l) for l,v in zip(*[list(map(int,t.strip(',').split(','))) for t in x[10:12]],strict=True)]
    assert len(blocks)==int(x[9]) and blocks[-1][1]==int(x[2])
    return blocks,[(a[1],b[0]) for a,b in zip(blocks,blocks[1:])]

def run(folder,out):
    log=[];report=[];cpl=[]
    for label in bw.files:
        for gene in ['Syn2','Cplx1']:
            f=folder/(label+'_'+gene+'.bed.gz')
            audit=f.with_suffix('.audit').read_text().split()
            raw=gzip.open(f,'rb').read()
            assert audit[:2]==[label,gene] and hashlib.sha256(raw).hexdigest()==audit[-1]
            log.append(audit)
            seq=[parse(r) for r in raw.decode().splitlines() if r]
            assert len(seq)==int(audit[-2])
            if gene=='Cplx1':
                z=Counter()
                for blocks,j in seq:
                    if (108520326,108525392) in j:z['common']+=1
                    if (108525567,108548506) in j:z['ref']+=1
                    if (108525567,108548532) in j:z['short']+=1
                    if (108548609,108549889) in j:z['up']+=1
                cpl.append([label,len(seq),*[z[k]for k in ['common','ref','short','up']]])
                continue
            for n in [1,3,10]:
                z=Counter()
                for blocks,j in seq:
                    if up[-1] not in j:continue
                    end=j.index(up[-1])+1
                    if j[end-n:end]!=up[-n:]:continue
                    z['input']+=1
                    r=blocks[end][1]
                    if (115274256,115278101) in j:
                        z['splice']+=1
                        if (115278353,115281088) in j:z['both']+=1
                    elif r>=115274281:
                        z['contig']+=1
                        if r>115275141:z['beyond']+=1
                        if r>115275141 and j[:end]==up and len(j)==10:z['beyond_exact']+=1
                        if end==len(j):
                            z['hot']+=int(115274369<=r<=115274409)
                            z['mode']+=int(r==115274389)
                            for s in [20,50,100]:
                                z['near'+str(s)]+=int(abs(r-115275091)<=s)
                                z['dist'+str(s)]+=int(abs(r-115276559)<=s)
                    else:z['unknown']+=1
                report.append([label,n,*[z[t] for t in 'input splice both contig unknown beyond beyond_exact near20 near50 near100 dist20 dist50 dist100 hot mode'.split()]])
    save(out/'nemo.tsv','sample gene bytes start end slice_sha256 inversions largest_reverse rows local_sha256',log)
    save(out/'endpoints.tsv','sample chain input splice both contig unknown beyond beyond_exact near20 near50 near100 dist20 dist50 dist100 hot mode',report)
    save(out/'cplx.tsv','sample total common ref short upstream',cpl)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
