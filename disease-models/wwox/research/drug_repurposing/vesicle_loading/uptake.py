"""Reversible GAT-1 hypotheses. Zero net transport, no fitted parameters."""
from common import *
from itertools import product
Vt=8.314462618*310.15/96485.33212*1000
rows=[]
for na,cl in [(2,1),(3,1),(2,0)]:
 for nai,cli in [(7,7),(15,30)]:
    for vm,gi in product([-70,-50,-30,0],[1,2,4]):
        # Free extracellular GABA (uM) above which sustained influx is favoured.
        q=(nai/146.2)**na*(cli/126.5)**cl*np.exp((na-cl)*vm/Vt)
        threshold=1000*gi*q
        # Independent check at zero driving energy using the electrochemical sum.
        d=Vt*(np.log(gi*1000/threshold)+na*np.log(nai/146.2)+cl*np.log(cli/126.5))+(na-cl)*vm
        assert abs(d)<1e-10
        rows.append([na,cl,nai,cli,vm,gi,threshold,na/3])
save('uptake.tsv','Na_coupled Cl_coupled Na_in_mM Cl_in_mM mV GABA_in_mM equilibrium_external_uM Na_pump_ATP_per_GABA',rows)
