import math
def cdf(k,n,p):
    if k<0: return 0.0
    return sum(math.comb(n,i)*p**i*(1-p)**(n-i) for i in range(0,min(k,n)+1))
def sf(k,n,p): # P(X>=k)
    return 1-cdf(k-1,n,p) if k>0 else 1.0
out=[]
# A
def lpmf(N,i,p):
    return math.lgamma(N+1)-math.lgamma(i+1)-math.lgamma(N-i+1)+i*math.log(p)+(N-i)*math.log(1-p)
def powA(N,r):
    p=(1-r)/(2-r)
    c=0.0; k=-1
    for j in range(N+1):
        c+=math.exp(lpmf(N,j,.5))
        if 2*c<=0.05: k=j
        else: break
    return sum(math.exp(lpmf(N,j,p)) for j in range(k+1))
out.append("## Table A\n|r|N|baseline events N/(2-r)|min @2.29/min|min @0.84/min|\n|-|-|-|-|-|")
for r in (.25,.5,.75,.9):
    LIM={.25:1500,.5:600,.75:300,.9:150}[r]
    pw=[powA(N,r)>=.8 for N in range(1,LIM+22)]
    N=next(n for n in range(1,LIM+1) if all(pw[n-1:n+20]))
    b=N/(2-r)
    out.append(f"|{r}|{N}|{b:.1f}|{b/2.29:.1f}|{b/0.84:.1f}|")
# B
def okB(n,q0,q):
    c=math.ceil(.3*n)
    return sf(c,n,q0)<=.05 and sf(c,n,q)>=.8
out.append("\n## Table B (smallest n)\n|q0|q=0.40|q=0.50|q=0.60|\n|-|-|-|-|")
for q0 in (.05,.10):
    row=[]
    for q in (.4,.5,.6):
        n=next(n for n in range(1,1000) if all(okB(m,q0,q) for m in range(n,n+10)))
        row.append(n)
    out.append(f"|{q0}|"+"|".join(map(str,row))+"|")
# C/D
z0=1.959963984540054
z=z0+0.8416212335729143
def nn(sd,d): return math.ceil(2*(z*sd/d)**2+z0**2/4)
pv=3.0*math.sqrt(7); sst=6.3*math.sqrt(6)
se=34/(2*1.96); mi=se/math.sqrt(1/10+1/15)
out.append(f"\n## Table C\nSDs: PV={pv:.3f}, SST={sst:.3f}, Mierau={mi:.3f} (SE diff {se:.3f})\n|SD|d=10|d=15|d=20|\n|-|-|-|-|")
for nm,s in (("PV",pv),("SST",sst),("Mierau",mi)):
    out.append(f"|{nm}|"+"|".join(str(nn(s,d)) for d in (10,15,20))+"|")
out.append("\n## Table D\n|SD|d=0.10|d=0.15|d=0.20|\n|-|-|-|-|")
for lab,s in (("0.07*sqrt6",.07*math.sqrt(6)),("0.10*sqrt6",.10*math.sqrt(6)),("0.07",.07),("0.10",.10)):
    out.append(f"|{lab} ({s:.4f})|"+"|".join(str(nn(s,d)) for d in (.1,.15,.2))+"|")
print("\n".join(out))
