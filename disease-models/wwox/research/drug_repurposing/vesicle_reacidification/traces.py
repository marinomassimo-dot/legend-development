"""Public MTBLS12344 targeted chromatograms. A candidate mass does not identify a metabolite."""
from common import *
import sys,re,base64,zlib,xml.etree.ElementTree as ET
mass=dict(C=12,H=1.00782503223,N=14.00307400443,O=15.99491461957,P=30.97376199842,S=31.9720711744)
H=1.007276466621
delta=1.003354835
# Formulae are neutral. Include potential in-source products, isomers, controls.
candidates=dict(ATP='C10H16N5O13P3',ADP='C10H15N5O10P2',AMP='C10H14N5O7P',Ado='C10H13N5O4',adenine='C5H5N5',GTP='C10H16N5O14P3',GDP='C10H15N5O11P2',GMP='C10H14N5O8P',PArg='C6H15N4O5P',Arg='C6H14N4O2',Glu='C5H9NO4',Gln='C5H10N2O3',Aminobutyrate='C4H9NO2',succinate='C4H6O4',pyruvate='C3H4O3',Lactate='C3H6O3',GSH='C10H17N3O6S',Methionine='C5H11NO2',G6P='C6H13O9P',FBP='C6H14O12P2',IMP='C10H13N4O8P',Inosine='C10H12N4O5',hypoxanthine='C5H4N4O')
def exact(formula):
    return sum(mass[k]*int(n or 1) for k,n in re.findall('([CHNOPS])([0-9]*)',formula))
def table(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def target(p,pol):
    out=[]
    for i,r in enumerate(table(next(p.glob('m_MTBLS12344*.tsv')))):
        mz=float(r['mass_to_charge']);t=float(r['retention_time'])
        if pol==('pos' if mz>exact(r['chemical_formula']) else 'neg'):
            out.append((f'cal{i}',mz,t))
    for k,f in candidates.items():
        for z in ([1,2] if 'P' in f else [1]):
            m=exact(f)/z+(H if pol=='pos' else -H)
            out.append((f'{k}_{z}',m,0));out.append((f'{k}_{z}i',m+delta/z,0))
    return out
def mapping(d,pol):
    t=d/('a_MTBLS12344_LC-MS_alternating_hilic_metabolite_profiling'+('-1' if pol=='neg' else '')+'.txt')
    a={}
    for r in table(t):
        k=r['MS Assay Name']; f=r['Derived Spectral Data File']
        assert k==r['Extract Name']
        if not f.endswith('.mzXML'):continue
        assert ('Positive' in f)==(pol=='pos') and k not in a
        if 'Exp' in k:assert Path(f).stem==k.split('_')[0]==Path(r['Raw Spectral Data File']).stem
        a[k]=(f,r['Sample Name'])
    assert len(a)==58 and len({t[0] for t in a.values()})==58
    return a
def read(p,pol,t):
    # Use sorted centroid data for all scans and keep ion intensity within three fixed mass windows.
    mass=np.array([i[1] for i in t])
    ppm=np.array([2.,5.,10.])*1e-6
    borders=np.stack([mass*(1+x[:,None]) for x in (-ppm,ppm)])
    times=[];q=[];mz=[];tic=[]
    for _,s in ET.iterparse(p):
        if not s.tag.endswith('}scan'):continue
        assert s.get('polarity')=={'pos':'+','neg':'-'}[pol]
        if s.get('msLevel')!='1':s.clear();continue
        rt=float(re.fullmatch(r'PT(\d+(?:\.\d+)?)S',s.get('retentionTime'))[1])
        u=s.find('{*}peaks')
        if u is None or not u.text:s.clear();continue
        b=base64.b64decode(u.text)
        if u.get('compressionType')=='zlib':b=zlib.decompress(b)
        else:assert u.get('compressionType','none')=='none'
        precision=int(u.get('precision'));endian='>' if u.get('byteOrder','network') in ['network','big'] else '<'
        m,y=np.frombuffer(b,dtype=endian+'f'+str(precision//8)).reshape(-1,2).astype(float).T
        assert np.all(np.diff(m)>=0) and len(m)==int(s.get('peaksCount'))
        lo,hi=np.searchsorted(m,borders)
        a=np.concatenate(([0.],np.cumsum(y)));c=np.concatenate(([0.],np.cumsum(m*y)))
        areas=a[hi]-a[lo]
        center=(c[hi[1]]-c[lo[1]])/np.maximum(areas[1],1e-20)
        tic.append(float(s.get('totIonCurrent')));times.append(rt);q.append(areas);mz.append(center);s.clear()
    assert np.all(np.diff(times)>0)
    return dict(times=np.array(times),q=np.array(q).transpose(1,2,0),mz=np.array(mz).T,tic=np.sum(tic),keys=np.array([i[0] for i in t]))
def locate(p,alt,file):
    here=p/'flyms'/file
    if not here.is_file() and 'Positive/' in file:here=alt/Path(file).name
    return here
if __name__=='__main__':
    d,alt,cache=map(Path,sys.argv[1:]);cache.mkdir(parents=True,exist_ok=True)
    records=[];ions=[]
    for pol in ['neg','pos']:
        t=target(d,pol)
        ions.extend([[pol,*v] for v in t])
        for i,(k,(file,lab)) in enumerate(mapping(d,pol).items()):
            f=locate(d,alt,file);h=digest(f);out=cache/(pol+'_'+k+'.npz')
            if not out.exists():
                tmp=out.with_suffix('.partial.npz')
                np.savez_compressed(tmp,**read(f,pol,t),sha256=h)
                tmp.replace(out)
            with np.load(out) as r:
                assert r['sha256']==h and list(r['keys'])==[x[0] for x in t]
                records.append([pol,k,lab,file,h,len(r['times']),r['tic']])
            if i%10==0:print(pol,i,k,flush=True)
    save('ions.tsv','mode label mz reference_seconds',ions)
    save('mz_inputs.tsv','mode assay sample_column derived_file sha256 scans TIC',records)
