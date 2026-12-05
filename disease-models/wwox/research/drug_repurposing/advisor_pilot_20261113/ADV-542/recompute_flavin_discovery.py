"""ADV-542: independent re-run of the riboflavin discovery-side contrasts (juvenile mouse bulk, human organoid) into a scratch file,
using the dossier's own loader on the held GEO files; the tracked screen.tsv is not touched.
usage: recompute_flavin_discovery.py <files root> <output tsv>"""
import sys
from pathlib import Path
REPO = Path(__file__).resolve().parents[2] / 'continuous_compounds'
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / 'creatine'))
sys.path.insert(0, str(REPO / 'thiamine'))
from thiamine.screen import run
run(Path(sys.argv[1]), 'Slc52a1 Slc52a2 Slc52a3 Rfk Flad1'.split(), Path(sys.argv[2]), missing_value='NA')
