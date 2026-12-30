"""Stress-test target-specific enrichment of ambient RNA after the main mixture audit.
Run python3 escape256.py OUT after mixture256.py. Conservative necessary factors only.
"""
import csv,sys
from pathlib import Path
from ph242 import save
def run(o):
    with (o/'mixture256.tsv').open()as f:
        m={(r['recipient'],r['bins'],r['gene'],r['anchor'],r['arm']):r for r in csv.DictReader(f,delimiter='\t')}
    result=[]
    for key in m:
        if key[-1]!='0':continue
        c=m[key];k=m[(*key[:-1],'1')]
        t=float(c['recipient_CPM']);mx=float(c['max_import_CPM'])
        if mx<=0 or k['upper_intrinsic']=='NA':continue
        hi=float(k['upper_intrinsic'])
        # Permit contamination richer in target per marker than the observed donors.
        # The control intrinsic lower bound is max(0, t - multiplier * mx).
        result.append([*key[:-1],t,mx,hi,max(0,t-hi)/mx])
    save(o/'escape256.tsv','recipient bins gene anchor control_CPM imported_ceiling loss_clean_ceiling enrichment_needed_to_hide_decline',result)
if __name__=='__main__':run(Path(sys.argv[1]))
