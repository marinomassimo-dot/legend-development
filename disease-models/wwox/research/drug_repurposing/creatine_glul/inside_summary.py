from buffer import *
with (P/'inside_summary.tsv').open('w') as stream:
    w=csv.writer(stream,delimiter='\t',lineterminator='\n')
    w.writerow('MPC existing work settings baseline extra gained gain_already_flat'.split())
    d=np.genfromtxt(P/'interior.tsv',dtype=None,encoding='utf-8',names=True,delimiter='\t')
    for tag in ('intact','mpc_low'):
        a=d[d['mpc']==tag]
        assert len(a)==1024
        for load in [8,9]:
            for k in ('','variable_'):
                base=a[k+'base']>=load-1e-6
                extra=a[k+'added']>=load-1e-6
                assert not (base & ~extra).any()
                gained=extra&~base
                w.writerow([tag,'variable' if k else 'one',load,len(a),sum(base),sum(extra),sum(gained),sum(gained&(a['flat']>=(load+2)/2-1e-6)) if not k else 'NA'])
