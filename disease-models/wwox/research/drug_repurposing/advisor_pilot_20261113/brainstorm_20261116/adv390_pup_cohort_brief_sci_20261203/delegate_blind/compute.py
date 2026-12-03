import math
def Phi(x): return 0.5*math.erfc(-x/math.sqrt(2))
def nct_cdf(t,nu,delta,N=20000):
    # P(T'<=t) = int Phi(t*sqrt(v/nu)-delta) chi2_nu pdf(v) dv ; composite Simpson
    hi=nu+60*math.sqrt(2*nu)+100
    h=hi/N; lc=-(nu/2)*math.log(2)-math.lgamma(nu/2)
    def f(v):
        if v<=0: pdf=0.5 if nu==2 else 0.0
        else: pdf=math.exp(lc+(nu/2-1)*math.log(v)-v/2)
        return Phi(t*math.sqrt(max(v,0)/nu)-delta)*pdf
    s=f(0)+f(hi)
    for i in range(1,N): s+=f(i*h)*(4 if i%2 else 2)
    return s*h/3
def tcrit(nu):
    lo,hi=0.0,50.0
    for _ in range(60):
        m=(lo+hi)/2
        if nct_cdf(m,nu,0.0,4000)<0.975: lo=m
        else: hi=m
    return (lo+hi)/2
def power(nu,delta,tc):
    return (1-nct_cdf(tc,nu,delta))+nct_cdf(-tc,nu,delta)
def solve(nu,fac):
    tc=tcrit(nu); lo,hi=0.01,10.0
    for _ in range(45):
        m=(lo+hi)/2
        if power(nu,m*fac,tc)<0.8: lo=m
        else: hi=m
    return (lo+hi)/2
print("A: k, unpaired floor, paired floor")
for k in range(3,13):
    print(k,"%.6f"%(1/math.comb(2*k,k)),"%.6f"%(1/2**k))
for name,fn in(("unpaired",lambda k:1/math.comb(2*k,k)),("paired",lambda k:1/2**k)):
    print("smallest k <=0.0125",name,next(k for k in range(2,40) if fn(k)<=0.0125))
print("B: k, tcrit_unp, d_unpaired, tcrit_pair, dz_paired")
dU={}
for k in(3,4,5,6,8,10,12):
    a=solve(2*k-2,math.sqrt(k/2)); b=solve(k-1,math.sqrt(k)); dU[k]=a
    print(k,"%.3f"%tcrit(2*k-2),"%.3f"%a,"%.3f"%tcrit(k-1),"%.3f"%b)
eP=math.log(87/53); eC=math.log(77/170); eI=math.log((77/87)/(170/53))
print("C effects eP %.4f eC %.4f eI %.4f"%(eP,eC,eI))
for nm,e in(("P",eP),("C",eC),("I",eI)):
    for fr in(1,.5,.25):
        print(nm,fr,["%.2f"%(abs(e)*fr/dU[k]) for k in(5,6,8,10,12)])
print("D")
for lab,m in(("1.75",1.75),("7x0.065",7*.065),("7x0.051",7*.051),("7x0.195",7*.195)):
    print(lab,"m=%.3f"%m,[math.ceil(N/m-1e-12) for N in(8,16,24,40)])
for f in(.065,.051,.195): print("P(>=1 KO)",f,"%.4f"%(1-(1-f)**7))
print("E")
s1=[(8,8)]*4+[(8,4)]; s2=[(8,8)]*2+[(8,4)]
for n,s in(("S1",s1),("S2",s2)):
    ko=sum(a for a,b in s); c=sum(b for a,b in s); print(n,ko,c,ko+c)
print("S1 litters m=1.75",math.ceil(ko1:=sum(a for a,b in s1)/1.75-1e-12))
for f in(.065,.051,.195): print("S2 litters f",f,math.ceil(sum(a for a,b in s2)/(7*f)-1e-12))
print("F")
for n in(6,8,10,12): print(n,"%.3f"%(1-0.05**(1/n)))
