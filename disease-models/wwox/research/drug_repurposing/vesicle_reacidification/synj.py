"""Exploratory short vs long terminal coding proxies. Compare a matched subset of neuronal references."""
from iso import *
from mixture import read,marks
def paths(cache):
    a=[];p={}
    for sp in ['mouse','human']:
        for t,b in json.loads((cache/(sp+'.json')).read_text()).items():
            if b['g']!='SYNJ1':continue
            z=aa(b['cds']) if b.get('complete') else ''
            vals=['','','']
            if z:
                assert 'RTNCLDCLDR' in z and 'CGDFNY' in z
                vals=[z.index('RTNCLDCLDR')+4,z.index('CGDFNY')+3,z[-7:]]
            ends=b['CDS'][-1] if b['CDS'] else ['NA','NA']
            a.append([sp,t,b['biotype'],int(bool(z)),len(z) if z else '',*vals,*ends])
            if sp=='mouse':p[t]=(z,ends[0])
    save('synj_paths.tsv','species transcript category complete residues C_site D_site terminus end_left end_right',a)
    z=sorted([u for u,v in p.values() if u],key=len)
    assert len(z)==2 and z[0][:1303]==z[1][40:1343] and z[0][1303]!=z[1][1343]
    return p
def main(root,cache):
    p=paths(cache)
    data=[];each=[]
    for acc,groups in [('GSE158681',['Syn_H','Nestin_H','global_H']),('GSE158682',['Syn_C'])]:
        with gzip.open(next((root/'geo'/acc).glob('*TPM_Table.txt.gz')),'rt')as f:
            it=csv.reader(f,delimiter='\t');names=next(it)[3:]
            val={r[0]:np.array(r[3:],float) for r in it if r[0] in p}
        assert set(val)==set(p)
        ref={k:np.zeros(len(names)) for k in ['vesicle','pan','GABA','release','projection']}
        for r in read('mixture_markers.tsv'):
            if r['sample'] not in names:continue
            for k in ref:
                if r['gene'] in marks[k].split():ref[k][names.index(r['sample'])]+=float(r['TPM'])
        z={('short' if len(seq)==1309 else 'long'):val[t] for t,(seq,b) in p.items() if seq}
        z['both']=z['short']+z['long']
        z['all']=sum(val.values())
        z['short_fraction']=z['short']/z['both']
        z['short_assigned']=sum(v for t,v in val.items() if p[t][1]==90940479)
        assert np.all(z['all']>=z['both']-1e-8)
        for k,r in ref.items():
            assert np.all(r>0)
            z['short_per_'+k]=z['short']/r
        for g in groups:
            labs=[i['sample'] for i in read('a1_tpm.tsv') if i['group']==g and i['category']=='total']
            c=[names.index(t) for t in labs if 'Ctrl' in t or t.startswith('WT')]
            l=[names.index(t) for t in labs if 'KO' in t]
            for k,y in z.items():
                data.append([g,k,len(c),len(l),*omit(y,(c,l))])
                for i in c+l:each.append([g,names[i],k,y[i]])
    save('synj_libraries.tsv','site sample marker value',each)
    save('synj_summary.tsv','site marker controls losses ctrl_mean loss_mean ratio omit_low omit_high delta_low delta_high',data)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
