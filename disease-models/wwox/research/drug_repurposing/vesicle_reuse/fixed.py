"""Fresh computational histories of selected pure-OFF cases with frozen rules."""
from preserve import *
def main(root):
    p.work=root/'preserve'
    grid=[k for k in list(contexts())[:5]if k[0]in (18,48,64)]
    old={}
    for k in grid[1:]:
        a,w=matrix(k,grid[0],892713,0,0,0,u.fresh)
        old[k]=robust(a)[0]
    seeds=(131019,192881,243779,420211,704227,970441)
    p.work=root/'fixed';p.work.mkdir(exist_ok=True)
    shutil.copytree(root/'inputs',p.work/'inputs',dirs_exist_ok=True)
    u.compute(grid,seeds,preserve=True)
    out=[]
    for k,s in itertools.product(grid[1:],seeds):
        a,w=matrix(k,grid[0],s,0,0,0,u.fresh)
        v=old[k]
        m=evalrule(a,v)
        x,y,z=score(a,v)
        slack=a[:,:,-1]-.02*a[:,:,-2]-a[:,:,:-2]@v
        assert abs(slack.min()-m)<1e-8
        j,r=np.unravel_index(slack.argmin(),slack.shape)
        if r<16:tag='baseline';b=r;action='none'
        else:
            tag='I'if r<26 else 'E'
            b=[6,7,9,12,13][(r-16)//2]if r<26 else [0,1,2,3,4,5,6,7,8,9,12,13][(r-26)//2]
            action=['0.8','0.6'][r%2]
        out.append(dict(i=k[0],seed=s,work=w,margin=m,ok=int(m>=0 and w>=.98),floor=x,I=y,E=z,binding=tag,bin=b,series=series[j],action=action,rule=','.join(f'{t:.12g}'for t in v)))
    save('fixed.tsv',out)
if __name__=='__main__':p.trials=int(sys.argv[2]);main(Path(sys.argv[1]))
