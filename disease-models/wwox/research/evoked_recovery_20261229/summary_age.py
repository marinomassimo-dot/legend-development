"""Count coherent sign patterns. Overlapping sets, repeated source labels."""
from region import np,csv,Path,tab,sys
def main(out):
    data=list(csv.DictReader((out/'development.tsv').open(),delimiter='\t'))
    rows=[]
    for group in ['NT-GABA','NT-VGLUT']:
        for region in ['all','dorsal','ventral']:
            sub=[r for r in data if r['class']==group and r['region']==region]
            for scaling in ['raw','synaptic']:
                tags=['r1','r2','rK'] if scaling=='raw' else ['syn1ref','syn2ref','synKref']
                ids=[r for r in sub if all(r[k]!='NA' and float(r[k])>0 for k in tags)]
                if not ids:continue
                a,b,c=np.array([[float(r[k]) for k in tags] for r in ids]).T
                rows.append([group,region,scaling,len(sub),len(ids),len(set(r['study'] for r in ids)),len(set(r['line'] for r in ids)),np.median(a),np.median(b),np.median(c),(a>1).sum(),(b<1).sum(),(c<1).sum(),((a>1)&(b<1)).sum(),((a>1)&(b<1)&(c<1)).sum()])
    tab(out/'age_pattern.tsv','class region scale strata eligible studies lines median1 median2 medianK up1 down2 downK both all',rows)
if __name__=='__main__':main(Path(sys.argv[1]))
