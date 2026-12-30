"""Remove vesicle markers without using their case-control direction in selection."""
from cargo import *
def run(root):
    raw=mx.read('cargo_markers.tsv');o=mx.read('a1_tpm.tsv')
    rows=[]
    for group in ['Syn_H','Syn_C','Nestin_H','global_H','organoid']:
        if group=='organoid':
            org.wanted={g.upper() for g in genes}
            runs,y,total=org.mapping(root)
            a={g:y[g.upper()]*1e6/total for g in genes}
            idx=([0,1],[2,3,4,5])
        else:
            names=[r['sample'] for r in o if r['group']==group and r['category']=='total']
            idx=([i for i,n in enumerate(names) if 'Ctrl'in n or n.startswith('WT')],[i for i,n in enumerate(names) if 'KO'in n])
            a=defaultdict(lambda:np.zeros(len(names)))
            for r in raw:
                if r['sample'] in names:a[r['gene']][names.index(r['sample'])]=float(r['TPM'])
            for r in o:
                if r['sample']in names and r['category']in ['Cplus','skip']:a[r['category']][names.index(r['sample'])]=float(r['value'])
        v=score(a)
        for k in ('AP3B','AP2','Slc32a1','Atp6v0d1','Atp6v1a','Atp6v0a1','Cplus','skip','Dnajc6','Synj1'):
            if k not in v:continue
            for drop in ['none']+sets['SV'].split():
                z=v['SV']-(v[drop] if drop!='none' else 0)
                rows.append([group,k,drop,*omit(v[k]/z,idx)[2:5]])
    save('reference_stress.tsv','site target omitted fold loo_low loo_high',rows)
if __name__=='__main__':run(Path(sys.argv[1]))
