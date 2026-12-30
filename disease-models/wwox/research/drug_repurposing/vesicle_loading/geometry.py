"""Sensitivity of interpreting a particle count per vesicle. Manual pixel anchors."""
from common import *
from itertools import product
rows=[]
# Blue and red bar counts must not be resolved from these coordinates.
# Panel F red upper edge / reference / baseline. G analogous.
for f0,f100,ft,g0,g100,gt in product(*[[n-1,n,n+1] for n in [858,675,685,859,683,711]]):
 c=(f0-ft)/(f0-f100)
 k=(g0-gt)/(g0-g100)
 rows.append([c,k,k/c**2,k/c**3,k/.92,1/k])
out=[]
for k,v in zip('perimeter particles_per_vesicle per_projected_area per_sphere_volume per_reported_volume fusion_multiplier_if_released'.split(),np.array(rows).T):
 out.append([k,np.min(v),v[len(v)//2],np.max(v)])
save('geometry.tsv','quantity low center high',out)
