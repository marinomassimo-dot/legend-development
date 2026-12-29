"""Small two-compartment envelope for carbon, nitrogen, reducing equivalents and ATP.
No fit to genotype. No efficacy interpretation. See model.md and README.md.
"""
from dataclasses import dataclass,replace
import numpy as np
from scipy.optimize import linprog
from pathlib import Path
import csv
P=Path(__file__).parent
# carbon and nitrogen atoms. Reduced-yield cofactors and ATP are bookkeeping units.
atoms={'glc':(6,0),'p':(3,0),'pm':(3,0),'lac':(3,0),'ac':(2,0),'co2':(1,0),
       'oaa':(4,0),'cit':(6,0),'cm':(6,0),'kg':(5,0),'km':(5,0),'succ':(4,0),
       'mal':(4,0),'mm':(4,0),'glu':(5,1),'gln':(5,2),'n':(0,1),'ala':(3,1),
       'prop':(3,0),'C7':(7,0),'C8':(8,0),'BHP':(5,0),'BHB':(4,0)}
# Inputs are already at the glial boundary. No liver, blood-brain barrier or plasma compartment.
fuels={'base':None,'C7':'C7','C8':'C8','alanine':'ala','malate':'mal','citrate':'cit','AKG':'kg','propionate':'prop'}
@dataclass(frozen=True)
class Case:
    mpc:float=2
    pc:float=2/3
    pcc:float=.50
    mut:float=.50
    sodium:float=5
    work:float=8
    respiration:float=8
    transfer:float=2
    nitrogen:float=3
    carbon:float=1.5
    snat:float=0
    alanine:float=1
    exchange:float=1
    dic:float=1
    cyt:float=1
    shunt:float=0
    spill:float=0
    glncap:float=4
    coupling:float=1
    gdh:float=1
    residual:float=0
    malic:float=0
    # Positive residual is an additional net drain of active cycle intermediates.
def build(c,fuel):
    R={}
    bounds={}
    external=set()
    def add(name,lo=0,hi=None,ext=False,**terms):
        assert name not in R
        R[name]=terms
        bounds[name]=(lo,hi)
        if ext:external.add(name)
    add('glucose',hi=1,ext=True,glc=1)
    add('capture',1,1,True,glu=1,na=3)
    add('ammonia',-3,c.nitrogen,True,n=1)
    add('co2_exchange',None,None,True,co2=-1)
    sub=fuel if fuel in ('BHP','BHB') else fuels[fuel]
    na={'cit':4,'mal':3,'kg':3,'ala':1}.get(sub,0)
    add('entry',hi=c.carbon/atoms[sub][0] if sub else 0,ext=True,na=na,**({sub:1} if sub else {}))
    add('glycolysis',glc=-1,p=2,rc=2,atp=2)
    add('ldh',p=-1,rc=-1,lac=1)
    add('lactate_out',ext=True,lac=-1)
    add('shuttle',hi=c.transfer,rc=-1,rm=1)
    add('mpc',hi=c.mpc,p=-1,pm=1)
    add('pdh',pm=-1,ac=1,rm=1,co2=1)
    add('pc',hi=c.pc,pm=-1,co2=-1,oaa=1,atp=-1)
    add('cs',ac=-1,oaa=-1,cm=1)
    add('idh',cm=-1,km=1,rm=1,co2=1)
    add('ogdh',km=-1,succ=1,rm=1,co2=1)
    add('succ_to_mal',succ=-1,mm=1,qh=1,atp=1)
    add('mdh',mm=-1,oaa=1,rm=1)
    add('malic',hi=c.malic,mm=-1,pm=1,co2=1,rm=1)
    # DIC with phosphate countertransport (phosphate availability idealized).
    add('dic',hi=c.dic,mal=-1,mm=1)
    # Positive exchange imports the added substrate at the expense of matrix malate.
    add('ogc',-c.exchange,c.exchange,kg=-1,km=1,mm=-1,mal=1)
    add('cic',-c.exchange,c.exchange,cit=-1,cm=1,mm=-1,mal=1)
    # NADPH from cytosolic IDH receives no ATP credit. Assumes an available oxidant sink.
    add('cyt_idh',hi=c.cyt,cit=-1,kg=1,co2=1)
    # Net reductive amination uses one reducing equivalent. Glutamate handoff is lumped.
    add('gdh',-1,c.gdh,km=-1,n=-1,rm=-1,glu=1)
    add('gpt2',hi=c.alanine,ala=-1,km=-1,pm=1,glu=1)
    add('gpt1',-c.shunt,1,ala=-1,kg=-1,p=1,glu=1)
    add('c7ox',C7=-1,ac=2,prop=1,rm=2,qh=2,atp=-2)
    add('c8ox',C8=-1,ac=4,rm=3,qh=3,atp=-2)
    # Free propionate must be activated. The odd chain already produces propionyl-CoA.
    if fuel=='propionate':R['entry']['atp']=-2
    if fuel in ('BHP','BHB'):
        add('ketolysis',ac=1 if fuel=='BHP' else 2,prop=1 if fuel=='BHP' else 0,
            rm=1,atp=-1,**{fuel:-1})
        # Conditional extrahepatic transfer requires gross passage through succinyl-CoA.
        R['ketolysis']['scot']=-1
        R['succ_to_mal']['scot']=1
        add('scl',scot=-1)
    add('pcc_mut',hi=min(c.pcc,c.mut),prop=-1,co2=-1,succ=1,atp=-1)
    add('prop_out',hi=c.spill,ext=True,prop=-1)
    add('acetyl_out',hi=c.spill,ext=True,ac=-1)
    add('replacement',c.residual,c.residual,True,mm=-1)
    add('gs',glu=-1,n=-1,atp=-1,gln=1)
    add('export',hi=c.glncap,ext=True,gln=-1,na=-c.snat)
    add('pump',hi=c.sodium,na=-1,atp=-1/3)
    add('nadh',rm=-1,atp=2.5*c.coupling)
    add('quinol',qh=-1,atp=1.5*c.coupling)
    add('work',lo=c.work,atp=-1)
    return R,bounds,external

def matrix(c,fuel):
    R,bounds,_=build(c,fuel)
    met=list(atoms)+['rc','rm','qh','atp','na']
    if 'scl' in R:met.append('scot')
    keys=list(R)
    mat=np.array([[R[k].get(m,0.) for k in keys] for m in met],float)
    resp=np.array([float(k in ('nadh','quinol')) for k in keys])
    return keys,mat,[bounds[k] for k in keys],resp
def solve(c,fuel,obj='export',goal=None):
    keys,mat,bounds,resp=matrix(c,fuel)
    if goal is not None:
        if goal>c.glncap:return None
        bounds[keys.index('export')]=(goal,goal)
    cost=np.zeros(len(keys))
    cost[keys.index(obj)]=1 if obj in ('entry','pump','pcc_mut') else -1
    r=linprog(cost,A_ub=resp[None,:],b_ub=[c.respiration],A_eq=mat,b_eq=np.zeros(len(mat)),bounds=bounds,method='highs')
    if r.status==2:return None
    if not r.success:raise RuntimeError(r.message)
    assert np.abs(mat@r.x).max()<1e-6
    v=dict(zip(keys,r.x))
    source=v['entry'] if fuel in ('AKG','citrate','malate') else 0.
    # Net five-carbon export counts new cycle skeletons, never label alone.
    assert abs(v['export']-1-v['pc']-v['pcc_mut']-source+v['malic']+c.residual)<1e-6
    return v
def save(name,cols,rows):
    with (P/(name+'.tsv')).open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(cols.split())
        w.writerows(rows)
def value(v,k,scale=1):
    return round(float(v[k])*scale,6) if v is not None else 'NA'
def challenges(c=Case()):
    return {'open':c,'entry_low':replace(c,mpc=.25),'entry_closed':replace(c,mpc=0),
            'pc_low':replace(c,pc=.05),'pc_closed':replace(c,pc=0),
            'both_carboxylases_low':replace(c,pc=.05,pcc=.05),'both_carboxylases_closed':replace(c,pc=0,pcc=0),
            'transport_low_mutase_low':replace(c,mpc=.25,mut=.05),'transport_low_Na_tight':replace(c,mpc=.25,sodium=3.15),
            'transport_low_Na_SN':replace(c,mpc=.25,sodium=3.15,snat=1),
            'transport_low_no_DIC':replace(c,mpc=.25,dic=0),'transport_low_no_ALT2':replace(c,mpc=.25,alanine=0),
            'transport_low_recycle':replace(c,mpc=.25,shunt=1),'transport_low_no_exchange':replace(c,mpc=.25,exchange=0),
            'transport_low_malic':replace(c,mpc=.25,malic=1),'transport_low_low_work':replace(c,mpc=.25,work=2),
            'transport_low_export':replace(c,mpc=.25,glncap=1),'transport_low_spill':replace(c,mpc=.25,spill=1)}
def screen():
    out=[]
    for label,c in challenges().items():
        for fuel,q in fuels.items():
            top=solve(c,fuel)
            for increment in [.1,.2,.3]:
                goal=1+increment
                minin=solve(c,fuel,'entry',goal)
                energy=solve(replace(c,work=0),fuel,'work',goal)
                out.append([label,fuel,increment,value(top,'export'),value(minin,'entry',atoms[q][0] if q else 0),
                            value(energy,'work'),value(minin,'pump'),value(minin,'pc'),value(minin,'pcc_mut')])
    save('envelope','condition source extra_goal max_release min_carbon max_work_at_goal pump_at_min pc_at_min odd_at_min',out)
if __name__=='__main__':screen()
