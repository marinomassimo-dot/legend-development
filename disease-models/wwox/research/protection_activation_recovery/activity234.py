from pathlib import Path
import sys,zipfile,io
import xml.etree.ElementTree as E
d=Path(sys.argv[1])

z=zipfile.ZipFile(io.BytesIO(zipfile.ZipFile(d/'sciadv.aef6777_table_s1.zip').read('aef6777_table_s1.xlsx')))
sheets=[s.get('name')for s in E.fromstring(z.read('xl/workbook.xml')).iter()if s.tag.endswith('}sheet')]
ss=[''.join(k.itertext())for k in E.fromstring(z.read('xl/sharedStrings.xml'))]
def read(i):
 with z.open('xl/worksheets/sheet%d.xml'%i)as f:
    for event,r in E.iterparse(f,events=['end']):
        if r.tag.endswith('}row'):
            el={}
            for c in r:
                v=c.findtext('{*}v')
                if v is not None:el[c.get('r').rstrip('0123456789')]=ss[int(v)] if c.get('t')=='s' else float(v) if c.get('t')in [None,'n']else v
            yield int(r.get('r')),el
            r.clear()

import hashlib,math
from junction215 import *
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),' '.join(header),[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
assert hashlib.sha256((d/'sciadv.aef6777_table_s1.zip').read_bytes()).hexdigest()=='5a2bd4370ac6673f96f73f3ccf54bc0b5f84a770c500599d94ca556d956a59e1'
panels={'ion':'Atp1a2 Atp1b2 Kcnj10 Slc1a2 Aqp4 Snta1 Gja1 Slc6a11 Gabbr1','redox':'Slc7a11 Nqo1 Gclc Gclm Gsr Gss Gpx1 Sod2 Hmox1 Nfe2l2','context':'Atp1a1 Atp1a3 Atp1b1 Atp1b3 Aldh7a1 Esr1 Wwox Abat Aldh5a1'}
def main():
    out=Path(sys.argv[2])
    sets={k:set(v.split())for k,v in panels.items()}
    sets['selected']={g for i,r in read(10)if i>1 for g in r['B'].split(';') if g}
    genes=set.union(*sets.values())
    def pull(s):
        tab={}
        for i,r in read(s):
            if i==1:
                assert r['C']=='log2FoldChange'
                continue
            g=r.get('A','')
            if g in genes:
                assert g not in tab
                tab[g]=[float(r[j]) if isinstance(r.get(j),(float,int)) else np.nan for j in 'BCDG']
        return tab
    a,b,c=map(pull,[2,5,6])
    rows=[]
    for g in sorted(genes):
        raw,u,t=(m.get(g,[np.nan]*4) for m in (a,b,c))
        delta=t[1]-u[1]
        se=math.hypot(u[2],t[2])
        rows.append([g,','.join(k for k in sets if g in sets[k]),*raw,*u,*t,delta,se,math.erfc(abs(delta)/se/2**.5) if se else np.nan,abs(u[1])-abs(t[1])])
    save(out,'contrasts',['gene','panel']+[a+'_'+k for a in ('global','astro','astro_sfn') for k in ('mean','lfc','se','adj')]+['delta','rss_if_independent','nominal_if_independent','absolute_gap_shrink'],rows)
    for k,s in sets.items():
        vals=np.array([[r[7],r[11],r[16],r[17]] for r in rows if r[0]in s])
        h=vals[np.isfinite(vals).all(axis=1)]
        print(k,len(s),len(h),'closer',sum(h[:,3]>0),'cross',sum(h[:,0]*h[:,1]<0),'nom',sum(h[:,2]<.05),'medians',np.median(h,axis=0))
    for r in rows:
        if r[1]!='selected':print(r[0],*(round(r[i],4)if type(r[i])!=str else r[i]for i in [3,7,9,11,13,14,16]))
if __name__=='__main__':main()
