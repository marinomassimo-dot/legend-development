"""Public NeMO corrected mouse BED12. Only aligned start blocks intersecting the gene region on the assigned strand."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'terminal_timing_20261230'))
import bedwindows as bw
bw.spec.update(Syn2=(6,115104000,115282006,'+'),Cplx1=(5,108498000,108550024,'-'))
if __name__=='__main__':bw.main(Path(sys.argv[1]),sys.argv[2:] or ['Syn2','Cplx1'])
