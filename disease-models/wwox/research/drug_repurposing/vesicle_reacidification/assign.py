"""Which sample mapping is consistent with the authors' independently annotated peaks?"""
from peaks import *
import zipfile,io
def supplement(f,k):
    src=zipfile.ZipFile(io.BytesIO(zipfile.ZipFile(f).read('Supplementary_tables.xlsx')))
    strings=[''.join(t.itertext()) for t in ET.fromstring(src.read('xl/sharedStrings.xml'))]
    for r in ET.fromstring(src.read('xl/worksheets/sheet%d.xml'%k)).findall('.//{*}row'):
        if int(r.get('r'))<5:continue
        row={}
        for c in r.findall('{*}c'):
            v=c.findtext('{*}v')
            if v:row[re.sub('[0-9]','',c.get('r'))]=strings[int(v)] if c.get('t')=='s' else v
        if 'B' in row and 'C' in row:yield row
def sample(d):
    return {r['Sample Name']:(r['Factor Value[Wwox manipulation]'],r['Factor Value[Amyloid]']) for r in table(d/'s_MTBLS12344.txt')}
def groups(labels,test,bg):
    choices=['RNAi Control','Wwox RNAi'] if test=='KD' else ['Control gRNA','Wwox gRNA']
    return tuple(np.where([v==(c,bg) for v in labels])[0] for c in choices)
def factor(y,a,b):
    if min(len(a),len(b))==0 or np.min(y[np.r_[a,b]])<=0:return np.nan
    return np.mean(np.log2(y[b]))-np.mean(np.log2(y[a]))
def main(d,cache,doc):
    samples=sample(d)
    controls=[];rows=[]
    for pol in ['neg','pos']:
        files=mapping(d,pol);keys=list(files)
        ds=read_cache(cache,pol,files)
        for how in ['assay','sample']:
            labs=[samples[k if how=='assay' else files[k][1]] for k in keys]
            for (j,k),(x,y) in zip(files.items(),labs):
                group='pool' if j.startswith('Pool') else 'blank' if j.startswith('Matrix') else 'biological'
                rows.append([pol,how,j,k[1],x,y,group])
            for test,sheet in [('KD',5),('gain',8)]:
                for r in supplement(doc,sheet):
                    if r.get('F')!='Exact Standard Match':continue
                    a,t=float(r['B']),float(r['C'])
                    hit=[(i,u) for i,u in enumerate(target(d,pol)) if u[0].startswith('cal') and abs(u[1]-a)<.00015 and abs(u[2]-t)<1]
                    if not hit:continue
                    i,u=hit[0]
                    vals=np.array([integrate(ds[k],i,t)[0] for k in keys])
                    for bg,col in [('LacZ','S'),('AB42','R')]:
                        if col not in r:continue
                        ix,iy=groups(labs,test,bg)
                        predicted=factor(vals,ix,iy)
                        observed=float(r[col])
                        controls.append([pol,r['E'],r['A'],how,test,bg,len(ix),len(iy),sum('Exp' not in keys[l] for l in np.r_[ix,iy]),observed,predicted,abs(predicted-observed)])
    assert len(controls)>=40
    save('mapping.tsv','mode route assay sample_column assigned_intervention background actual_injection',rows)
    save('known_contrasts.tsv','mode name peak_id route contrast background n_reference n_target pool_or_blank reported_log2 extracted_log2 absolute_gap',controls)
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
