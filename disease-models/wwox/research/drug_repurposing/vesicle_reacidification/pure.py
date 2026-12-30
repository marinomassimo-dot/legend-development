"""Non-WWOX reference only. FPKM from purified cortical populations, mm9 Cufflinks."""
from common import *
import sys,re,gzip,xlrd
def pure(p):
    info=[];seq={}
    for l in (p/'nm.txt').read_text().split('//\n'):
        if 'VERSION' not in l:continue
        name=l.split('VERSION')[1].split()[0]
        a=''.join(re.search(r'/translation="([^"]+)',l)[1].split())
        clues=(int('AELHHQQ' in a),int('PTEDEV' in a))
        assert ('EEFDF' in a)!=('PTEDEV' in a)
        info.append([name,len(a),*clues])
        stem=name.split('.')[0]
        assert seq.setdefault(stem,clues)==clues
    save('refseq.tsv','name length N C',info)
    rows=[];src=[];raw=[]
    for fn in sorted(p.glob('GSM*.xls.gz')):
        g=fn.name.split('.')[0];s=(p/(g+'.soft')).read_text()
        name=re.search('Sample_title = (.+)',s)[1].strip()
        source=re.search('Sample_supplementary_file_1 = (.+)',s)[1].strip()
        src.append([g,name,source.replace('ftp:','https:'),digest(fn)])
        file=xlrd.open_workbook(file_contents=gzip.open(fn,'rb').read(),on_demand=True)
        x=file.sheet_by_name('isoform FPKM')
        y=[x.row_values(i) for i in range(1,x.nrows) if x.cell_value(i,0)=='Atp6v0a1']
        a={r[1]:float(r[2]) for r in y}
        assert len(y)==len(a) and set(a)<=set(seq)
        for t,v in a.items():raw.append([g,name,t,v])
        total=sum(a.values())
        if total>0:
            nf,cf=[sum(v*seq[t][j] for t,v in a.items())/total for j in [0,1]]
            canonical=a.get('NM_016920',0)/total
        else:nf=cf=canonical=np.nan
        rows.append([g,name,re.sub('[0-9]+$','',name),len(a),total,nf,cf,canonical])
        file.release_resources()
        print(name,total,cf,flush=True)
    assert len(rows)==17
    save('pure_input.tsv','sample name source sha256',src)
    save('pure_series.tsv','sample name transcript FPKM',raw)
    save('pure.tsv','sample name context n_tx total N_frac C_frac canonical_frac',rows)
if __name__=='__main__':pure(Path(sys.argv[1])/'ref')
