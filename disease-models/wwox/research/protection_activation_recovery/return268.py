"""Bounds conditional on nesting and event normalization. Standard library only."""
import csv
import math
from pathlib import Path
import sys

# PMID 27358457, Results associated with Fig 5E,F (units = duration of network event).
# peak, count_peak, end, SEM_end, count_end
pairs = {
 'zero_Mg':((.713,25,1.388,.075,25),(1.345,30,3.690,.230,21)),
 'zero_Cl':((.624,63,1.361,.040,62),(1.114,85,3.115,.141,39)),
}


def sided(mu, se, n, cut, side):
    # Finite-sample moment inequality: observed equal-weight variance=(n-1)*SEM**2.
    # Pad the last printed decimal. Assumes exactly n equally weighted timing units.
    v=(n-1)*(se+.0005)**2
    distance=(mu-cut)*side-.0005
    if distance<=0:
        return n
    return math.floor(n*v/(v+distance**2)+1e-10)


def run(out):
    rows=[['condition','astro_peak','neuron_peak','astro_return','neuron_return',
           'post_end_ratio','minimum_neuron_if_nested','missing_neuron_avg',
           'required_missing_astro_for_tie','cut','latest_astro_max_n','total_astro',
           'latest_neuron_min_n','total_neuron','reported_astro_max_fraction',
           'reported_neuron_min_fraction','full_astro_max_fraction','full_neuron_min_fraction']]
    for name,(a,b) in pairs.items():
        ap,na,am,ase,ar=a
        bp,nb,bm,bse,br=b
        for missing in (0,1,1.5,2,3):
            new=(br*bm+(nb-br)*missing)/nb
            tie='NA' if na==ar else (new*na-ar*am)/(na-ar)
            for cut in (1.75,2,2.25,2.5):
                late_a=sided(am,ase,ar,cut,-1)
                late_b=br-sided(bm,bse,br,cut,1)
                rows.append([name,ap,bp,am,bm,(bm-1)/(am-1),bm*br/nb,missing,tie,cut,
                             late_a+na-ar,na,late_b,nb,late_a/ar,late_b/br,
                             (late_a+na-ar)/na,late_b/nb])
    with (out/'return268.tsv').open('w',newline='') as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        for r in rows:
            writer.writerow([f'{x:.7g}' if isinstance(x,float) else x for x in r])


if __name__=='__main__':
    run(Path(sys.argv[1]))
