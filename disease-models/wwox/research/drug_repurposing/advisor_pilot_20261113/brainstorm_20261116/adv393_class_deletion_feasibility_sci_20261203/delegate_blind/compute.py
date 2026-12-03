import math
za,zb=1.959964,0.841621
m=42/24
def n(p1,p2):
    pb=(p1+p2)/2
    return (za*math.sqrt(2*pb*(1-pb))+zb*math.sqrt(p1*(1-p1)+p2*(1-p2)))**2/(p1-p2)**2
pref=36/42;hi=.43;lo=.17
print("m",m,"raw A1",n(hi,lo),"raw A2",n(pref,hi))
res={}
for rho in(0,.3,.6):
    de=1+(m-1)*rho
    for name,(a,b) in(("A1",(hi,lo)),("A2",(pref,hi))):
        s=math.ceil(n(a,b)*de); an=math.ceil(s/m)
        res[(name,rho)]=an
        print(name,"rho",rho,"DE",round(de,4),"slices/group",s,"animals",an)
        if name=="A1":
            for f in(1/4,1/8,1/2):
                pups=math.ceil(an/f)
                print("  frac",f,"pups",pups,"litters 5/6/8",[math.ceil(pups/k) for k in(5,6,8)])
a1=res[("A1",.3)];a2=res[("A2",.3)]
tot=2*a1+a2;pups=math.ceil(tot*4)
print("A4 total KO",tot,"pups@1/4",pups,"litters@6",math.ceil(pups/6))
for arr in(12,16):
    g1=arr+3;br=g1+8;g2=br+3;sl=g2+2
    print("A5 arrival",arr,"G1 birth",g1,"breeders",br,"G2 birth",g2,"slice wk",sl,"months",round(sl/4.345,2))
