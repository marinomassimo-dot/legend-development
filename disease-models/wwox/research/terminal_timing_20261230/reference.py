"""Generate a prespecified mm10 junction panel from Ensembl 92, all transcript biotypes.
Gene names case-sensitive. Coordinates 1-based inclusive exonic boundary bases.
Use with LEGEND evoked_recovery_20261229/scan.cpp compiled with C++17 and zlib.
"""
from pathlib import Path
from collections import defaultdict,Counter
import csv,gzip,re,sys,hashlib,subprocess
panel="""Wwox Atp2b2 Atp2b3 Atp2b4 Atp2b1 Atp6v0a1 Atp6v0a2 Atp6v0d1 Atp6v0c Atp6v1a Bsg Nptn Emb Slc12a5 Slc12a2 Kcnj10 Atp1a2 Atp1a3 Kcnc1 Kcnc2 Scn1a Hcn1
Pvalb Calb1 Calb2 Sst Cck Vip Reln Lhx6 Gad1 Gad2 Slc32a1 Slc6a1 Slc17a7 Camk2a Gphn Gabra1 Gabra2 Gabra3 Gabra4 Gabra5 Gabrb2 Gabrb3 Gabrg2 Gabrd Nlgn2 Lhfpl4 Arhgef9
Syt1 Syt2 Syt7 Syt9 Doc2a Doc2b Cplx1 Cplx2 Cplx3 Unc13a Unc13b Rims1 Rims2 Rimbp2 Cacna1a Cacna1b Stxbp1 Vamp2 Sv2a Sv2b Dnm1 Dnm2 Dnm3 Synj1 Sh3gl2 Syp Syn1 Snap25 Snap23 Stx1a Stx1b
Slc8a1 Slc8a2 Slc8a3 Slc24a2 Slc24a3 Mcu Micu3 Atp2a2 Itpr1 Syt11 Syt12 Syt13 Ppargc1a Ppargc1b Rbfox1 Rbfox2 Rbfox3 Srrm3 Srrm4 Ptbp1 Ptbp2 Nova1 Nova2 Elavl3 Elavl4
Aqp4 Slc1a2 Aldh1l1 Gfap Aif1 C1qa Mog Mbp Olig2 Sox10 Map2 Dcx Tubb3 Sox11 Actb Tbp Hprt Rplp0 Gusb Ppia Rpl13a Gapdh""".split()
prefix='Mus_musculus.GRCm38.'
def read(d):
 tx=defaultdict(list);chrom=set(map(str,range(1,20)))|{'X','Y'}; genes=set(panel)
 with gzip.open(d/(prefix+'92.gtf.gz'),'rt') as f:
    for l in f:
        if l.startswith('#'):continue
        w=l.rstrip().split('\t')
        if w[2]!='exon' or w[0] not in chrom:continue
        z=re.search('gene_name "([^"]+)"',w[8])
        if not z or z[1] not in genes:continue
        a=dict(re.findall(r'(\w+) "([^"]+)"',w[8]))
        tx[(z[1],a['transcript_id']+'.'+a['transcript_version'],w[0],w[6],a['transcript_biotype'])].append((int(w[3]),int(w[4])))
 req={k[1] for k in tx}
 seq={}
 for nm in ['cdna.all','ncrna']:
    with gzip.open(d/(prefix+nm+'.fa.gz'),'rt') as f:
        for l in f:
            if l.startswith('>'):
                k=l[1:].split()[0]
                if k in req:seq[k]=''
            elif k in req:seq[k]+=l.strip().upper()
 return tx,seq
def run(d):
 tx,seq=read(d);sites=defaultdict(set)
 with (d/'inventory.tsv').open('w')as f:
    print('gene','transcript','chr','strand','type','matched','exons',sep='\t',file=f)
    for k in sorted(tx):
        g,h,c,strand,bio=k
        ex=sorted(tx[k],reverse=strand=='-')
        ok=h in seq and sum(b-a+1 for a,b in ex)==len(seq[h])
        print(*k,int(ok),','.join(f'{a}-{b}' for a,b in ex),sep='\t',file=f)
        if not ok:continue
        idx=0
        for (u,v),(x,y) in zip(ex,ex[1:]):
            idx+=v-u+1
            a,b=(v,x)if strand=='+'else (y,u)
            for n in range(10,22):
                if v-u+1<n or y-x+1<31-n:continue
                q=seq[h][idx-n:idx+31-n]
                if set(q)==set('ACGT'):sites[g,c,a,b,strand].add(q)
 extra={}
 for k in tx:
    if k[1]!='ENSMUST00000152831.7':continue
    ex=sorted(tx[k],reverse=True)
    assert [b-a+1 for a,b in ex[-3:-1]]==[172,127]
    slices={};idx=0
    for u,v in ex:
        slices[u]=seq[k[1]][idx:idx+v-u+1];idx+=v-u+1
    for u,v in [(ex[-4],ex[-2]),(ex[-3],ex[-1])]:
        name=('Atp2b2','6',v[1],u[0],'-')
        assert name not in sites
        for n in range(10,22):
            q=slices[u[0]][-n:]+slices[v[0]][:31-n]
            if set(q)==set('ACGT'):sites[name].add(q)
        extra[name]=1
 assert len(extra)==2
 with gzip.open(d/'candidate.fa.gz','wt')as f:
    for i,k in enumerate(extra):
        for j,q in enumerate(sorted(sites[k])):
            print(f'>candidate{i}_{j} gene_symbol:Atp2b2 candidate',q,sep='\n',file=f)
 print('missing genes',sorted(set(panel)-{k[0] for k in sites}))
 print('reference size',len(tx),len(seq),len(sites))
 with (d/'tags.tsv').open('w')as f:
    for k in sorted(sites):
        for t in sorted(sites[k]):print(':'.join(map(str,k)),t,sep='\t',file=f)
def build(d):
 src=Path(__file__).resolve().parents[1]/'evoked_recovery_20261229'/'scan.cpp'
 subprocess.run(['g++','-O3','-std=c++17',src,'-lz','-o',d/'scan'],check=True)
 refs=[d/(prefix+a+'.fa.gz')for a in ['cdna.all','ncrna','dna.primary_assembly']]
 with (d/'cdna_plus.gz').open('wb') as f:
    for a in [refs[0],d/'candidate.fa.gz']:f.write(a.read_bytes())
 filtered=[d/'cdna_plus.gz',*refs[1:]]
 with (d/'tmp-panel').open('w')as f:subprocess.run([d/'scan','filter',d/'tags.tsv',*filtered],stdout=f,check=True)
 (d/'tmp-panel').replace(d/'accepted.tsv')
 with (d/'reference.sha256').open('w')as f:
    for p in [*refs,d/(prefix+'92.gtf.gz'),d/'tags.tsv',d/'accepted.tsv',d/'inventory.tsv']:
        with p.open('rb') as r:print(hashlib.file_digest(r,'sha256').hexdigest(),p.name,sep='  ',file=f)
if __name__=='__main__':
 path=Path(sys.argv[1]).resolve()
 if 'filter' not in sys.argv:run(path)
 if 'tags' not in sys.argv:build(path)
