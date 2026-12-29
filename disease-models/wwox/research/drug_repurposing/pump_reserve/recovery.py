"""Mechanism check on designs outside the four exploratory blocks."""
from summarize import *
def signed(delta):
    return np.array([np.trapezoid(np.maximum(delta,0),dx=.125),np.trapezoid(np.maximum(-delta,0),dx=.125)])
def run():
    rows=[];records=[]
    for s in range(4,8):
        for i,row in enumerate(design(s,6)):
            controls=[simulate(row,2,k,0,trace=True) for k in range(4)]
            metrics=np.array([v[0] for v in controls])
            if not usable(metrics).all():continue
            A,B=controls[2][1][320:],controls[3][1][320:]
            rise=[A[0,2]-row[1],B[0,2]-row[1]]
            diff45=(B[-1]-B[0])-(A[-1]-A[0])
            assert len(A)==361
            for col,ion,a0,key in [(0,'Na',row[0],'NaRecoveryAbs'),(1,'K',3.,'KRecoveryAbs')]:
                if value(metrics,key)[:3].min()<.1:continue
                a,b=(signed(y[:,col]-a0) for y in [A,B])
                assert np.allclose([sum(a),sum(b)],value(metrics,key)[2:])
                harm=sum(b)>1.01*sum(a)
                excess=b-a
                rows.append([s,i,ion,int(harm),*a,*b,*excess,sum(excess),np.min(B[:,col]-a0),*rise,
                             np.trapezoid(B[:,2]-A[:,2],dx=.125),*diff45[[3,4,6]]])
            records.append(metrics)
    save(P,'recovery','block point ion worse positive_refill negative_refill positive_pair negative_pair change_positive change_negative change_total min_pair ATP0_refill ATP0_pair ATP_integral_change extra_PCr_refilled extra_pump extra_supply',rows)
    for ion in ('Na','K'):
        for only in (False,True):
            x=np.array([r[4:] for r in rows if r[2]==ion and (not only or r[3])])
            if len(x):print(ion,'adverse only',only,len(x),np.round(np.median(x,axis=0),5),'positive dominant',sum(x[:,4]>x[:,5]))
            else:print(ion,'adverse only',only,0)
if __name__=='__main__':run()
