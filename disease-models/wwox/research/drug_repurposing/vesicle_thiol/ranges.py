"""Model coverage and empirical distances. No independence or formal statistical inference."""
from tools_vt import *
def main():
 d=list(tsv('distances.tsv'))
 a=load('cif_models.tsv','pdb')
 subsets={'all':set(p for p, in a),'first':{p for p, in a if a[p,]['phase']=='initial'},'synaptic_rat':set('9B8P 9BRB 9BRC 9BRD'.split()),'synaptic_mouse':set('9BRA 9BRQ 9BRR 9BRS 9BRT 9BRU'.split()),'adp_near':{p for p, in a}}
 def series(group,r):return r['pdb'] in subsets[group] and (group!='adp_near' or (r['min_CB1_to_ADP']!='NA' and float(r['min_CB1_to_ADP'])<6))
 def rec(name,rows):
    for k in ('CA','CB','SG'):
        xs=sorted((float(r[k]),r['pdb'],r.get('chain',r.get('chain1'))) for r in rows if r[k]!='NA')
        if xs:yield [name,k,len(rows),len(xs),*xs[0],*xs[-1]]
 out=list(rec('control',list(tsv('ss_controls.tsv'))))
 for u in subsets:
    out.extend(rec(u,[r for r in d if r['site1']=='254' and r['site2']=='532' and series(u,r)]))
 write('geometry_ranges','set atoms candidates observed shortest_A min_id min_chain longest_A max_id max_chain',out)
if __name__=='__main__':main()
