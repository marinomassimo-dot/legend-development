"""Append extra identity flags to a separate input list."""
from pathlib import Path
import json,sys
from inputs import orthogonal
d=Path(sys.argv[1])
print(Path(__file__).with_name('mosaic.sha256').read_text(),end='')
a=json.loads((d/'index.json').read_text())
for k in 'Pecam1 Cldn5 Flt1 Aqp4 Slc1a2 Aldh1l1 Mog Plp1'.split():
    orthogonal.get(d,k+'.bin','exprMatrix.bin',a[k])
