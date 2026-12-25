"""Small algebra checks for the figure interpretation. Includes synthetic counterexamples."""
import csv
import math
import argparse
from pathlib import Path


def estimates():
    # Dimensionless rate x = clearance rate * pulse duration. Label input is one unit per pulse.
    def retained(x):
        return -math.expm1(-x)/x
    yield ['illustration', 'same_input_label_accumulation', retained(0.2)/retained(2.0),
           'Equal labelled input. Different loss. No fit to the paper.']
    yield ['illustration', 'fixed_product_divided_by_larger_pool', 1/1.7,
           'No change in numerator. Denominator becomes 1.7 times as large.']
    yield ['illustration', 'both_adenylates_and_NAD_halved', 0.5/0.5,
           'NAD divided by ATP plus ADP unchanged. No sensor calibration assumed.']
    # Coordinates on the page rendered with pdftoppm -scale-to 1240 (Fig. 5 and ED5).
    # Indicative means only. Add a conservative reading envelope of +/-2 pixels at each bar.
    for title, baseline, top, value, ctrl, a51 in [
        ('ankle_CMAP_mV',288,181,8,267,232),
        ('sciatic_notch_CMAP_mV',289,178,8,271,243),
        ('sciatic_NAD_relative',352,203,3,303,269)]:
        for arm, bar in [('control',ctrl),('carrier',a51)]:
            yield ['visual', title+'_'+arm, (baseline-bar)*value/(baseline-top),
                   'Approximate bar height in PMID 42926506 v1. No individual data.']
        for label,delta in [('low',-2),('mid',0),('high',2)]:
            yield ['visual', title+'_fold_'+label, (baseline-a51+delta)/(baseline-ctrl-delta),
                   'Reading sensitivity only. Fixed baseline. No statistical interval.']
    # Fig. 2d cortex and DRG. Axes start at zero. pdftoppm -scale-to 1170 -x 70 -y 65.
    for name,y0,untreated,stress in [('cortical',431,360,391),('sensory',592,530,552)]:
        yield ['visual', name+'_relative_to_own_carrier_baseline', (y0-stress)/(y0-untreated),
               'Approximate stress to vehicle ratio within overexpression. No within-arm inference.']


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    folder = parser.parse_args().output
    folder.mkdir(exist_ok=True, parents=True)
    with (folder/'interpretation.tsv').open('w') as stream:
        writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
        writer.writerow(['kind','quantity','value','limit'])
        for kind,name,value,limit in estimates():
            writer.writerow([kind,name,round(value,3),limit])
