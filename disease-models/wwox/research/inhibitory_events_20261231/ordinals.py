"""Co-order across six mixed libraries. Descriptive only, no cell fractions inferred."""
import csv,math,sys,gzip,statistics as st,hashlib
from pathlib import Path
from choices import rows,out
import itertools as it
def get(folder):
    f,=folder.glob('GSE156243*gz')
    h,fname=next(l for l in (out.parent/'inhibitory_window_20261231'/'bulk.sha256').read_text().splitlines() if 'GSE156243' in l).split()
    assert f.name==fname and hashlib.sha256(f.read_bytes()).hexdigest()==h
    counts={}
    with gzip.open(f,'rt')as fil:
        t=csv.DictReader(fil,delimiter='\t')
        hdr='cwt1 cwt2 cko1 cko2 cko3 cko4'.split()
        assert set(hdr)==set(t.fieldnames)-{'gene'}
        for row in t:
            if row['gene'] in counts:counts[row['gene']]=None
            else:counts[row['gene']]=[float(row[g])for g in hdr]
    return counts
def getchoices():
    results={}
    for r in rows('choices.tsv'):
        tag=r['contrast']+'_'+r['quality']
        u,v=[[int(r[f+'_'+k]) for k in ('C1','C2','K1','K2','K3','K4')] for f in ('selected','alternative')]
        results[tag]=[a/(a+b)for a,b in zip(u,v)]
    return results
def gm(a,words):
    return [st.geometric_mean(z)for z in zip(*[a[g]for g in words.split()])]
def divide(u,v):
    return [a/b for a,b in zip(u,v)]
def sign(n):return (n>0)-(n<0)
def concord(u,v,sub):
    pairs=[sign((u[i]-u[j])*(v[i]-v[j]))for i,j in it.combinations(sub,2)]
    return pairs.count(1),pairs.count(0),pairs.count(-1)
def save(f,header,rows):
    with open(f,'w')as stream:
        w=csv.writer(stream,delimiter='\t',lineterminator='\n')
        w.writerow(header.split())
        for row in rows:w.writerow([f'{x:.8g}'if isinstance(x,float)else x for x in row])
def main(folder):
    a=get(folder)
    choice=getchoices()
    panels={'cycling':'MKI67 TOP2A PCNA','early':'DCX SOX11 TUBB3','progenitor':'PAX6 SOX2 NES','neuronal':'SYN1 SYT1 SYP','astro':'AQP4 ALDH1L1 GFAP','inh':'GAD1 GAD2 SLC32A1','glu':'SLC17A7 CAMK2A GRIA1','nonref':'ACTB RPLP0 GUSB PPIA HPRT1 TBP'}
    vectors={k:gm(a,v)for k,v in panels.items()}
    for k in 'SLC12A5 SLC12A2 GRIN2A GRIN2B GABBR1 GABBR2 ADORA1 GAD1 GAD2 SLC32A1 SLC17A7 SYT1 SYT2 SNAP25 RBFOX3 MAPT DCX SLC6A1 SLC6A11'.split():vectors[k]=a[k]
    axes={}
    for tag in 'neuronal/nonref cycling/neuronal progenitor/neuronal early/neuronal astro/neuronal inh/glu SLC32A1/SLC17A7 GAD1/SLC17A7 GAD2/SLC17A7 GRIN2A/GRIN2B SLC12A5/SLC12A2 SYT2/SYT1 GABBR2/GABBR1 GABBR2/neuronal GABBR1/neuronal ADORA1/neuronal SNAP25/neuronal RBFOX3/DCX MAPT/DCX SLC6A11/SLC6A1'.split():
        u,v=tag.split('/')
        axes[tag]=divide(vectors[u],vectors[v])
    save('ordinal_levels.tsv','axis C1 C2 K1 K2 K3 K4',[[k,*v] for k,v in {**vectors,**axes,**choice}.items()])
    save('ordinal_tests.tsv','target axis across tie against withinKO tieKO againstKO between tieBet againstBet',(
        [x,y,*concord(u,v,range(6)),*concord(u,v,range(2,6)),*[sum(sign((u[i]-u[j])*(v[i]-v[j]))==k for i in [0,1]for j in range(2,6))for k in [1,0,-1]]]for x,u in choice.items()for y,v in {**axes,**choice}.items()if x!=y))
if __name__=='__main__':main(Path(sys.argv[1]))
