"""Small public extension. Fetch the named features after flags.py."""
from pathlib import Path
import json,sys
from inputs import orthogonal
if __name__=='__main__':
    d=Path(sys.argv[1])
    print(Path(__file__).with_name('flags.sha256').read_text(),end='')
    a=json.loads((d/'index.json').read_text())
    for k in 'Gabrb2 Gabrb3 Gabra3 Dcx Sox11 Calb1'.split():
        orthogonal.get(d,k+'.bin','exprMatrix.bin',a[k])
