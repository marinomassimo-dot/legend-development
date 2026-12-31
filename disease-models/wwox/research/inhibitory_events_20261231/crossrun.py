from crossed import *
def selected():
 keep={}
 for i,r in enumerate(candidates()):
    if r['independent'] or r['pair_id']==114916:
        keep.setdefault(r['ext_id'],[]).append((i+1,r))
 return [min(g,key=lambda p:(-p[1]['support'],p[1]['pair_id'],p[1]['pre2'],p[1]['post2'])) for g in keep.values()]
if __name__=='__main__':
 folder=root/'crossed';folder.mkdir(exist_ok=True)
 obtain.extract=extract
 for j,row in selected():
    obtain.fetch(folder,row,j)
