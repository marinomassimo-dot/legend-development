"""Public matrix counterexamples. Run with GEO root, supplementary input directory, temporary directory."""
import csv,sys,gzip,io,tarfile,hashlib
import numpy as np
from pathlib import Path
from collections import Counter
P=Path(__file__).parent
probes='Atp1a2 Atp1a1 Atp1a3 Atp1b1 Atp1b2 Atp1b3 Fxyd1 Fxyd6 Slc1a2 Slc1a3 Ckb Slc6a8 Slc9a1 Gjb6 Kcnj10 Glul Slc38a3 Slc4a4 Slc16a1 Aqp1 Foxj1 Kl Ttr Gfap Vim Serpina3n C3 Lcn2'.split()
line='Aqp4 Aldh1l1 Sox9 Gja1 Aldoc S100b Itpr2 Gpc5'.split()
flags=['Slc17a7 Camk2a Satb2','Gad1 Gad2 Slc32a1','Olig2 Sox10','Cldn5 Flt1 Kdr Pecam1 Esam Slco1a4 Rgs5 Pdgfrb Abcc9 Kcnj8 Acta2','C1qa Cx3cr1 Tyrobp']
extra='Pygb Gys1 Gyg Pgm1 Gbe1 Agl Phka1 Phkb Phkg1 Slc2a1 Hk1 Pgk1 Pkm Pfkp Gapdh Gamt Gatm Ckmt1 Aldh18a1 Ndufs1 Vdac1 Tomm20 Cs Uqcrc2 Atp5a1 Atp5b Pcx Ldha Ldhb Mpc1 Mpc2'.split()
stages=[r['gene'] for r in csv.DictReader(open(P.parent/'astro_carbon/markers.tsv'),delimiter='\t')]
keep=sorted(set(probes+line+' '.join(flags).split()+stages+extra))
def parse(ff,mm):
    feat=[r.decode().rstrip().split('\t')[1] for r in ff]
    hist=Counter(feat)
    missing=[g for g in keep if hist[g]!=1]
    core=set(probes+line+' '.join(flags).split())
    print('missing',missing,flush=True)
    assert not (set(missing)&core),set(missing)&core
    genes=[g for g in keep if hist[g]==1]
    lookup={g:i for i,g in enumerate(genes)}
    lut=np.array([-1]+[lookup.get(g,-1) for g in feat])
    ng,n,nz=map(int,next(r for r in mm if not r.startswith(b'%')).split())
    assert len(feat)==ng
    depth=np.zeros(n,dtype='int64')
    z=np.zeros((n,len(genes)),dtype='int32')
    tail=b'';seen=0
    while True:
        part=mm.read(8*1024**2)
        if not part:break
        q,tail=(tail+part).rsplit(b'\n',1)
        g,j,v=np.fromstring(q,sep=' ',dtype=np.int32).reshape(-1,3).T
        assert min(g.min(),j.min())>=1 and max(g.max()-ng,j.max()-n)<=0
        seen+=len(g)
        depth+=np.bincount(j-1,weights=v,minlength=n).astype('int64')
        k=lut[g];i=k>=0
        np.add.at(z,(j[i]-1,k[i]),v[i])
    assert not tail and seen==nz
    return depth,z,lookup
def run():
    F,E,T=map(Path,sys.argv[1:4])
    inventory=[];hashes=[]
    def use(x):
        with x.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
        hashes.append([x.name,h]);return x
    def write(acc,label,stratum,arm,block,d,z,lookup):
        n=d-z[:,lookup['Ttr']]
        flag=sum((z[:,lookup[g]]>0).astype(int) for g in line)
        use=(n>=500)&(flag>=2)
        name=acc+'_'+label
        np.savez_compressed(T/(name+'.npz'),genes=np.array(list(lookup)),depth=d[use],z=z[use])
        inventory.append([acc,label,stratum,arm,block,len(d),int(use.sum()),int((use&(flag>=3)).sum())])
    for arm,k in enumerate(['ctrl','ko']):
        def openww(s):return gzip.open(use(F/'geo/GSE158684'/('GSE158684_'+k+'_filtered_'+s+'.gz')))
        d,z,l=parse(openww('features.tsv'),openww('matrix.mtx'))
        write('GSE158684',k,'P17',arm,'Syn',d,z,l)
    for acc in ('GSE293769','GSE298522'):
        with tarfile.open(use(E/(acc+'_RAW.tar'))) as f:
            for m in sorted(f.getnames()):
                if not m.endswith('matrix.mtx.gz'):continue
                feat=m.replace('matrix.mtx','features.tsv')
                d,z,l=parse(gzip.GzipFile(fileobj=f.extractfile(feat)),gzip.GzipFile(fileobj=f.extractfile(m)))
                arm=int('_KI' in m or '_KA_' in m)
                stratum='KI28w' if acc=='GSE293769' else m.split('_')[2]
                write(acc,m.split('_')[0],stratum,arm,'unpaired',d,z,l)
                print(m,inventory[-1],flush=True)
    E1='GSE306031'
    def opena(ext):return gzip.open(use(E/(E1+'_'+ext+'.gz')),'rt' if ext in ('cell_metadata.csv','barcodes.tsv') else 'rb')
    d,z,l=parse(opena('features.tsv'),opena('matrix.mtx'))
    meta=list(csv.DictReader(opena('cell_metadata.csv')))
    barcodes=[r.strip() for r in opena('barcodes.tsv')]
    assert len(d)==len(meta)==len(set(barcodes)) and [r['barcode'] for r in meta]==barcodes
    raw=np.array([int(r['nCount_RNA']) for r in meta]);print('depth discordance',sum(raw!=d),flush=True)
    assert (d==raw).all()
    by=np.array([r['sample_ID'] for r in meta])
    for g in np.unique(by):
        i=by==g
        r,=set((m['weeks'],m['state'],m['batch']) for m in meta if m['sample_ID']==g)
        assert r[1] in ('control','epilepsy')
        write(E1,g,r[0],int(r[1]=='epilepsy'),r[2],d[i],z[i],l)
    for file,h,rows in [('models','geo sample condition loss block total candidates line3',inventory),('input_checks','file sha256',hashes)]:
        with (P/(file+'.tsv')).open('w') as stream:
            w=csv.writer(stream,delimiter='\t',lineterminator='\n');w.writerow(h.split());w.writerows(rows)
if __name__=='__main__':run()
