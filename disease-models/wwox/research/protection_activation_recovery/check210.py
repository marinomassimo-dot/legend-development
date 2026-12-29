"""Cross-check spike times and STTC against a direct interval union algorithm."""
from neuro210 import *
def brute(a,b,w,T):
    def cover(x):
        hi=-1;t=0
        for y in x:
            t+=min(y+w,T)-max(y-w,hi,0);hi=min(y+w,T)
        return t/T
    def pairs(x,y):
        return np.mean([np.min(np.abs(y-i))<=w for i in x])
    return (score(pairs(a,b),cover(b))+score(pairs(b,a),cover(a)))*.5
def main(folder,out):
    tests=[]
    for i,src,T,v in load(folder):
        x=part(v,0,min(T,600))
        p,q=sorted(eligibility(x,min(T,600)*.1),key=lambda j:len(x[j]))[:2]
        t=min(T,600);check=stats([x[p],x[q]],t,[.010])[0,1][0,0]
        ref=brute(x[p],x[q],.010,t)
        assert abs(check-ref)<1e-10
        tests.append([i,p,q,t,check,ref,abs(check-ref)])
    write_table(out/'verify210.tsv','record c1 c2 seconds fast direct difference',tests)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
