"""Source panel checks for reverse perturbation and a remote cortical site."""
from pathlib import Path
import hashlib,sys,urllib.request
import numpy as np
from statecell import save
from two_clock import cells


def get(cache):
    cache.mkdir(exist_ok=True,parents=True)
    for line in Path(__file__).with_suffix('.sha256').read_text().splitlines():
        digest,name=line.split()
        path=cache/name
        if not path.exists():
            with urllib.request.urlopen('https://cdn.elifesciences.org/articles/26177/'+name,timeout=45) as f:
                data=f.read()
            path.write_bytes(data)
        assert hashlib.sha256(path.read_bytes()).hexdigest()==digest
        yield name.split('fig',1)[1][:-8],cells(path)


def block(d,first,i,n):
    cols=[chr(ord(first)+j) for j in range(1,n+1)]
    assert [d[c+str(i)].strip() for c in cols]==(['Pre','Light','Post'] if n==3 else ['Pre','Post'])
    labels=[]
    vals=[]
    while first+str(i+1) in d and isinstance(d.get(cols[0]+str(i+1)),float):
        i+=1
        labels.append(d[first+str(i)].strip())
        vals.append([d[c+str(i)] for c in cols])
    assert len(set(labels))==len(vals)>=5
    return labels,np.array(vals)


def stats(v):
    omit=(v.sum()-v)/(len(v)-1)
    return [v.mean(),np.median(v),np.sum(v<0),np.sum(v>0),omit.min(),omit.max()]


def run(cache,out):
    out.mkdir(exist_ok=True,parents=True)
    voltage,spikes=[],[]
    for name,d in get(cache):
        if name.startswith('3-'):
            for pos,title in d.items():
                if not isinstance(title,str) or 'activation during' not in title:continue
                _,q=block(d,pos[0],int(pos[1:])+1,2)
                voltage.append([pos,title.split()[0],'awake' if 'non-anesthetized' in title else 'anesthetized',
                                'Down' if 'Down' in title else 'Up',len(q),*q.mean(0),*stats(q[:,1]-q[:,0])])
        else:
            c='PV' if name.endswith('data1') else 'SST'
            n=3 if 'supp5' in name else 2
            heads=sorted([int(k[1:]) for k,v in d.items() if v=='Animal Number'])
            a,b=[block(d,'A',i,n) for i in heads]
            assert a[0]==b[0]
            for j in range(1,n):
                z=np.stack([a[1][:,[0,j]],b[1][:,[0,j]]])
                assert (z[:,:,0]>0).all()
                delta=z[:,:,1]-z[:,:,0]
                frac=delta/z[:,:,0]
                for site in range(2):
                    spikes.append([name,c,'Light' if j==1 and n==3 else 'Post',site+1,len(delta[site]),
                                   *z[site].mean(0),*stats(delta[site]),*stats(frac[site]),
                                   np.sum(delta[0]*delta[1]>0),np.mean(frac[0]-frac[1])])
    assert len(spikes)==16 and len(voltage)==8
    suffix='change median negative positive delete_min delete_max'
    save(out/'spread_voltage.tsv','position cell condition start n pre post '+suffix,voltage)
    save(out/'spread_spikes.tsv','sheet cell phase site n pre active '+suffix+' '+
         ' '.join('fraction_'+k for k in suffix.split())+' same_sign near_minus_far_fraction',spikes)


if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))

