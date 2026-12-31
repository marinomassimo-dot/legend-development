"""GRCh38.113 window and splice panel. Use a fresh cache, before stream.py."""
import sys,gzip,subprocess
from pathlib import Path
src=Path(__file__).resolve().parent
sys.path.insert(0,str(src.parent/'inhibitory_charge_20261230'))
from reads import scan
panel="""ADORA1 GABBR1 GABBR2 ADORA2A ADK NT5E ADA SLC29A1 SLC29A2 ADORA2B
GNAI1 GNAI2 GNAI3 GNAO1 SLC6A11 SLC6A1 RGS4 SNAP25 SYN1 SYT1 SYP
KCNJ3 KCNJ6 KCTD8 KCTD12 KCTD16 KCNJ9 APP CLSTN1 AJAP1 PIANP
WWOX ACTB HPRT1 TBP GUSB RPLP0 PPIA GAD1 GAD2 SLC32A1 SLC17A7 CAMK2A
MAP2 TUBB3 SOX2 SOX11 RBFOX3 DCX AQP4 ALDH1L1 GFAP ADCY1 ADCY5 GNAS
ENTPD1 CD38 ENPP1 ADORA3 CACNA1A CACNA1B ABAT SLC38A1 KCNQ2""".split()
windows={'shared':(203128842,341),'intron1':(203129183,205),
         'intron2':(203164851,205),'short':(203165056,205),
         'common1':(203165261,205),'common2':(203165466,205),
         'common3':(203165671,205),'inner':(203166545,205),
         'tail1':(203166750,205),'tail2':(203166955,205),
         'tail3':(203167160,205),'intron3':(203167406,205)}
def prepare(d):
    assert d.is_dir() and not list(d.glob('*.counts'))
    scan.targets.genes=set(panel)
    scan.prepare(d)
    ref=lambda name:d/('Homo_sapiens.GRCh38.'+name+'.fa.gz')
    genome=ref('dna.primary_assembly')
    with gzip.open(genome,'rt') as g:
        assert g.readline().startswith('>1 ')
        start=0
        parts=[]
        for l in g:
            assert not l.startswith('>')
            seq=l.strip()
            if start+len(seq)>=203128842:
                if not parts:offset=start+1
                parts.append(seq)
            start+=len(seq)
            if start>203167650:break
    sub=''.join(parts).upper()
    with (d/'window.tsv').open('w') as f:
        for label,(start,n) in windows.items():
            seq=sub[start-offset:start-offset+n]
            assert len(seq)==n
            for i in range(n-30):
                s=seq[i:i+31]
                if set(s)==set('ACGT'):print('ADORA1:'+label,s,sep='\t',file=f)
    run=lambda *a,**kw:subprocess.run(a,check=True,**kw)
    run('g++','-O3','-std=c++17',src/'unique.cpp','-lz','-o',d/'unique')
    with (d/'accepted.tsv').open('a') as f:
        run(d/'unique',d/'window.tsv',ref('cdna.all'),ref('ncrna'),genome,stdout=f)
    assert all('ADORA1:'+w+'\t' in (d/'accepted.tsv').read_text() for w in windows)
if __name__=='__main__':prepare(Path(sys.argv[1]).resolve())
