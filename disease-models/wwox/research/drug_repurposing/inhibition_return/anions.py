"""Static equilibrium sensitivity only, no fitted transporter dynamics."""
from math import log,exp
from itertools import product
from synphys import write

def compute():
    k=8.314462618*310.15/96485.33212*1000
    def rev(ci,co,bi,bo,r):
        return k*log((ci+r*bi)/(co+r*bo))
    def boundary(e,co,bi,bo,r):
        return exp(e/k)*(co+r*bo)-r*bi
    rows=[]
    for ci,co,bi,bo,r in product([4,6,8,10,12,15],[120,130,140],[10,15,20],[20,25,30],[0,.1,.2,.4]):
        e0=rev(ci,co,bi,bo,r)
        for tag,load,change in [('short',2.2,-.017),('low',1.5,-.02),('high',2.9,-.014),
                                ('larger',6,-.1),('pH_lag',0,-.017)]:
            for model,pco,partial in [('fixed_CO2',1,1),('buffered',1,.5),('unchanged',1,0),
                                     ('CO2_rise',1.1,1),('CO2_fall',.9,1),('pure_respiratory',10**(-change),1)]:
                b=bi*(1+partial*(pco*10**change-1))
                e1=rev(ci+load,co,b,bo,r)
                m=r*(bi-b)
                assert abs(rev(ci+m,co,b,bo,r)-e0)<1e-10
                rows.append([ci,co,bi,bo,r,tag,model,e0,e1,e1-e0,e1-rev(ci+load,co,bi,bo,r),m,boundary(-53,co,b,bo,r)-ci])
    head='cli clo hci hco ratio condition model base final delta pH_effect hidden_cli load_to_minus53'
    center=[v for v in rows if v[1:4]==[130,15,25] and v[4]==.2]
    write('anion_central',head,center)
    output=[]
    for rat in [0,.1,.2,.4]:
        for tag in ('short','low','high','larger','pH_lag'):
            for model in ('fixed_CO2','buffered','unchanged','CO2_rise','CO2_fall','pure_respiratory'):
                a=[r for r in rows if r[4:7]==[rat,tag,model]]
                crosses=sum(t[7]<-53<=t[8] for t in a);starts=sum(t[7]<-53 for t in a)
                far=[t for t in a if t[7]<=-68]
                values=[]
                for col in range(9,13):
                    u=sorted(t[col] for t in a)
                    values.extend([min(u),(u[len(u)//2-1]+u[len(u)//2])/2,max(u)])
                output.append([rat,tag,model,len(a),starts,crosses,len(far),sum(t[8]>=-53 for t in far),*values])
    write('anion_grid','ratio condition model n starts_below reaches_53 starts_le_68 spans_15 '+' '.join(k+'_'+q for k in ('delta','ph','hidden','required') for q in ('min','median','max')),output)
    mismatch=[]
    for dp,dh in product([-.017,-.05,-.10,0],repeat=2):
        for r in [.1,.2,.4]:
            native=15*10**dp
            away=15*10**dh
            e=rev(10.2,130,native,25,r)
            mismatch.append([dp,dh,r,e,boundary(e,130,away,25,r)-10.2])
    write('anion_mismatch','local_dpH other_dpH ratio reversal inferred_cli_error',mismatch)
    force=[]
    for ki,co,ci,ko in product([120,140,160],[120,130,140],[4,6,8,10,12,14,16],[3,5,8,10,12]):
        v=ki*ci-ko*co
        force.append([ki,co,ci,ko,ci*ki/co,co*ko/ki,log(ki*ci/(ko*co)),'out' if v>0 else 'in' if v<0 else 'balanced'])
    write('kcc_boundary','ki clo cli ko ko_star cli_star outward_log_drive direction',force)
    # Same E but opposite ideal transport under elevated local potassium.
    examples=[]
    for db in [-.017,-.05,-.10]:
        m=.2*15*(1-10**db)
        for d in [0,m]:
            ci=8+d;bi=15-d/.2
            ko=140*(8+m/2)/130
            examples.append([db,ci,bi,ko,rev(ci,130,bi,25,.2),log(140*ci/(130*ko))])
    write('anion_equivalent','paired_dpH cli hci ko reversal outward_log_drive',examples)
if __name__=='__main__':compute()
