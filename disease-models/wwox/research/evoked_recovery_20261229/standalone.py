"""A separate CA1-ProS comparison suggested by the independent K8-F review."""
from route import *
def main(d,out):
    panel.extend(['Dcx','Sox11','Calb1'])
    targets[:]=panel
    download(d)
    f=out/'standalone.sha256'
    h=''.join(hashlib.sha256((d/(g+'.bin')).read_bytes()).hexdigest()+' '+g+'.bin\n' for g in panel)
    if f.exists():assert h==f.read_text()
    else:f.write_text(h)
    a=data(d)
    group,lookup,cat,lit,u,tx,regs=a
    rows=[]
    audit=[]
    for reg in ['CA1-ProS','HIP_Glut']:
        store={}
        for add in range(4):
            keys=cat
            if add:
                early=(tx[:,panel.index('Dcx')]>0)|(tx[:,panel.index('Sox11')]>0)
                cb=tx[:,panel.index('Calb1')]>0
                keys=np.column_stack([cat]+([early,cb] if add==1 else [early] if add==2 else [cb]))
            for n in ([1,3,5,10] if add<2 else [5]):
                m=source_means((group,lookup,keys,lit,u,tx,regs),regs[reg],n,panel)
                if n==5:store[add]=m
                if len(m)<2 or add>=2:continue
                l=np.array([v[0] for v in m.values()])
                size=round(sum(v[1] for v in m.values()))
                z=np.stack([v[2] for v in m.values()])
                for gene in ['Wwox','Slc38a2']:
                    y=z[:,:,panel.index(gene)]
                    def fc(q):
                        r=q.mean(0)
                        b=np.r_[r[1:].mean(),r[1:]]
                        return np.divide(r[0],b,out=np.full_like(b,np.nan),where=b>0)
                    dlt=y[:,0]-y[:,1:].mean(1)
                    om=[fc(np.delete(y,i,axis=0))[0] for i in range(len(l))]
                    lo=[fc(y[l!=j])[0] for j in np.unique(l)] if len(set(l))>=2 else [np.nan]
                    rows.append([reg,int(add),n,len(l),len(set(l)),size,int(size>=30 and len(l)>=10),gene,*(y>0).sum(0),(dlt<0).sum(),(dlt==0).sum(),(dlt>0).sum(),*fc(y),np.min(om),np.max(om),np.min(lo),np.max(lo)])
        for selection,ids in [('full_match',sorted(store[1])),('intersection',sorted(set.intersection(*(set(y) for y in store.values()))))]:
            for scheme,b in store.items():
                if not set(ids)<=set(b):continue
                l=[b[j][0] for j in ids]
                for gene in ['Wwox','Slc38a2']:
                    v=np.array([b[j][2][:,panel.index(gene)] for j in ids])
                    audit.append([reg,selection,scheme,len(ids),len(set(l)),round(sum(b[j][1] for j in ids)),gene,*v.mean(0),*fc(v)])
    tab(out/'state_comp.tsv','region subset scheme mice litters weight gene guide non safe fold vsN vsS',audit)
    tab(out/'standalone.tsv' ,'region state bins mice litters weight usable gene miceW miceN miceS lower equal higher fold nontarget safe minMouse maxMouse minLitter maxLitter',rows)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
