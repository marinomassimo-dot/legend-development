"""Role of reactive-state versus lineage markers in the two-source sensitivity calculation."""
from mixture import *
tab=[]
for r in read('mixture_predictions.tsv'):
 if r['other']!='Astrocyte':continue
 arm=r['arm'];anc=r['ref1']
 a=[x for x in read('mixture_need.tsv') if x['arm']==arm and x['glia']=='Astrocyte' and x['source']=='mean'][0]
 x=float(a['wC']);n=float(a['n_share']);g=float(a['other_share']);need=float(a['required_odds_ratio'])
 scale={u['anchor']:float(u['KO_mean'])/float(u['control_mean']) for u in read('mixture_anchors.tsv') if u['arm']==arm}
 for d in ['astro','reactive']:
    ratio=scale[anc]/scale[d]
    pred=g+(n-g)*x*ratio/(1-x+x*ratio)
    tab.append([arm,anc,d,scale[anc],scale[d],ratio,need,ratio/need,pred,float(r['obs_KO'])])
save('mixture_reactive.tsv','arm anchor other fold_neu fold_other marker_odds_ratio required_odds_ratio extra_other_factor predicted_loss observed_loss',tab)
