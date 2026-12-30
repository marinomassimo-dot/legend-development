"""Partial identification of selective deletion given two displayed event distributions."""
from figure import *
def results(folder):
 rows=[]
 for src in ('gr4lrg.jpg','gr4.jpg'):
    im=image(Path(folder)/src)
    for t in (45,75,110):
        pos=position(im,t,False)
        for x in (20,22,25,30,40):
            for tol in (0,2,4,6):
                d=tol*150/314
                eps=tol/412
                def frac(k,cut):
                    a,b=pos[k]
                    return np.interp(cut,np.maximum.accumulate(b),a)
                a=min(1,frac(0,x+d)+eps)
                b=max(0,frac(1,x-d)-eps)
                # If only selection takes place, observed survivor fraction r must satisfy r B(x) <= A(x).
                rows.append([src,t,x,tol,a,b,a/b])
 save('envelope.tsv','source threshold pA pixels ctl_upper ko_lower retained_bound',rows)
if __name__=='__main__':results(sys.argv[1])
