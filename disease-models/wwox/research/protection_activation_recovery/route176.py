"""Descriptive decomposition in public Wwox-guide nuclei, no imputation or offsets.
python3 route176.py CACHE OUTPUT. Reuses branch175.py support, not an independent sample.
"""
from branch175 import Path, sys, np, load_arms, expand, sources, fold, save

PANEL = ("Gclm Gclc Gss Gsr Gpx1 Oplah Ggt1 Gls Slc38a1 Gad1 Gad2 Slc32a1 "
         "Ckb Ckmt1 Slc6a8 Syt2 Kcnc1 Kcnc2 Mpc2").split()


def ratio(x, y):
    return x / y if y > 0 else "NA"


def run(cache, out):
    _, _, arms, depth, _, src, lit, cat, ctx, _, exc, inh, pv, _, _ = load_arms(cache)
    a = dict(expand(cache, "route176.sha256", depth))
    state = np.c_[cat, (a["Dcx"]+a["Sox11"]) > 0, a["Calb1"] > 0]
    fast = sum((a[g] > 0).astype(int) for g in ("Kcnc1", "Kcnc2", "Syt2"))
    gad = a["Gad1"]+a["Gad2"]
    masks = {"PV": ctx & inh & pv, "Glut": ctx & exc,
             "Fast": ctx & (gad>0) & (a["Slc17a7"]==0) & (fast>=2) & (a["Sst"]==0),
             "Pyr": ctx & (a["Slc17a7"]>0) & (a["Camk2a"]>0) & (gad==0)}
    vals = np.column_stack([a[g]*1e6/depth for g in PANEL])
    a["Gad"] = gad
    pair = ["Gad", "Gls", "Slc38a1", "Slc32a1", "Gclc", "Gss", "Ckmt1"]
    # Presence of both RNAs in the same nucleus. Absence includes sampling zeros.
    joint = np.column_stack([(a["Gclm"]>0)&(a[g]>0) for g in pair])
    features = np.c_[vals, vals>0, joint]
    rows, pairs = [], []
    for key, partner in [("PV","Glut"), ("Fast","Pyr")]:
        for bins in [5,3,10]:
            meta = state if key=="PV" else state[:,[0,1,4,5]]
            ix, est = sources(masks[key], bins, arms, depth, meta, src, features)
            _, other = sources(masks[partner], bins, arms, depth, meta, src, features)
            animals = sorted(est.keys() & other.keys())
            cube = np.stack([est[k] for k in animals])
            family = np.array([lit[np.flatnonzero(src==k)[0]] for k in animals])
            ix = ix[np.isin(src[ix], animals)]
            counts = np.bincount(arms[ix])
            prefix = [key,bins,len(animals),len(set(family)),*counts]
            n = len(PANEL)
            avg = cube.mean(0)
            target, ctrl = avg[0], avg[1:].mean(0)
            means = np.c_[target[:n], ctrl[:n]]
            pos = np.c_[target[n:2*n], ctrl[n:2*n]]
            totals, vsn, vss = fold(cube)
            leave = np.stack([fold(cube[family!=j])[0] for j in np.unique(family)])
            for j,g in enumerate(PANEL):
                t,c = pos[j]
                conditional = means[j,0]*c/(means[j,1]*t) if min(t,c,means[j,1])>0 else "NA"
                if conditional != "NA":
                    assert np.isclose(conditional*(t/c),totals[j])
                detected = [int((a[g][ix[arms[ix]==b]]>0).sum()) for b in range(3)]
                rows.append(prefix+[g,*detected,*means[j],*pos[j],ratio(t,c),conditional,
                                    totals[j],vsn[j],vss[j],leave[:,j].min(),leave[:,j].max()])
            for j,g in enumerate(pair):
                ids = [PANEL.index(q) for q in (["Gad1","Gad2"] if g=="Gad" else [g])]
                def relative(c):
                    t,b,s = c.mean(0)
                    return ratio(t[0]*(b[ids]+s[ids]).sum(),(b[0]+s[0])*t[ids].sum())
                omit = [relative(cube[family!=k]) for k in np.unique(family)]
                dt = cube[:,0,:]-cube[:,1:,:].mean(1)
                x,y = dt[:,0],dt[:,ids].sum(1)
                quadrant = [int(((x*z>0)&(y*v>0)).sum()) for z,v in [(-1,-1),(-1,1),(1,-1),(1,1)]]
                pairs.append(prefix+[g,target[2*n+j],ctrl[2*n+j],relative(cube),min(omit),max(omit),
                                     *quadrant,len(animals)-sum(quadrant)])
    head = "class bins mice litters nT nN nS "
    save(out/"route176.tsv",head+"gene detectedT detectedN detectedS meanT meanC posT posC "
         "detection_fold positive_cpm_fold aggregate_fold vsN vsS omit_litter_lo omit_litter_hi",rows)
    save(out/"joint176.tsv",head+"partner joint_posT joint_posC relative_fold omit_litter_lo omit_litter_hi "
         "both_lower Gclm_lower_only partner_lower_only both_higher ties",pairs)


if __name__=="__main__":
    run(Path(sys.argv[1]),Path(sys.argv[2]))
