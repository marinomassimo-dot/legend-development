"""Local support. Compare alternative junctions within a site. Never reconstruct a full coding molecule."""
from human_recount import *
def run():
    data=load('human_unit.tsv','feature run')
    sites=load('archived_junctions.tsv','feature')
    runs=[r['run']for r in tsv('archived_counts.tsv')]
    scale=np.array([int(r['reads'])/1e6 for r in tsv('archived_counts.tsv')])
    reads=[];summary=[]
    for c in ('reads','five_words','Q20'):
        def vec(key):
            return np.array([int(data[key,r][c])for r in runs])
        for gene,ch,labels,pairs in [
          ('SLC25A39','17',('A351','B359','C336','partial','upstream'),
           ('44322808:44322528','44322808:44322552','44323284:44322528','44323284:44322552','44323284:44322852')),
          ('PRDX2','19',('entry','exit','short'),('12800177:12799989','12799859:12797166','12800177:12797166')),
          ('GSS','20',('early','short','inc','late','alt'),('34945953:34943006','34945953:34937023','34945953:34942627','34929401:34928951','34929401:34929237'))]:
            x={}
            for lab,site in zip(labels,pairs):
                key=gene+':'+ch+':'+site
                assert int(sites[key,]['valid_words'])==10
                x[lab]=vec(key)
                reads.append([gene,lab,key,c,*x[lab]])
            if gene=='SLC25A39':
                tests={'B_share':(x['B359'],x['A351']+x['B359']),'upstream_skip':(x['C336']+x['partial'],x['C336']+x['partial']+x['upstream']),'C_share_three':(x['C336'],x['A351']+x['B359']+x['C336'])}
            if gene=='PRDX2':
                x['include_avg']=(x['entry']+x['exit'])/2
                tests={'skip_entry':(x['short'],x['short']+x['entry']),'skip_exit':(x['short'],x['short']+x['exit']),'skip_avg':(x['short'],x['short']+x['include_avg'])}
            if gene=='GSS':
                tests={'early_share':(x['early'],x['early']+x['short']+x['inc']),'late_share':(x['late'],x['late']+x['alt'])}
            def save(test,y,kind):
                z=effect(y)
                summary.append([gene,test,c,kind,*y,y[:2].mean(),y[2:].mean(),*z])
            for name,(u,v)in tests.items():save(name,100*u/v,'percent')
            for name,u in x.items():
                if min(u)<=0:continue
                for ref,den in [('perMillion',scale),('perGene',vec(gene))]:
                    save(name,np.log2(u/den),'log2_'+ref)
    write('local_markers','gene label feature filter ctrl1 ctrl2 loss1 loss2 loss3 loss4',reads)
    write('local_tests','gene test filter unit ctrl1 ctrl2 loss1 loss2 loss3 loss4 control loss delta min_omit max_omit of15',summary)
if __name__=='__main__':run()
