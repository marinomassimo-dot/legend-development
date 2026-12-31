"""Public tissue inputs and processing identical to 346. Run from data checkout, OUT."""
from pathlib import Path
import sys
import transfer346 as t

panels={
 'production':'CBS CTH MPST GOT1 GOT2 CARS1 CARS2 DAO'.split(),
 'clearance':'SQOR ETHE1 TST SUOX COQ2 COQ4 COQ7 COQ9 NFS1 TXN2 TXNRD2'.split(),
 'cysteine':'SLC1A1 SLC7A11 GCLC GCLM GSS GSR GPX1 SLC1A2 SLC1A3 SLC3A2'.split(),
 'current':'KCNB1 KCNB2 KCNS3 KCNJ8 KCNJ11 ABCC8 ABCC9 KCNQ2 KCNQ3 KCNQ5 KCNMA1 KCNMB4'.split(),
 'context':'RGS5 PDGFRB ACTA2 PECAM1 ALDH1L1 AQP4 SOX9 PVALB GAD1 GAD2 SLC17A7 CAMK2A'.split()
}
# Reuse the published normalization and omission code exactly. Includes its contact references.
def main(out):
    t.panels=lambda:dict(panels)
    import tempfile
    with tempfile.TemporaryDirectory() as path:
        root=Path(path)
        t.main(root)
        (out/'sulfur358.tsv').write_bytes((root/'transfer346.tsv').read_bytes())

if __name__=='__main__':main(Path(sys.argv[1]))
