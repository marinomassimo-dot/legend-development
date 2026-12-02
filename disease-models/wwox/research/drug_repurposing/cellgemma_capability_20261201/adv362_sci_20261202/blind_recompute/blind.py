import json,gzip,numpy as np
R='/home/desktop/legend-development/'
W_='/home/desktop/legend-development/.claude/worktrees/sci-adv362-cellgemma-20261202/disease-models/wwox/research/drug_repurposing/gse156243/'
O='/home/desktop/legend-development/.claude/worktrees/sci-adv362-cellgemma-20261202/disease-models/wwox/research/drug_repurposing/cellgemma_capability_20261201/adv362_sci_20261202/blind_recompute/out/'
uni=set()
with gzip.open(R+'files/geo/GSE156243/GSE156243_CWT_2_CKO_4_Salmon_gene_count_table.txt.gz','rt') as f:
    next(f)
    for l in f:
        p=l.rstrip('\n').split('\t')
        if sum(float(x) for x in p[1:7])>=10: uni.add(p[0])
print(len(uni))
qs=json.load(open(W_+'derived/query_sets.json'))
mk={}
for l in open(W_+'marker_sets_declared.tsv').read().splitlines()[1:]:
    a,b=l.split('\t');mk[a]=b.split(',')
def midrank(v):
    o=np.argsort(v,kind='stable');s=v[o];r=np.empty(len(v))
    i=0;n=len(v)
    while i<n:
        j=i
        while j+1<n and s[j+1]==s[i]: j+=1
        r[o[i:j+1]]=(i+j)/2+1;i=j+1
    return r
rng=np.random.default_rng(7)
T=open(O+'blind_T.tsv','w');T.write('decoder\tset\tn_up_in_UD\tn_dn_in_UD\tT\tnullA_mean\tnullA_sd\tpA\n')
Wf=open(O+'blind_W.tsv','w');Wf.write('decoder\tset\tn_in_UD\tW\n')
for d in ['hepg2','k562','tahoe','l1000']:
    raw=json.load(open(f'/home/desktop/.claude/jobs/ca07d999/tmp/mdl/{d}/mean_delta_global.json'))
    g=[k for k,v in raw.items() if k in uni and isinstance(v,(int,float)) and v!=0]
    v=np.array([raw[k] for k in g],float);pc=dict(zip(g,midrank(v)/len(g)))
    for s in ['S1','S3','S0']:
        up=[x for x in dict.fromkeys(qs[s]['up']) if x in pc];dn=[x for x in dict.fromkeys(qs[s]['down']) if x in pc]
        pu=np.array([pc[x] for x in up]);pd=np.array([pc[x] for x in dn])
        t=pu.mean()-pd.mean()
        pool=np.concatenate([pu,pd]);nu=len(pu);nn=[]
        for _ in range(2000):
            q=rng.permutation(pool);nn.append(q[:nu].mean()-q[nu:].mean())
        nn=np.array(nn);p=(1+np.sum(np.abs(nn)>=abs(t)))/(2001)
        T.write(f'{d}\t{s}\t{len(up)}\t{len(dn)}\t{t:.6f}\t{nn.mean():.6f}\t{nn.std(ddof=1):.6f}\t{p:.5f}\n')
    if d in('hepg2','tahoe'):
        m=[x for x in mk['cell_cycle_proliferation'] if x in pc]
        Wf.write(f'{d}\tcell_cycle_proliferation\t{len(m)}\t{np.mean([pc[x] for x in m])-0.5:.6f}\n')
