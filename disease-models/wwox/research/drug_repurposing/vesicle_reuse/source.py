"""Image-level sensitivity analysis only. Headings and footers in the source workbook are retained separately."""
from paired_summary import read as records,save,root
import sys, hashlib,statistics as st,math
from pathlib import Path
sys.path.append(str(root.parent/'vesicle_thiol'))
from slice_check import read
def sheet(d,k):
    fn=d/f'elife-71198-fig{k}-data1.xlsx'
    name,q=next(read(fn,[1]))
    assert name=='Sheet1'
    return q
def measure(a):
    s=sorted(a);k=len(s)//5
    return [len(a),st.mean(a),st.stdev(a)/math.sqrt(len(a)),st.median(a),st.mean(s[k:-k]) if k else st.mean(a),st.mean(s[:-1]),s[-1],len(set(a))]
def column(q,c,start):
    a=[]
    while isinstance(q.get(c+str(start)),float):a.append(q[c+str(start)]);start+=1
    return a
panels=[
(3,'D','SV2','T U V',62,[44,23,37],[18.33,20.45,18.04]),
(3,'F','VGLUT1','AE AF AG',77,[37,24,23],[13.52,30.33,16.38]),
(3,'H','VGAT','AP AQ AR',52,[34,11,32],[16.76,40.56,21.77]),
(5,'C','VGAT200','J K L',38,[11,15,15],[17.38,111.7,20.39]),
(5,'E','VGAT50','U V W',53,[40,32,20],[21.13,60.04,20.73]),
(5,'G','CHC200','AG AH AI',54,[36,42,13],[21.50,22.86,17.23]),
(5,'I','CHC50','AT AU AV',38,[22,26,8],[20.09,19.23,17.90])]
def main(d):
    src=[dict(file=f.name,sha256=hashlib.sha256(f.read_bytes()).hexdigest(),url='https://pmc-oa-opendata.s3.amazonaws.com/PMC8752090.1/'+f.name) for f in sorted(d.glob('elife-71198-fig*-data1.xlsx'))]
    save('source_books.tsv',src)
    out=[];rank=[]
    for fig,panel,name,cols,footer,n,means in panels:
        q=sheet(d,fig)
        start=10 if fig==3 else 11
        groups=[]
        for i,col in enumerate(cols.split()):
            a=column(q,col,start);groups.append(a)
            row=dict(panel=str(fig)+panel,transporter=name,col=col,condition=q[col+str(start-1)],caption_n=n[i],footer_n=int(q[col+str(footer)]),caption_mean=means[i])
            row.update(zip('numeric_n mean sem median trimmed20 drop_max maximum unique'.split(),measure(a)))
            row['mismatch_n']=int(len(a)!=n[i] or len(a)!=row['footer_n'])
            out.append(row)
        a,b,c=groups
        pr=lambda x,y:sum((u>v)+.5*(u==v) for u in x for v in y)/(len(x)*len(y))
        rank.append(dict(panel=str(fig)+panel,mean_ratio=st.mean(b)/st.mean(a),median_ratio=st.median(b)/st.median(a),trimmed_ratio=measure(b)[4]/measure(a)[4],larger=pr(b,a),third_larger=pr(c,a),max_omitted=st.mean(sorted(b)[:-1])/st.mean(a)))
    save('retrieval.tsv',out);save('retrieval_order.tsv',rank)
    q=sheet(d,5);out=[]
    for fig,cols in [('5K','BF BG'),('5L','BL BM')]:
        for c in cols.split():
            series={int(q['BK'+str(j)]):q[c+str(j)] for j in range(11,119)}
            for early,late in [((0,24),(96,117)),((15,24),(108,117)),((0,12),(90,114))]:
                def mean(pair):return st.mean(t for j,t in series.items() if pair[0]<=j<=pair[1])
                def peak(pair):return min((t,j)for j,t in series.items() if pair[0]<=j<=pair[1])
                y,t=peak((27,45));z,u=peak((120,180))
                first=mean(early)-y;second=mean(late)-z
                out.append(dict(panel=fig,col=c,condition=q[c+'10'],initial=early[0],local=late[0],last=late[1],t1=t,t2=u,first=first,second=second,ratio=second/first,global2=mean(early)-z))
    save('paired_optical.tsv',out)
if __name__=='__main__':main(Path(sys.argv[1]))
