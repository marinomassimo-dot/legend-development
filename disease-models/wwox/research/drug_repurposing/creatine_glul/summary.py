from buffer import *
with (P/'work.tsv').open('w') as stream,(P/'specific.tsv').open('w') as detail:
 w=csv.writer(stream,delimiter='\t',lineterminator='\n')
 u=csv.writer(detail,delimiter='\t',lineterminator='\n')
 w.writerow('MPC task active base quarter half one two borrow flat_base flat_one delayed_base delayed_one nodebt_base nodebt_one'.split())
 u.writerow('MPC active added_one easier_timing_bypasses still_gain_no_Na_debt transfer_low poor_coupling low_respiration low_sodium snat_1'.split())
 for label in ('intact','mpc_low'):
    d=np.genfromtxt(P/(label+'.tsv'),names=True,delimiter='\t')
    assert len(d)==1024
    for a,b in [('no','quarter'),('quarter','half'),('half','one'),('one','two'),('one','borrow'),('flat0','flat1'),('delay0','delay1'),('pump0','pump1'),('pump1','one')]:
        assert np.all(d[a]<=d[b]+1e-6),(a,b)
    for worklevel in [5,6,7,7.5,8,8.5,9,10,11,12,14,16]:
        ok={k:d[k]+1e-6>=((worklevel+2)/2 if k.startswith('flat') else worklevel) for k in choices}
        w.writerow([label,'primary' if worklevel==8 else 'sensitivity',worklevel,*[sum(ok[k]) for k in choices]])
        new=ok['one']&~ok['no']
        u.writerow([label,worklevel,sum(new),*[sum(new&i) for i in [ok['flat0'],ok['pump1'],d['transfer']==.25,d['coupling']==.7,d['respiration']==4,d['sodium']==3,d['snat']==1]]])
