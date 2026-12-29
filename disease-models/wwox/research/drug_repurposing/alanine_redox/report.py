from reserve import *
d=np.genfromtxt(P/'separate.tsv',names=True,delimiter='\t')
assert len(d)==6144
with (P/'controls.tsv').open('w') as stream:
 w=csv.writer(stream,delimiter='\t',lineterminator='\n')
 w.writerow('subset cap settings sink atp coupled both_singles neither_single_but_coupled'.split())
 for label in ('all','pyruvate_feasible'):
    for cap in (.05,.1,.3):
        v=d[(d['cap']==cap)&((label=='all')|(d['pyruvate_ok']==1))]
        a,b,c=[v[x].astype(bool) for x in ('sink','atp','coupled')]
        w.writerow([label,cap,len(v),sum(a),sum(b),sum(c),sum(a&b),sum(~a&~b&c)])
