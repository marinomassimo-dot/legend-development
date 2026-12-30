"""Cross-check a conditional PV signal with the public mosaic. python3 regulator.py CACHE/MOSAIC OUT."""
from pathlib import Path
import sys,tempfile,csv
from collections import defaultdict
from statistics import geometric_mean as gm
from footprints import extract,save
from isoforms import read
panel='Nptn Bsg Atp2b1 Atp2b2 Gabra1'.split()
targets='Wwox Ppargc1a Atp2b2 Bsg Slc12a5 Syt2 Cplx1'.split()
def run(source,out):
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp)
        extract(source,d,'regulator.sha256',targets)
        data=read(d/'by_litter.tsv')
        (out/'support.tsv').write_bytes((d/'support.tsv').read_bytes())
    vals=defaultdict(list)
    for r in data:
        if r['gene'] in panel+targets+['Pvalb','Kcnc1']:
            vals[r['population'],r['match'],r['target'],r['gene']].append(r)
    results=[]; joined=defaultdict(dict)
    for (pop,mode,lab,g),q in sorted(vals.items()):
        for c in ('non','safe'):
            def ratio(drop=None):
                den=sum(float(s[c]) for s in q if s!=drop)
                return sum(float(s['observed']) for s in q if s!=drop)/den if den else None
            x=ratio()
            if x is None:continue
            omit=[ratio(s) for s in q if ratio(s)!=None]
            if not omit:continue
            a,b=min(omit),max(omit)
            results.append([pop,mode,lab,g,c,len(q),sum(int(t['umi'])for t in q),x,a,b])
            joined[pop,mode,lab,c][g]=x,a,b
    summary=[]
    for (pop,mode,lab,c),m in sorted(joined.items()):
        genes=[g for g in panel if g!=lab and g in m]
        values=[m[g][0]for g in genes]
        r=gm(values)if values and min(values)>0 else None
        summary.append([pop,mode,lab,c,m.get(lab,[None])[0],len(genes),sum(x<1 for x in values),sum(m[g][2]<1 for g in genes),r])
    save(out,'ratios','population matching label gene reference litters umi ratio omit_min omit_max',results)
    save(out,'summary','population matching label reference self panel lower stable_lower geometric_ratio',summary)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
