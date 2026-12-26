"""Sensitivity of intracellular amount to unknown total labelled pool. No fitted kinetic model."""
from pathlib import Path
import argparse
from pv_transfer import save


def main(out):
    # PMID 41830672 Fig. 3c–e. Results estimates except read-offs as marked.
    f=[('DHA',30,36,50,'15 DIV fraction estimated from panel'),
       ('DHA',180,60,26,'15 DIV plateau approximated from panel'),
       ('AA',60,70,31,'text')]
    rows=[]
    for form,t,e,l,note in f:
        for ratio in (.5,1,1.5,2,2.5,3):
            rows.append([form,t,e,l,note,e/l,ratio,ratio*l/e])
    save(out/'ascshift_balance.tsv','form min percent15 percent30 basis parity_total30_over_15 assumed_total30_over_15 implied_AA30_over_15',rows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('out',type=Path)
    main(p.parse_args().out)
