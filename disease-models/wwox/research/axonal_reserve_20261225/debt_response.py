"""Contrasts of reported means. Separate interventions and endpoints, no covariance assumed."""
from pathlib import Path
import argparse
from pv_transfer import save

def run(out):
    rows=[]
    for endpoint,normal,injury,mix in [('basal',273.18,138.32,209.7),('maximal',652.75,81.24,397.7),('reserve',379.57,-57.08,187.3)]:
        rows.append([endpoint,normal,injury,mix,mix/normal,(mix-injury)/(normal-injury),mix/normal-1])
    save(out/'debt_respiration.tsv','OCR control injured substrate fraction_control fraction_deficit_closed fractional_gap',rows)
    save(out/'debt_preserved.tsv','PMID endpoint ratio_to_control',[
        [24987120,'NAD',48.36/128.10],[24987120,'ATP',.3001/.337],[24987120,'basal_ECAR',6.69/6.32],
        [38339211,'glucose_signal',.798],[38339211,'population_spike_integral',.993]])
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('out',type=Path)
    run(p.parse_args().out)
