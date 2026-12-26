"""Sensitivity of single-substrate SARM1 kinetics and two independent denominator checks."""
import csv,math,argparse,hashlib,zipfile,xml.etree.ElementTree as ET
from pathlib import Path
from statistics import geometric_mean as gm
from pv_transfer import save

def kinetics(out):
    # PMID 35198877, Table 1, full-length hSARM1, NADP substrate only.
    rows=[]
    for nmn,km,vmax,kis in [(0,66.9,14.3,132),(5,29.3,15.7,52.7),(10,45.9,29.9,57.4),(20,45,52.2,60),(50,91.7,98.1,48)]:
        for kia in [8000,math.inf]:
            def v(s):
                return vmax*s/((km+s*(1+s/kis))*(1+s/kia))
            # Positive root of km = s^2 (1/kis + 1/kia + 2s/(kis*kia)).
            a,b=0.,4000.
            for _ in range(60):
                mid=(a+b)/2
                if mid**2*(1/kis+1/kia+2*mid/(kis*kia))<km:a=mid
                else:b=mid
            for s in [15,25,50,75,100,150,200,300,500]:
                rows.append([nmn,km,vmax,kis,kia if math.isfinite(kia) else 'infinite',mid,s,v(s),v(s)/v(50),v(s)/v(mid)])
    save(out/'debt_kinetics.tsv','NMN Km Vmax Kis Kia peak_NADP NADP rate vs_50 fraction_peak',rows)

def protein(path,out):
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='ab0bfdaa21d22f3cb022b8cd9ef99daf082ca0ac4f303fac34891fe077b9552e'
    with zipfile.ZipFile(path) as z:
        strings=[''.join(x.itertext()).strip() for x in ET.fromstring(z.read('xl/sharedStrings.xml'))]
        tab=ET.fromstring(z.read('xl/worksheets/sheet1.xml'))
    rows=[]
    for row in tab.findall('.//{*}row'):
        vals={}
        for c in row.findall('{*}c'):
            v=c.findtext('{*}v')
            if v:vals[c.get('r')[0]]=strings[int(v)] if c.get('t')=='s' else v
        if vals.get('A','').endswith('_MOUSE'): rows.append(vals)
    result=[]
    for name in ['6PGD','NQO1','GSHR','G6PD','NADK2','NADKD','NADK']:
        hits=[v for v in rows if v['A']==name+'_MOUSE']
        result.append([name,len(rows),len(hits),*[float(hits[0][i]) if hits else 'NA' for i in 'DE']])
    save(out/'debt_protein.tsv','literal_mouse_ID_without_suffix listed hits mean_fold SD',result)

def denominators(out):
    with (out/'debt_controls.tsv').open() as f:
        v={r['gene']:[float(r[x]) for x in ('KO1','KO2','KO3','KO4','WT1','WT2')] for r in csv.DictReader(f,delimiter='\t') if r['denominator']=='CPM'}
    rows=[]
    for gene,base in [('SARM1','NMNAT2'),('CD38','GJA1'),('GJD2','GJA1'),('NADK2','NADK'),('PARP1','NAMPT')]:
        y=[a/b for a,b in zip(v[gene],v[base])]
        folds=[gm(t for i,t in enumerate(y[:4]) if i!=k)/gm(t for i,t in enumerate(y[4:],4) if i!=k) for k in range(-1,6)]
        rows.append([gene,base,*y,folds[0],min(folds[1:]),max(folds[1:])])
    save(out/'debt_pair.tsv','gene reference KO1 KO2 KO3 KO4 WT1 WT2 fold omit_min omit_max',rows)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('sheet',type=Path)
    p.add_argument('out',type=Path)
    a=p.parse_args()
    kinetics(a.out)
    protein(a.sheet,a.out)
    denominators(a.out)
