"""Small offline replay from the shipped aggregates. Run with Python 3.12. No network required."""
from pathlib import Path
import tempfile,shutil,sys,math
from statistics import geometric_mean as gm
import isoforms
import importlib
base=Path(__file__).resolve().parent
def close(x,y):assert math.isclose(x,y,abs_tol=1e-5,rel_tol=1e-5),(x,y)
def main():
    with tempfile.TemporaryDirectory() as temp:
        o=Path(temp)
        for t in ['counts','libraries','link','exon_map']:shutil.copyfile(base/(t+'.tsv'),o/(t+'.tsv'))
        isoforms.replay(o,o)
        importlib.import_module('long').main(o)
        for f in ('local','relative','events','event_counts','event_rpm','mask','long_counts','long_results'):
            assert (o/(f+'.tsv')).read_bytes()==(base/(f+'.tsv')).read_bytes(),f
        print('8 tables identical')
    def data(s):return isoforms.read(base/(s+'.tsv'))
    m={(q['delay'],q['group']):[float(q[g])for g in ('off_s','on_s')]for q in data('late_units')if q['unit']=='mouse'}
    for t in data('margins/duration'):
        d=t['delay']
        v,p=m[d,'GFP'];k,b=m[d,'KCC2']
        close(float(t['seconds']),dict(vs_PV=b-p,vs_KCC2=b-k,vs_neither=b-v,interaction=b-k-p+v,vs_best_other=b-min(v,p,k))[t['contrast']])
    print('20 duration comparisons from reported precision')
    x=data('pump_alt')
    z=0
    for t in data('pump_alt_summary'):
        m=t['measurement']
        if m not in x[0]:continue
        a,b=[gm(float(u[m])for u in x if u['region']==t['region'] and u['arm']==k)for k in ('control','loss')]
        close(b/a,float(t['ratio']));z+=1
    assert z==32
    print('32 pump comparisons from rounded aggregate inputs')
    for t in data('kinetic_window'):
        dt=(float(t['pulse'])-1)/10
        bound=math.exp(-dt*(1/float(t['tau_aug'])-1/float(t['tau_ref'])))
        close(bound,float(t['min_retained_ratio']))
        close(100-bound*(100-float(t['measured_ref'])),float(t['maximum_aug_under_assumptions']))
    print('Kinetic model upper limits checked')
if __name__=='__main__':main()
