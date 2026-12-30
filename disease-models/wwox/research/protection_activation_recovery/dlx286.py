"""Public mouse BGZF ranges. Run dlx286.py ACCESS_CACHE OUT with Python, NumPy.
Reads three contiguous byte ranges bounded by complete BGZF blocks. No barcodes exported.
"""
from pathlib import Path
import sys,gzip,hashlib,csv,urllib.request
import numpy as np
from interaction249 import dump
HERE=Path(__file__).parent
def inputs(cache):
    cache.mkdir(parents=True,exist_ok=True)
    for r in csv.DictReader((HERE/'segment286.tsv').open(),delimiter='\t'):
        code=r['remote'][:10]
        url=f'https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM5024nnn/{code}/suppl/'
        dest=cache/(code+'.slice')
        if not dest.exists():
            a,b=int(r['first_byte']),int(r['end_exclusive'])
            req=urllib.request.Request(url+r['remote'],headers={'Range':f'bytes={a}-{b-1}'})
            with urllib.request.urlopen(req,timeout=80) as h:
                assert h.status==206
                data=h.read(b-a+1)
                assert len(data)==b-a
                dest.write_bytes(data)
        p=cache/r['metadata']
        if not p.exists():urllib.request.urlretrieve(url+p.name,p)
        for f,k in [(dest,'sha256_slice'),(p,'sha256_metadata')]:assert hashlib.sha256(f.read_bytes()).hexdigest()==r[k]
        yield code,p,dest
def main(cache,out):
    base=114439345;end=114439850;s=114439651;scope=(111000000,117000000)
    rows=[]
    for code,p,ds in inputs(cache):
        cells={}
        for z in csv.DictReader(gzip.open(p,'rt')):
            if z['is__cell_barcode']=='1':cells[z['barcode']]=int(z['passed_filters'])
        assert cells
        chosen=np.median(list(cells.values()))
        tag={b:i for i,b in enumerate(cells)}
        # Cells indexed in metadata order. Count distinct fragments, not their duplicate support column.
        reads=[];last=-1
        for line in gzip.decompress(ds.read_bytes()).decode().splitlines()[1:-1]:
            c,a,b,bc,support=line.split()
            a,b=int(a),int(b)
            if last<0:assert a<scope[0]-10000
            assert c=='chr8' and a>=last
            last=a
            if bc in tag and a>=scope[0] and b<=scope[1]:
                reads.append((a,b,tag[bc]))
        assert last>scope[1]+10000
        a,b,j=np.array(reads).T
        for label,use in [('all',np.ones(len(cells),bool)),('higher',np.array(list(cells.values()))>chosen),('lower',np.array(list(cells.values()))<=chosen)]:
            k=use[j]
            for window,lo,hi in [('common',base,end),('tight',s-100,s+101),('TSS',s-1000,s+1001)]:
                hit=k&(a<hi)&(b>lo)
                cuts=int((k&(a>=lo)&(a<hi)).sum()+(k&(b-1>=lo)&(b-1<hi)).sum())
                width=hi-lo
                centres=(a+b)//2
                good=k&(centres>=lo)&(centres<hi)
                bounds=(centres-lo)//width
                near=k&(bounds>=-100)&(bounds<=100)
                counts=np.bincount(bounds[near]+100,minlength=201)
                ref=np.delete(counts,100)
                assert counts[100]==good.sum()
                rows.append([code,label,window,use.sum(),k.sum(),hit.sum(),len(set(j[hit])),cuts,good.sum(),np.median(ref),sum(ref>=good.sum()),1e5*good.sum()/k.sum()])
    dump(out/'dlx286.tsv','sample filter region cells local6Mb overlaps unique_cells endpoints centres flank_median flanks_ge_200 rate_100k',rows)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
