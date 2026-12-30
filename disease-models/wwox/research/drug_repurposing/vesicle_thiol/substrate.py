"""Public MTBLS12344 targeted acquisition. Apply earlier technical filters before any genotype contrast."""
from pathlib import Path
import numpy as np
import sys
import traces,peaks,spectra
from tools_vt import tsv,sha,write

panel=dict(GSH='C10H17N3O6S',Glu='C5H9NO4',Gln='C5H10N2O3',OxoPro='C5H7NO3',
 gGC='C8H14N2O5S',CysGly='C5H10N2O3S',Gly='C2H5NO2',Ser='C3H7NO3',
 ophthalmate='C11H19N3O6',GluAbu='C9H16N2O5',Abu='C4H9NO2',Ala='C3H7NO2',
 cystathionine='C7H14N2O4S',homocysteine='C4H9NO2S',Met='C5H11NO2S',MetO='C5H11NO3S',
 GluGlu='C10H16N2O7',GluGly='C7H12N2O5',GluAla='C8H14N2O5',GluAlaGly='C10H17N3O6',
 NAcCys='C5H9NO3S',GSH_sulf='C10H17N3O9S',mixed='C13H22N4O8S2')

def target(d,pol):
    t=[]
    for tag,f in panel.items():
        m=traces.exact(f)+(traces.H if pol=='pos' else -traces.H)
        t.extend([(tag,m,0),(tag+'i',m+traces.delta,0)])
    return t

def main(d,alt,cache):
    cache.mkdir(parents=True,exist_ok=True)
    records={(r['mode'],r['assay']):r for r in tsv('../vesicle_reacidification/mz_inputs.tsv')}
    limits=[]
    for pol in ['neg','pos']:
        t=target(d,pol)
        for i,(k,(file,lab)) in enumerate(traces.mapping(d,pol).items()):
            f=traces.locate(d,alt,file)
            h=records[pol,k]['sha256']
            out=cache/(pol+'_'+k+'.npz')
            if not out.exists():
                assert sha(f)==h
                tmp=out.with_suffix('.partial.npz')
                np.savez_compressed(tmp,**traces.read(f,pol,t),sha256=h)
                tmp.replace(out)
            with np.load(out) as r:
                assert r['sha256']==h and list(r['keys'])==[x[0] for x in t] and len(r['times'])==int(records[pol,k]['scans'])
            if i%10==0:print(pol,i,k,flush=True)
            with f.open('rb') as raw:
                import re
                s=re.search(b'<scan\\s[^>]*>',raw.read(65536))
                assert s
                attrs=dict((a.decode(),b.decode()) for a,b in re.findall(b'(\\w+)="([^"]+)"',s[0]))
            limits.append([pol,k]+[attrs.get(x) for x in ('startMz','endMz','lowMz','highMz')])
    write('substrate_range','mode assay start end low high',limits)
    def save(n,h,v):
        if n=='calibration.tsv':return
        if n=='peak_areas.tsv':
            base={(r['mode'],r['ion'],r['assay']):float(r['area']) for r in tsv('../vesicle_reacidification/redox_peak_areas.tsv') if r['ion'] in ('GSH_1','Glu_1') and r['peak']=='1'}
            assert len(base)==232
            z=[i for i in v if i[1] in ('GSH','Glu') and i[2]==1]
            assert len(z)==232 and all(abs(base[i[0],i[1]+'_1',i[3]]-i[5])<.001 for i in z)
        traces.save('substrate_'+n,h,v)
    peaks.target=target
    peaks.save=save
    peaks.main(d,cache)
    spectra.save=save
    spectra.table=lambda p:traces.table(Path('substrate_'+p.name))
    spectra.main(d)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
