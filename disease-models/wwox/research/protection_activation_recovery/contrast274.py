"""Extraction sensitivity and change of time units. No cell-level inference."""
from pathlib import Path
import itertools,csv
def records():
    with Path(__file__).with_name('ph274.tsv').open() as f:
        return list(csv.DictReader(f,delimiter='\t'))
def contrasts():
    r=records()
    def bounds(name,cell='Py',signal='pH'):
        a=[float(x[name]) for x in r if x['cell']==cell and x['signal']==signal and x[name]!='NA']
        assert len(a)==27
        return min(a),max(a)
    for cell in ['PV','SST','VIP']:
        for k in ['magnitude','extreme','half_t','t2','t4']:
            a,b=bounds(k,cell),bounds(k)
            yield cell+'_minus_Py',k,min(a)-max(b),max(a)-min(b)
    for cell in ['Py','SST','VIP']:
        a,b=bounds('half_t',cell),bounds('half_t',cell,'Cl_mM')
        yield cell+'_pH_minus_Cl','half_t',min(a)-max(b),max(a)-min(b)
    a,b=bounds('half_t'),bounds('half_t','PV')
    # Seconds after offset would require the original event weights and durations.
    # This counterfactual assumes a single common duration in each group.
    yield 'equal_post_offset_seconds','assumed_PV_over_Py_duration',(min(a)-1)/(max(b)-1),(max(a)-1)/(min(b)-1)
if __name__=='__main__':
    print('contrast','measure','min','max',sep='\t')
    for label,metric,lo,hi in contrasts():print(label,metric,round(lo,4),round(hi,4),sep='\t')
