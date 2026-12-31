"""Public UCSC processed vectors. Select by prespecified regulator and energy roles."""
from tools_vt import *
import expanded
extra='Tbc1d24 Ncoa7 Oxr1 Meak7 Tldc2 Tmem175 Mcoln1 Dmxl1 Rptor Mtor Slc9a6 Oxct1 Acat1 Bdh1 Bsg Emb Slc16a7'.split()
def download(p,prev,mix):
    expanded.extra=[k for k in extra if not any((d/(k+'.bin')).exists()for d in (p,prev,mix))]
    expanded.fetch(p,mix)
if __name__=='__main__': download(*map(Path,sys.argv[1:]))
