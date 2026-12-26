"""Read selected raw BigWig blocks using small public HTTPS ranges. No whole tracks."""
import argparse
import csv
import gzip
import hashlib
from pathlib import Path
import struct
import time
from urllib.request import Request, urlopen
import zlib

GENES=('Pgd G6pdx Me1 Idh1 Aco1 Nnt Gclc Gclm Gss Gsr Slc7a11 Slc1a2 Slc1a3 '
       'Slc16a1 Ldha Ldhb Srxn1 Nqo1 Hmox1 Ppia Tbp Rplp0').split()
ANNOT='ncbiRefSeqCurated.txt.gz'
ANNOT_SHA='31b4c77f90b3cd0f9bc694996a97fc0c2eaa237d386263157c8a7f6fa2a9e291'
MiB=1<<20
UNPACK=struct.unpack_from


def small(path,url):
    if not path.exists():
        with urlopen(url,timeout=60) as r:
            d=r.read(4*MiB+1)
            assert len(d)<=4*MiB
        path.write_bytes(d)
    return path


def regions(cache):
    p=small(cache/ANNOT,'https://hgdownload.soe.ucsc.edu/goldenPath/mm10/database/'+ANNOT)
    assert hashlib.sha256(p.read_bytes()).hexdigest()==ANNOT_SHA
    tx={}
    with gzip.open(p,'rt') as f:
        for a in csv.reader(f,delimiter='\t'):
            if a[12] in GENES and '_' not in a[2] and a[1].startswith('NM_'):
                tx.setdefault(a[12],[]).append(a)
    out={}
    for g in GENES:
        rs=tx[g]
        assert len(set((a[2],a[3]) for a in rs))==1
        chrom,strand=rs[0][2:4]
        lo=min(int(a[4]) for a in rs)
        hi=max(int(a[5]) for a in rs)
        tss=lo if strand=='+' else hi
        out[g]=(chrom,lo,hi,tss)
    return out


class Ranges:
    def __init__(self,cache,url):
        self.cache=cache
        self.url=url
        self.tag=url.split('/')[-1].split('_')[0]
        self.used=0
        self.digest=hashlib.sha256()
    def read(self,lo,n):
        self.used+=n
        assert 0<n<=3*MiB and self.used<=6*MiB
        path=self.cache/(self.tag+'-'+str(lo)+'-'+str(n)+'.range')
        if not path.exists():
            span='bytes='+str(lo)+'-'+str(lo+n-1)
            for i in range(3):
                try:
                    with urlopen(Request(self.url,headers={'Range':span}),timeout=40) as r:
                        assert r.status==206 and r.headers['Content-Range'].startswith(span.replace('=',' ')+'/')
                        d=r.read(n+1)
                        assert len(d)==n
                    path.write_bytes(d)
                    break
                except OSError:
                    if i==2:raise
                    time.sleep(3)
        data=path.read_bytes()
        assert len(data)==n
        self.digest.update(struct.pack('<QQ',lo,n)+data)
        return data


def blocks(src,loci,chip):
    header=src.read(0,2048)
    magic,version,nzoom,ct,_,rt=UNPACK('<IHHQQQ',header)
    assert magic==0x888ffc26 and version==4 and nzoom>0
    zoom=UNPACK('<Q',header,72)[0]
    bpt,_,width,vlen,count=UNPACK('<IIIIQ',header,ct)
    leaf,_,entries=UNPACK('<BBH',header,ct+32)
    assert bpt==0x78ca8c91 and vlen==8 and leaf==1 and entries==count
    chrom={}
    for i in range(count):
        j=ct+36+i*(width+8)
        chrom[header[j:j+width].rstrip(b'\0').decode()]=UNPACK('<I',header,j+width)[0]
    intervals={g:(chrom[c],start-5000 if not chip else tss-5000,
                  end+5000 if not chip else tss+5000) for g,(c,start,end,tss) in loci.items()}
    idx=src.read(rt,zoom-rt)
    assert UNPACK('<I',idx)[0]==0x2468ace0
    records={}
    def visit(j):
        leaf,_,size=UNPACK('<BBH',idx,j)
        j+=4
        for _ in range(size):
            c1,p1,c2,p2,ptr=UNPACK('<IIIIQ',idx,j)
            hits=[g for g,(c,start,end) in intervals.items() if (c,start)<(c2,p2) and (c,end)>(c1,p1)]
            if hits:
                if leaf:
                    records[ptr]=(UNPACK('<Q',idx,j+24)[0],hits)
                else:
                    visit(ptr-rt)
            j+=32 if leaf else 24
    visit(48)
    grouped=[]
    for ptr,(size,hits) in sorted(records.items()):
        if not grouped or ptr-grouped[-1][1]>16384:
            grouped.append([ptr,ptr+size,[]])
        grouped[-1][1]=ptr+size
        grouped[-1][2].append((ptr,size,hits))
    result={g:[] for g in loci}
    for lo,hi,group in grouped:
        data=src.read(lo,hi-lo)
        for ptr,size,hits in group:
            payload=zlib.decompress(data[ptr-lo:ptr-lo+size])
            c,_,_,_,_,kind,_,count=UNPACK('<IIIIIBBH',payload)
            assert kind==1 and len(payload)==24+count*12
            for g in hits:
                cid,start,end=intervals[g]
                if c==cid:
                    result[g].extend((a,b,v) for a,b,v in struct.iter_unpack('<IIf',payload[24:]) if b>start and a<end)
    for intervals in result.values():
        assert all(t[1]<=u[0] for t,u in zip(intervals,intervals[1:]))
    return result


def signal(records,a,b):
    return sum(max(0,min(e,b)-max(s,a))*v for s,e,v in records)/(b-a)


def run(cache,out,chip):
    cache.mkdir(parents=True,exist_ok=True)
    loci=regions(cache)
    gse='GSE237423' if chip else 'GSE237422'
    tag='chip' if chip else 'rna'
    fn=gse+'_series_matrix.txt.gz'
    path=small(cache/fn,'https://ftp.ncbi.nlm.nih.gov/geo/series/GSE237nnn/'+gse+'/matrix/'+fn)
    metadata_sha={'GSE237422':'be41a4f27a06088009c7b8a4729777a707ebf0e21f5f6fc0e3df6566825becfe',
                  'GSE237423':'dd3344a8d503e6991d28444bfd259f74a25d95c04c655200cbecc2687b8ceabd'}
    assert hashlib.sha256(path.read_bytes()).hexdigest()==metadata_sha[gse]
    with gzip.open(path,'rt') as f:
        meta={t[0]:t[1:] for t in csv.reader(f,delimiter='\t') if t}
    rows=[]
    pins=[]
    for title,u in zip(meta['!Sample_title'],meta['!Sample_supplementary_file_1'],strict=True):
        if chip and 'NRF2' not in title:continue
        assert u.startswith('ftp://ftp.ncbi.nlm.nih.gov/geo/samples/') and u.endswith('.bw')
        sample=Ranges(cache,u.replace('ftp://','https://'))
        obs=blocks(sample,loci,chip)
        treatment='SLF' if ', SLF,' in title else 'DMSO'
        state='inflamm' if 'inflamm' in title else 'NT'
        rep=int(title[-1])
        for g,(chrom,lo,hi,tss) in loci.items():
            r=obs[g]
            for w in ([500,2000,5000] if chip else [0,500,2000]):
                a,b=(tss-w,tss+w) if chip else (lo+w,hi-w)
                if a>=b: continue
                rows.append([sample.tag,treatment,state,rep,g,chrom,a,b,w,round(signal(r,a,b),9)])
        pins.append([sample.tag,sample.used,sample.digest.hexdigest()])
        print(sample.tag,sample.used,flush=True)
    assert len(pins)==8
    for suffix,head,vals in [('', 'sample treatment state rep gene chrom start end window signal',rows),
                             ('_inputs','sample range_bytes ranges_sha256',pins)]:
        with (out/('sfn_'+tag+suffix+'.tsv')).open('w',newline='') as f:
            writer=csv.writer(f,delimiter='\t',lineterminator='\n')
            writer.writerow(head.split())
            writer.writerows(vals)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('cache',type=Path)
    p.add_argument('out',type=Path)
    p.add_argument('--chip',action='store_true')
    args=p.parse_args()
    run(args.cache,args.out,args.chip)
