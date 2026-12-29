"""Relative SNAT3 driving quotient at fixed extracellular sodium. No flux prediction."""
from pathlib import Path
import csv
P=Path(__file__).parent
def relative(na,gln,ph):return na*gln*10**ph
if __name__=='__main__':
    with (P/'gradients.tsv').open('w') as stream:
        w=csv.writer(stream,delimiter='\t',lineterminator='\n')
        w.writerow('Na_i_fold Gln_gradient_fold shift_pHi_minus_pHo Q_relative Gln_gradient_for_parity'.split())
        for na in (.7,.8,.9,1.,1.1):
            for gln in (1,1.1,1.25,1.5):
                for ph in (-.1,0.,.1):
                    w.writerow([na,gln,ph,round(relative(na,gln,ph),6),round(1/relative(na,1,ph),6)])
