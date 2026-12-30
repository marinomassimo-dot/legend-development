from a1 import writer,csv,np
rows=list(csv.DictReader(open('a1_inputs.tsv'),delimiter='\t'))
w=writer('a1_decomposed','source contrast first_ratio second_ratio total_ratio first_omission_low first_omission_high first_geom_control first_geom_KO')
def fold(v,t):
    return np.exp(np.log(v[t]).mean()-np.log(v[~t]).mean())
rna={u['id']:int(u['reads']) for u in csv.DictReader(open('run_check.tsv'),delimiter='\t')}
for key in sorted({(x['source'],x['contrast']) for x in rows}):
    D=[x for x in rows if (x['source'],x['contrast'])==key]
    if key[0].startswith('organoid'):
        lib=np.array([rna['SRR1245354'+str(j)]/1e6 for j in range(len(D))])
    else:lib=1
    t=np.array(['KO' in u['library'] for u in D])
    a,b=[np.array([float(x[c]) for x in D])/lib for c in ('first','second')]
    omit=[fold(np.delete(a,i),np.delete(t,i)) for i in range(len(t))]
    w([*key,*np.round([fold(a,t),fold(b,t),fold(a+b,t),min(omit),max(omit),np.exp(np.log(a[~t]).mean()),np.exp(np.log(a[t]).mean())],5)])
