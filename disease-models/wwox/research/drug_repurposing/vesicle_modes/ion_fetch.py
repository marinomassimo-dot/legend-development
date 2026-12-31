"""Small public UCSC vector extension, exact feature and byte-length checks."""
from tools_vt import *
import expanded
extra='Hcn1 Hcn2 Hcn3 Hcn4 Adcy10 Adcy1 Adcy5 Pde4b Pde4d Atp6v0d1 Atp6v1b2 Slc9a7 Slc9a6 Prkaca Prkar1a Adora2a Gclc Gclm Gss Gsr Gpx1'.split()
def fetch(p,r,d):
    expanded.extra=[g for g in extra if not any((k/(g+'.bin')).exists()for k in (p,r))]
    expanded.fetch(p,d)
if __name__=='__main__':fetch(*map(Path,sys.argv[1:]))
