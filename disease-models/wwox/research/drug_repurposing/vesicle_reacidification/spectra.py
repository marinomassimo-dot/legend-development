"""Look for distinct supporting fragments in pooled *separate* DDA injections."""
from traces import *
def cv(el):
    return {u.get('accession'):u.get('value') for u in el.findall('.//{*}cvParam')}
def decode(el):
    r={}
    for b in el.findall('.//{*}binaryDataArray'):
        tags=cv(b)
        x=base64.b64decode(b.findtext('{*}binary'))
        if 'MS:1000574' in tags:x=zlib.decompress(x)
        else:assert 'MS:1000576' in tags
        assert 'MS:1000523' in tags or 'MS:1000521' in tags
        arr=np.frombuffer(x,dtype='<f8' if 'MS:1000523' in tags else '<f4').astype(float)
        for k,name in [('MS:1000514','mz'),('MS:1000515','intensity')]:
            if k in tags:r[name]=arr
    assert len(r['mz'])==len(r['intensity'])==int(el.get('defaultArrayLength'))
    return r['mz'],r['intensity']
def main(p):
    rows=[];top=[];out=[]
    for pol in ['neg','pos']:
        f=p/'flyms'/'FILES'/'DERIVED_FILES'/'FRAG'/('FRAG_'+pol.upper()+'.mzML')
        h=digest(f)
        ions=[t for t in table(Path('peak_qc.tsv')) if t['mode']==pol and t['pass']=='1']
        masses=np.array([float(i['target_mz']) for i in ions])
        rt=np.array([float(i['rt']) for i in ions])
        seen=np.zeros((len(ions),2),int);total=0
        for _,s in ET.iterparse(f):
            if not s.tag.endswith('}spectrum'):continue
            u=cv(s)
            if u['MS:1000511']!='2':s.clear();continue
            assert next(t.get('unitName') for t in s.findall('.//{*}cvParam') if t.get('accession')=='MS:1000016')=='minute'
            t=float(u['MS:1000016'])*60;mm=float(u['MS:1000744']);total+=1
            near=abs(masses/mm-1)<10e-6
            seen[:,0]+=near.astype(int)
            for i in np.flatnonzero(near&(abs(rt-t)<15)):
                seen[i,1]+=1;tag=ions[i]['ion'];scan=s.get('id').split('scan=')[-1]
                m,y=decode(s)
                if len(m)==0 or not y.max():continue
                idx=np.argsort(-y)
                for j in idx[:10]:top.append([pol,tag,ions[i]['peak'],scan,t,mm,m[j],y[j]/y.max()])
                peaks=[]
                for b in [136.06177,152.05669,134.04722,150.04213,78.95905,96.96962,158.92539,346.05581,426.02214,348.07036,428.03669]:
                    peaks.append(y[abs(m-b)<max(b*1.e-5,.002)].max(initial=0)/y.max())
                rows.append([pol,tag,ions[i]['peak'],scan,t,mm,len(m),m[idx[0]],*peaks])
            s.clear()
        for i,k in enumerate(ions):
            out.append([f.name,h,total,k['ion'],k['peak'],k['rt'],*seen[i]])
    save('ms2_summary.tsv','file sha256 scans ion peak rt mass_hits mass_and_time',out)
    save('ms2_check.tsv','mode ion peak scan seconds precursor fragments base adenine_pos guanine_pos adenine_neg guanine_neg PO3 H2PO4 P2O6H AMPneg ADPneg AMPpos ADPpos',rows)
    save('ms2_top.tsv','mode ion peak scan seconds precursor product relative',top)
if __name__=='__main__':main(Path(sys.argv[1]))
