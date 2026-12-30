from common import *
from collections import defaultdict
v=defaultdict(dict)
for r in csv.DictReader(open('measurements.tsv'),delimiter='\t'):
    v[r['region'],r['gene']][r['library']]=float(r['value'])
ratios=[('Gad2long','Gad1long'),('Slc32a1','Gad2long'),('Slc32a1','sv'),('v1','v0'),('v1','sv'),('v0','sv'),('gly','sv'),('ox','sv'),('Slc32a1','Gad2'),('Slc32a1','Gad1')]
rows=[]
prior={r['region']:float(r['fold']) for r in csv.DictReader(open(Path(__file__).resolve().parents[2]/'protection_activation_recovery/ratio220.tsv'),delimiter='\t') if r['layer']=='TPM' and r['mode']!='all_coding' and r['pair']=='Gad2/Gad1'}
for reg in ['Syn_C','Syn_H','Org','Nestin_H','global_H']:
 for g,h in ratios:
    if not v[reg,g] or not v[reg,h]:continue
    a,b=([v[reg,g][s]/v[reg,h][s] for s in v[reg,g] if ('ko' in s.lower())==loss] for loss in (False,True))
    assert min(a+b)>0
    f=lambda a,b:np.exp(np.mean(np.log(b))-np.mean(np.log(a)))
    loo=[f(np.delete(a,i),b) for i in range(len(a))]+[f(a,np.delete(b,i)) for i in range(len(b))]
    baseline=prior.get({'Syn_H':'HPC','Syn_C':'CTX'}.get(reg,'')) if g=='Gad2long' else None
    if baseline is not None:assert abs(f(a,b)-baseline)<.00001
    rows.append([reg,g,h,len(a),len(b),np.mean(b)/np.mean(a),f(a,b),min(loo),max(loo),baseline or '-'])
assert sum(r[-1]!='-' for r in rows)==2
save('sensitivity.tsv','group gene ref n_ctrl n_loss arithmetic geometric low high published_legend220',rows)
