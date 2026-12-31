"""Normal mouse hippocampus, selected processed local alignments. No Wwox comparison."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'terminal_timing_20261230'))
import bedwindows as bw
bw.spec.update(Gabbr1=(17,37020000,37076000,'+'))
if __name__=='__main__':bw.main(Path(sys.argv[1]),['Gabbr1'])
