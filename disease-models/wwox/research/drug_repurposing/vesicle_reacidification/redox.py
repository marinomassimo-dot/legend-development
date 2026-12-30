"""Re-use RA3 raw files and unchanged technical filters to challenge a reduced-only interpretation."""
from traces import *
import peaks,spectra
def redox(d,pol):
    t=[]
    for tag,f in [('GSH','C10H17N3O6S'),('GSSG','C20H32N6O12S2'),('Cys','C3H7NO2S'),('CySS','C6H12N2O4S2'),('CysGly','C5H10N2O3S'),('gGC','C8H14N2O5S'),('Glu','C5H9NO4'),('OxoPro','C5H7NO3'),('NADPH','C21H30N7O17P3'),('NADP','C21H28N7O17P3')]:
        for z in ([1,2] if tag in ('GSSG','NADPH','NADP') else [1]):
            m=exact(f)/z+(H if pol=='pos' else -H)
            t.extend([(f'{tag}_{z}',m,0),(f'{tag}_{z}i',m+delta/z,0)])
    return t
def main(d,alt,cache):
    cache.mkdir(parents=True,exist_ok=True)
    records={(r['mode'],r['assay']):r for r in table(Path('mz_inputs.tsv'))}
    for pol in ['neg','pos']:
        t=redox(d,pol)
        for i,(k,(file,lab)) in enumerate(mapping(d,pol).items()):
            f=locate(d,alt,file);h=records[pol,k]['sha256'];out=cache/(pol+'_'+k+'.npz')
            if not out.exists():
                assert digest(f)==h
                tmp=out.with_suffix('.partial.npz')
                np.savez_compressed(tmp,**read(f,pol,t),sha256=h)
                tmp.replace(out)
            with np.load(out) as r:
                assert r['sha256']==h and list(r['keys'])==[x[0] for x in t] and len(r['times'])==int(records[pol,k]['scans'])
            if i%10==0:print(pol,i,k,flush=True)
    def write(n,h,v):
        if n=='cal_ions.tsv':return
        if n=='peak_areas.tsv':
            a={(r['mode'],r['ion'],r['assay']):r for r in table(Path(n)) if r['peak']=='1'}
            for i in v:
                if i[1] in ('GSH_1','Glu_1') and i[2]==1:
                    assert abs(float(a[i[0],i[1],i[3]]['area'])-i[5])<.001
        save('redox_'+n,h,v)
    peaks.target=redox;peaks.save=write
    peaks.main(d,cache)
    spectra.save=write
    spectra.table=lambda p:table(Path('redox_'+p.name))
    spectra.main(d)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
