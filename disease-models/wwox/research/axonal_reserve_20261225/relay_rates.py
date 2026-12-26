"""Initial catalytic velocity sensitivity from PMID 35198877, Table 1, Eq 3. No time course."""
import sys
from pathlib import Path
from math import inf
from pv_transfer import save


# Full-length human SARM1, NAD as substrate. One fitted curve per positive NMN level.
# NMN (micromolar) maps to Km (micromolar), Vmax (mU/mg), Kia (micromolar).
FITS={5:(44.1,39.7,385.1),10:(34.2,54.1,414.9),20:(44.6,88.2,787.0),50:(56.1,161.,1201.7)}


def rate(nmn,nad,kis):
    km,vmax,kia=FITS[nmn]
    return vmax*nad/((km+nad*(1+nad/kis))*(1+nad/kia))


def main(out):
    rows=[]
    for kis in [8000,inf]:
        for nmn in FITS:
            for nad in [50,62.5,100,125,225,250,450,500]:
                v=rate(nmn,nad,kis)
                rows.append([nmn,nad,nmn/nad,'infinity' if kis==inf else kis,*FITS[nmn],v,
                             v/rate(10,250,kis),rate(nmn,0.9*nad,kis)/v])
    save(out/'relay_rates.tsv','nmn_uM nad_uM ratio kis_limit km vmax kia rate_mU_mg vs_10_250 after_10pct_nad_loss_vs_current',rows)


if __name__=='__main__':
    main(Path(sys.argv[1]))
