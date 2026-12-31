"""Public processed gene vectors. Optional focused extension beyond ion_fetch."""
from tools_vt import *
import expanded
extra='Pde3a Pde3b Mt3 Slc30a3 Atp4a Atp4b Atp12a Mcoln1 Pde4b Pde4d Pde1a Pde1b Pde2a Pde7a Pde10a'.split()
def fetch(p,r,d):
    expanded.extra=[g for g in extra if not any((k/(g+'.bin')).exists()for k in (p,r))]
    expanded.fetch(p,d)
if __name__=='__main__':fetch(*map(Path,sys.argv[1:]))
