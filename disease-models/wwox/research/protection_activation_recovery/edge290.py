"""Public Allen mouse light timing. From root run edge290.py CACHE OUT on the two visual288 caches."""
import numpy as np
from tag288 import classify
from flash288 import metadata,validity,window,cohort,Path,sys,dump
from pop289 import PANELS
from collections import defaultdict

def aggregates(cache,row):
    f,p,t,c,t10,states=metadata(cache,row)
    lab=classify(f,p,t10,0)
    line=row['genotype'].split('-')[0]
    sid=row['id']
    base=p['tag_start_time']
    tr=p['tag_stimulus_name']=='fast_pulses'
    assert set(p['tag_condition'][tr])=={'2.5 ms pulses at 10 Hz'}
    single=p['tag_stimulus_name']=='pulse'
    times={'10':t10,'5':base[single&(abs(p['tag_duration']-.005)<1e-5)],'train':base[tr]}
    h=defaultdict(list); pr=defaultdict(list)
    for i in np.flatnonzero(p['valid_data']):
        s=f[f'u{i}'];args=p['probe_id'][i],p['group_name'][i]
        labels=['all',('paired' if lab['paired'][i] else 'others')]
        if lab['five05'][i]:labels+=['both']
        for k,tm in times.items():
            use=tm[validity(p,tm-.02,tm+(1 if k=='train'else .016),*args)]
            if len(use)<25:continue
            if k=='train':
                pulses=use[:,None]+np.arange(10)*.1
                sets=[('early',pulses[:,:2].ravel()),('late',pulses[:,-2:].ravel()),('middle',pulses.ravel()+.05)]
                # Success over a short pulse, the nominal offset and broader flanks.
                for name,l,r in [('before',-6,-1),('lead',0,1),('preoff',1,2.25),('off',2.25,2.75),('follow',2.75,4),('full',1,4),('old',4,9),('far',11,16)]:
                    a=(window(s,pulses,l*.001,r*.001)>0)
                    b=(window(s,pulses+.05,l*.001,r*.001)>0)
                    z=a.mean(axis=0);q=b.mean(axis=0)
                    e=z[:2].mean();v=z[-2:].mean();e0=q[:2].mean();v0=q[-2:].mean()
                    for tag in labels:pr[tag,name].append([e,v,v-e,e0,v0,e-e0,v-v0,(v-v0)-(e-e0)])
            else:sets=[(k,use)]
            for name,stim in sets:
                y=np.diff(np.searchsorted(s,stim[:,None]+np.arange(-40,61)*.00025),axis=1).mean(0)/.00025
                for tag in labels:h[tag,name].append(y)
    f.close();hist=[];prob=[]
    for (tag,kind),v in sorted(h.items()):
        if len(v)<3:continue
        z=np.mean(v,0);base=z[:32].mean()
        peak=z[40:100].argmax()
        hist.append([sid,line,tag,kind,len(v),base,peak*.25,z[40+peak],*z])
    for (tag,win),v in sorted(pr.items()):
        if len(v)<3:continue
        z=np.array(v)
        prob.append([sid,line,tag,win,len(v),*np.median(z,axis=0),*np.mean(z,axis=0)])
    return hist,prob

def main(cache,out):
    allh=[];allp=[]
    for j,key in enumerate(PANELS):
        for row in cohort(cache,key):
            hist,pr=aggregates(cache,row)
            allh.extend([[j+1]+a for a in hist]);allp.extend([[j+1]+a for a in pr])
            print(row['id'],len(hist),len(pr),flush=True)
    names='early late diff sham_early sham_late adjusted_early adjusted_late adjusted_diff'.split()
    dump(out/'edge290.tsv','panel session line screen time n pre_hz peak_left_ms peak_hz '+' '.join(['bin_'+str(x) for x in range(-40,60)]),allh)
    dump(out/'onset290.tsv','panel session line screen window n '+' '.join([u+'_'+k for u in ['median','mean'] for k in names]),allp)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
