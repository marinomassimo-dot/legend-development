"""Public NeMO corrected mouse BED12. Finite genomic windows as in N7. CACHE [GENES...]."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'terminal_timing_20261230'))
import bedwindows as bw
bw.spec.update(Unc13a=(8,71594000,71674000,'-'),Stxbp1=(2,32756000,32849000,'-'),Unc13b=(4,43032000,43269000,'+'))
if __name__=='__main__':bw.main(Path(sys.argv[1]),sys.argv[2:]or['Unc13a'])
