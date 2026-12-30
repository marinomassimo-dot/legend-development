"""Only the two prespecified read lengths at the same fragment distribution."""
from pathlib import Path
import sys
out=Path(__file__).resolve().parent
sys.path.insert(0,str(out.parent))
from quant_summary import main
if __name__=='__main__':main(Path(sys.argv[1]),out,['raw','crop'])
