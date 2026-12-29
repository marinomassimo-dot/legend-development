"""Visual readings on the original Fig. 5. Units nmol per mg protein. Bounds are pixel readings only."""
from pathlib import Path
import hashlib,sys,itertools
from fraction_tables import emit

p=Path(sys.argv[1])/'nr5.jpg'
if not p.exists():
    import urllib.request
    p.write_bytes(urllib.request.urlopen('https://pmc-oa-opendata.s3.amazonaws.com/PMC11790816.1/12035_2024_4480_Fig5_HTML.jpg',timeout=60).read())
assert hashlib.sha256(p.read_bytes()).hexdigest()=='04758a6bbf99e9e10d64695b93f75f6a8875036c907337c01cd171ebb01c8452'
coords=[
    ('5b','WT','whole',354,207,15,331,331),
    ('5c','null','whole',670,524,15,629,581),
    ('5e','WT','ganglion',324,201,8,303,262),
    ('5e','WT','neurites',324,201,15,311,318),
    ('5f','null','ganglion',634,511,8,599,551),
    ('5f','null','neurites',634,511,20,602,579)]
rows=[]
def measurement(z,y,t,a,b):
    v=lambda h:(z-h)*t/(z-y)
    return (v(a),v(b),v(b)/v(a),v(b)-v(a))
def uncertainty(z,y,t,a,b,q):
    return [measurement(r,s,t,u,v) for r,s,u,v in itertools.product(*[(p-q,p+q)for p in (z,y,a,b)])]
for tag,g,unit,*x in coords:
    bounds=uncertainty(*x,2)
    vals=[b[2]for b in bounds]
    rows.append([tag,g,unit,*x,*[round(m,3)for m in (*measurement(*x),min(vals),max(vals))]])
emit('switch','panel Sarm1 sample zero top tick PBS_y NR_y PBS NR fold delta lower_fold upper_fold',rows)
def cancel(g,n):
    return -n/(g-n)
a=coords[2][3:];b=coords[3][3:]
frac=[cancel(g[3],n[3])for g,n in itertools.product(uncertainty(*a,2),uncertainty(*b,2))]
print('Unchanged total at ganglion share',cancel(measurement(*a)[3],measurement(*b)[3]),'bounds',min(frac),max(frac))
p1,p2=(measurement(*r[3:])for r in coords[3:6:2])
print('Change of effects per mg',p2[3]-p1[3])
