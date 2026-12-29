"""Read the unaltered page 8 panel B and E raster in Harder et al. SI.
Usage: python3 -B pair_retina.py /path/to/pnas.2014213117.sapp.pdf
Dependencies: pdfimages (Poppler), numpy. No optical reconstruction of samples.
"""
from pathlib import Path
import tempfile,subprocess,itertools,sys,hashlib
import numpy as np
from fraction_tables import emit

path=Path(sys.argv[1])
assert hashlib.sha256(path.read_bytes()).hexdigest()=='e6e31c45d812c68aab7a986ae60ea23073ab788cd86b6281e8691d1990339304'
with tempfile.TemporaryDirectory() as td:
    subprocess.run(['pdfimages','-f','8','-l','8',str(path),td+'/fig'],check=True)
    with open(td+'/fig-000.ppm','rb') as f:
        assert f.readline().strip()==b'P6' and f.readline().strip()==b'2726 868'
        assert f.readline().strip()==b'255'
        a=np.frombuffer(f.read(),np.uint8).reshape((868,2726,3))
def bands(mask):
    return [(u,v-1) for u,v in np.flatnonzero(np.diff(np.r_[False,mask,False].astype(int))).reshape(-1,2)]
def bar(x):
    y=[u for u,v in bands(a[:680,x].min(axis=1)<140) if v-u>100]
    assert len(y)==1
    return y[0]+1 # centre of leading border
def box(x):
    lines=[(u+v)/2 for u,v in bands(a[:620,x].max(axis=1)<85)if u>=285]
    assert len(lines)==3,lines
    return lines[1]
def out(b0,top,*y):
    c,p,n,b=[(b0-x)/(b0-top)for x in y]
    return np.array([c,p,n,b,c/b,b-n,p*n/c,b/(p*n/c),p+n-c,b-(p+n-c)])
r=[bar(x)for x in (653,748,826,911)]
m=[box(x)for x in (2285,2375,2460,2550,2638)]
origin=np.array([673,79,*r])
base=out(*origin)
sens=np.array([out(*(origin+delta))for delta in itertools.product((-2,2),repeat=6)])
labels='D2 pyruvate NAM both D2_over_both diff_both_NAM multiplicative_expectation observed_over_multiplicative additive_expectation observed_minus_additive'
emit('retina_risk','quantity estimate lower_pixel upper_pixel',[
    [k,*np.round([v,s.min(),s.max()],5)]for k,v,s in zip(labels.split(),base,sens.T)])
emit('retina_perg','condition median_y approx_uV',[
    [k,v,round(25*(624-v)/(624-81),3)]for k,v in zip('earlier_D2 D2 pyruvate NAM both'.split(),m)])
print('Pixel positions (bar tops and box medians)',r,m)

# S7A red segment only, compared with the separate S7B combined category.
def severe(x):
    r,g,b=a[70:670,x].astype(float).T
    return (np.flatnonzero((r>128)&(r>g+60)&(b<96))[-1]+70+2-79)/594
sevs=[severe(x)for x in [154,224,310,391]]
threshold=(sevs[3]-sevs[2])/(sevs[3]-sevs[2]+base[2]-base[3])
print('Red-only and boundary for weighting moderate relative to severe',sevs,threshold)
