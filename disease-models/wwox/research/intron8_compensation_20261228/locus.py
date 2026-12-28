"""Reproduce the assembled-component check. Run with hg38.agp.gz and clone.embl, or with the two relevant assembly lines supplied."""
from pathlib import Path
import sys,gzip
if len(sys.argv)>1:
 with gzip.open(sys.argv[1],'rt') as f:
  hits=[x for x in f if 'AC046158.6' in x and x.startswith('chr16\t')]
 assert len(hits)==1
 lines=Path(sys.argv[2]).read_text().splitlines()
 assert lines[0].endswith('150361 BP.') and any('RP11-264L1' in x for x in lines if x.startswith('DE'))
 Path('component.txt').write_text(hits[0]+lines[0]+'\n'+next(x for x in lines if x.startswith('DE'))+'\n')
chrom,left,right,part,kind,clone,a,b,strand=Path('component.txt').read_text().splitlines()[0].split()
lo,hi=int(left)-1,int(right)
intron=(78432752,79211607)
window=(79003033,79030263)
assert int(b)-int(a)+1==hi-lo and intron[0]<lo<hi<window[0]<window[1]<intron[1]
print('GRCh38 component, BED',chrom,lo,hi,sep='\t')
print('assembled_bp',hi-lo,'fraction_of_intron',(hi-lo)/(intron[1]-intron[0]),'distance_to_window_bp',window[0]-hi,sep='\t')
