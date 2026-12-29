from buffer import *
with (P/'capacity.tsv').open('w') as stream:
    w=csv.writer(stream,delimiter='\t',lineterminator='\n')
    w.writerow('MPC comparison ceiling base_meets plus_meets newly_reaches newly_feasible higher_both mean_delta_both'.split())
    for tag in ('intact','mpc_low'):
        d=np.genfromtxt(P/('output_'+tag+'.tsv'),names=True,delimiter='\t')
        r=np.genfromtxt(P/(tag+'.tsv'),names=True,delimiter='\t')
        for a,b in [('baseline','no'),('half','half'),('one','one'),('two','two')]:
            assert np.array_equal(d[a]>=.15-1e-6,r[b]>=8-1e-6)
        for label,x,y in [('primary','baseline','one'),('half','baseline','half'),('no_preexisting','no_generic','baseline'),('partial_preexisting','small_generic','baseline'),('peak','high0','high1')]:
            for cap in (.1,.15,.2,.3,3):
                a=np.minimum(d[x],cap);b=np.minimum(d[y],cap)
                assert np.all(b>=a-1e-6)
                ok=(a>=0)&(b>=0)
                reach=lambda z:z>=.15-1e-6
                w.writerow([tag,label,cap,sum(reach(a)),sum(reach(b)),sum(reach(b)&~reach(a)),sum((b>=0)&(a<0)),sum(ok&(b>a+1e-6)),round(np.mean((b-a)[ok]),6) if ok.any() else 'NA'])
