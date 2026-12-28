"""Optimistic identifiability bound, no fitted coefficients or measured drug data."""
from itertools import product
from entry import np,save

channels=['cytosol_intact','outside_cleavage','endosome_rebuild','cystine_exchange']
# Unit gain, in an idealized isolated recipient with fixed losses and no recycling.
# Selective blocks without rerouting. Exchange makes free Cys from extracellular cystine.
readouts={
 'increment':[1,1,1,1],
 'donor_cys_label':[1,1,1,0],
 'GSS_independent':[1,0,0,0],
 'ecto_cleavage_dependent':[0,1,0,0]}
def rows():
    for k in range(1,len(readouts)+1):
        m=np.array(list(readouts.values())[:k])
        for x in product(range(2),repeat=4):
            if sum(x)==1:
                yield [k,list(readouts)[k-1],int(np.linalg.matrix_rank(m)),
                       channels[x.index(1)],','.join(map(str,m@x))]
if __name__=='__main__':
    save('identifiability','available added rank pure_route ideal_pattern',rows())
