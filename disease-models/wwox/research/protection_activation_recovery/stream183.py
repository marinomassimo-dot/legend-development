"""Public targeted streaming of mouse recount3 junctions.
python3 stream183.py GTF_DIR CACHE [--fetch]
Optional full matrix scan transfers ~3.85 GB, retaining no sequencing reads.
"""
import csv, gzip, hashlib, http.client, os, sys, shutil, time, urllib.request
from pathlib import Path
from collections import defaultdict
from visual182 import introns
from iso181 import digest

root=Path(__file__).parent
base='https://recount-opendata.s3.amazonaws.com/recount3/release/mouse/data_sources/sra/'
series='https://ftp.ncbi.nlm.nih.gov/geo/series/GSE115nnn/GSE115746/suppl/'
mm='sra.junctions.SRP150473.ALL.MM.gz'
url=base+'junctions/73/SRP150473/'+mm
size=3854843817
genes="""Grin1 Grin2a Grin2b Grin2c Grin2d Grin3a Grin3b Srr Dao Slc1a4 Slc1a5 Slc7a10 Phgdh Psat1 Psph Slc6a9 Slc6a5 Glra1 Glra2 Glra3 Glrb
Nptn Atp2b1 Atp2b2 Atp2b3 Atp2b4 Gabrg2 Gabra1 Gabra2 Gabra3 Gabrb2 Gabrb3 Gabrd Gphn Nlgn2 Nrxn1 Nrxn2 Nrxn3 Gria1 Gria2 Gria3 Gria4
Wwox Pvalb Gad1 Gad2 Slc32a1 Sst Vip Slc17a7 Slc17a6 Camk2a Satb2 Syt2 Syt1 Kcnc1 Kcnc2 Kcnj11 Kcnj8 Abcc8 Abcc9 Kcnq2 Kcnq3 Kcnq5 Hcn1 Hcn2
Slc16a1 Slc16a3 Slc16a7 Bsg Hcar1 Mpc1 Mpc2 Sirt3 Pdha1 Ldha Ldhb Oxct1 Bdh1 Ckb Ckmt1 Slc6a8 Slc7a11 Slc1a1 Slc1a2 Slc1a3 Slc38a1 Slc38a2 Slc38a3
Slc12a5 Slc12a2 Kcnj10 Atp1a2 Atp1a3 Aqp4 Gja1 Gjd2 Gls Glul Gclc Gclm Gss Gsr Gpx1 Gpx4 Aifm2 Pgd G6pdx
Nova1 Nova2 Rbfox1 Rbfox2 Rbfox3 Ptbp1 Ptbp2 Mbnl1 Mbnl2 Nos1 Dlg4 Pick1 Arc Bdnf Grm2 Grm3 Grm8 Adora1 Adk Nt5e Slc29a1 Slc29a2
Ppargc1a Ndufs1 Uqcrc2 Sdha Cs Tfam Mcu Micu1 Mcub Slc25a51 Sarm1 Nmnat2""".split()

def manifest(cache):
    for line in (root/'stream183.sha256').read_text().splitlines():
        sha,name=line.split()
        if name==mm:continue
        u=series+name if name.startswith('GSE') else base+('junctions' if 'junctions.' in name else 'metadata')+'/73/SRP150473/'+name
        if not (cache/name).exists() and '--fetch' in sys.argv:
            with urllib.request.urlopen(u,timeout=200) as r,(cache/name).open('wb') as f:shutil.copyfileobj(r,f)
        assert digest(cache/name)==sha,name

def select(gtf,cache):
    assert digest(gtf/'gtf.gz')=='2d60a8dd1ce98c88dbd4419f40044ecd55f0faa644d2da233683f827641d4b6b'
    requested=set(genes)
    paths=defaultdict(list)
    with gzip.open(gtf/'gtf.gz','rt') as f:
        for l in f:
            if '\texon\t' not in l or 'gene_name "' not in l:continue
            g=l.split('gene_name "')[1].split('"')[0]
            if g not in requested or 'transcript_biotype "protein_coding"' not in l:continue
            t=l.split('transcript_id "')[1].split('"')[0]
            fields=l.split('\t',8)
            paths['chr'+fields[0],fields[6],g,t].append((int(fields[3]),int(fields[4])))
    refs=defaultdict(set)
    for (chrom,strand,g,t),ex in paths.items():
        ex.sort()
        for u,v in zip(ex,ex[1:]):
            refs[chrom,str(u[1]+1),str(v[0]-1),strand].add(g)
    labels={('chr2' if k.startswith('Grin1') else 'chr11',str(x),str(y),'-'):k for k,(x,y) in introns.items()}
    for key,k in labels.items():refs[key].add(k.split('_')[0])
    coords={}
    with gzip.open(cache/'sra.junctions.SRP150473.ALL.RR.gz','rt') as f:
        next(f)
        for i,line in enumerate(f,1):
            c,a,b,_,s,*more=line.split('\t',6)
            key=c,a,b,s
            if key in refs:
                assert key not in coords
                coords[key]=i
    assert i==4302073
    with open(cache/'panel183.tsv','w') as f:
        print('row','chrom','start','end','strand','genes','target',sep='\t',file=f)
        for k,r in sorted(refs.items()):
            print(coords.get(k,0),*k,','.join(sorted(r)),labels.get(k,'-'),sep='\t',file=f)
    print('covered',len(coords),'of',len(refs),'genes requested',len(requested),'without coding junctions',requested-set.union(*refs.values()),flush=True)
    return {str(i).encode() for i in coords.values()}

class Ranges:
    def __init__(self):
        self.pos=0;self.part=memoryview(b'');self.sha=hashlib.sha256()
    def read(self,n):
        if self.pos==size:return b''
        if not self.part:
            start=self.pos
            for j in range(8):
                stop=min(start+max(2**21,2**24>>j),size)-1
                try:
                    req=urllib.request.Request(url,headers={'Range':f'bytes={start}-{stop}'})
                    with urllib.request.urlopen(req,timeout=160) as r:
                        if r.status!=206 or r.headers.get('Content-Range')!=f'bytes {start}-{stop}/{size}':
                            raise IOError('Range mismatch')
                        block=r.read(stop-start+1)
                        if len(block)!=stop-start+1:raise IOError('Short response')
                        if r.headers.get('ETag','').strip('"')!='a8baff874e0053e1ef3635ddbf14440d-230':raise ValueError('Dataset version changed')
                        self.part=memoryview(block)
                        self.sha.update(block)
                        break
                except (OSError,http.client.HTTPException) as e:
                    if getattr(e,'code',None) in (401,403,429) or j==7:raise
                    print('retry',start,j,str(e)[:80],flush=True);time.sleep(2**j)
        piece=bytes(self.part[:n]);self.part=self.part[len(piece):];self.pos+=len(piece)
        return piece

def scan(cache,keep):
    reader=Ranges()
    dest=cache/'subset183.tsv.gz'
    tmp=dest.with_suffix('.partial')
    with gzip.GzipFile(fileobj=reader,mode='rb') as f,gzip.open(tmp,'wb',compresslevel=3) as out:
        shape=next(l for l in f if not l.startswith(b'%'))
        assert list(map(int,shape.split()))==[4302073,28613,960035970]
        h=0
        for i,l in enumerate(f,1):
            if l.partition(b'\t')[0] in keep:
                h+=1;out.write(l)
            if i%25000000==0:print(time.asctime(),i,h,reader.pos,flush=True)
    assert i==960035970 and reader.pos==size
    sha=reader.sha.hexdigest()
    print('matrix',sha,mm,i,h,flush=True)
    expected=[l.split()[0] for l in (root/'stream183.sha256').read_text().splitlines() if l.endswith(mm)]
    if expected:assert expected==[sha]
    os.replace(tmp,dest)
    print('subset',hashlib.sha256(gzip.decompress(dest.read_bytes())).hexdigest(),flush=True)
if __name__=='__main__':
    gtf,cache=map(Path,sys.argv[1:3])
    manifest(cache)
    keep=select(gtf,cache)
    if '--fetch' in sys.argv:scan(cache,keep)
