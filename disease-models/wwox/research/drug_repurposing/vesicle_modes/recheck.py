"""Recompute the severity-matched sensitivity replacing only the Tbc1d24 bulk component."""
import gate_check as a,late_check as b
from tools_vt import *
import tempfile,contextlib
orig=a.bulk
def run(path,files):

    size=load('netrin.tsv','site component')
    rows=[]
    for key in ('all','without_Ntn3','coding_pair','long'):
        fold=float(size['Syn_H',key]['fold'])
        def masked(f):
            v=orig(f)
            assert abs(v['TBC1D24']-float(size['Syn_H','all']['fold']))<1e-8
            return dict(v,TBC1D24=fold)
        a.bulk=b.bulk=masked
        with tempfile.TemporaryDirectory()as temp,contextlib.chdir(temp):
            a.run(path,files)
            b.run(files)
            for x in tsv('selection_background.tsv'):
                if x['k']=='100' and x['match']=='pooled_severity':
                    rows.append(['juvenile',x['gate'],x['mode'],key,fold,x['at_or_below'],x['median_bulk']])
            for x in tsv('late_match.tsv'):
                if x['condition_p17']=='1':rows.append(['late',x['region'],x['basis'],key,fold,x['near_above'],x['p17_median']])
    write('recheck','data gate mode defn P17_fold as_extreme_of_100 neighbor_median',rows)
if __name__=='__main__':run(*[Path(k).resolve() for k in sys.argv[1:3]])
