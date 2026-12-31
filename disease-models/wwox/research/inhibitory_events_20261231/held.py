"""Common session support for a technical sensitivity on disjoint cells."""
from identify import *
from conditional import matched
def paired_change(d,a,b):
 return float(d[a])-float(d[b])
def run(out):
 sets=[]
 for n in (8,16):
    outd={}
    for x in read(out/f'identity{n}.tsv'):
        r=outd.setdefault((x['file'],x['area'],x['block']),{})
        for a,b in [('G','N'),('PO','PR')]:
            key='_'.join([x['window'],x['style'],a+b])
            r[key]=paired_change(x,a,b)
        if x['style']=='pattern':
            for j in ('G','N'):r[x['window']+'_'+j]=float(x[j])
    sets.append(outd)
 data=[]
 for i,tab in enumerate(sets):
    for row in roster():
        if (row['file'],'VISp','active') not in sets[1]:continue
        for z,n in datasets(row,'reserve' if i else ''):
            times,p=design(z)
            for reg in areas:
                c,_=panels(z,times,reg,cells=range(n))
                for j,b in enumerate(blocks):
                    head=dict(file=row['file'],mouse=row['mouse'],first=row['first'],units=n,area=reg,block=b,pairs=len(p))
                    u=measures(dict(zip(labels,(c[:,j]>0).mean(axis=(0,2)))))
                    quiet=matched(c,j)[0][0]
                    vals=dict(raw=u['G-N'],ambient=u['BG-BN'],sub=u['after_adj'],quiet=quiet['matched'],**tab[row['file'],reg,b])
                    data.append(dict(**head,opportunities=quiet['slots'],**{k:round(v,8) for k,v in vals.items()}))
 dump(out/'common.tsv',data)
 groups=defaultdict(list)
 for r in data:
    for key in vals:groups[r['first'],r['units'],r['area'],r['block'],key].append(r[key])
 dump(out/'held.tsv',[dict(first=f,units=k,area=g,block=b,measure=h,**summary(x))for (f,k,g,b,h),x in groups.items()])
if __name__=='__main__':run(Path(sys.argv[1]))
