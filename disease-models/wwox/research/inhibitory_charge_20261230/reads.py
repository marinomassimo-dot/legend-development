"""Public GSE156243 aggregate junction replay. python3 -B reads.py FRESH_SCRATCH.
See the adjacent README for public inputs and storage. Existing files are retained.
"""
import sys
from pathlib import Path
src=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(src/'vesicle_recovery_20261230'))
import readcheck as scan
panel="""NPTN BSG EMB ATP2B1 ATP2B2 ATP2B3 ATP2B4
GABRA1 GABRA2 GABRA3 GABRA4 GABRA5 GABRA6 GABRB1 GABRB2 GABRB3 GABRG1 GABRG2 GABRG3 GABRD GPHN ARHGEF9 LHFPL4 SHISA7 NLGN2
SLC12A5 SLC12A2 SLC12A4 SLC12A6 SLC12A7 WNK1 WNK3 STK39 OXSR1 CKB ATP1A3 ATP1A2 KCNJ10 SLC4A8 CA7 CA2
KCNC1 KCNC2 KCNC3 KCNC4 SCN1A SCN2A KCNQ2 KCNQ3 PVALB SST GAD1 GAD2 SLC32A1 SLC6A1
SLC17A7 CAMK2A SATB2 SYN1 SNAP25 SYT1 SYP MAP2 TUBB3 SOX2 SOX11 RBFOX3 DCX AQP4 ALDH1L1 GFAP
ACTB HPRT1 TBP GUSB RPLP0 PPIA WWOX""".split()
if __name__=='__main__':
    d=Path(sys.argv[1]).resolve()
    assert d.is_dir()
    scan.targets.genes=set(panel)
    scan.prepare(d)
    scan.run(d,('accepted',))
