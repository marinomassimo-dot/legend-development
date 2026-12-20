"""Public GSE95401 workbook replay. Aggregate descriptive contrasts by injury and stage."""
from hashlib import sha256
from math import log2
from pathlib import Path
import re
from statistics import mean
import sys
import xml.etree.ElementTree as ET
from zipfile import ZipFile

GENES = 'Alpl Nt5e Slc52a2 Rfk Flad1 Ckb Slc6a8'.split()
PANELS = {'endothelial': 'Cdh5 Pecam1 Cldn5 Flt1 Kdr Esam Erg Robo4'.split(),
          'venous': 'Nr2f2 Slc38a5'.split()}
MODELS = {'kainate': 'Epilespy', 'EAE': 'EAE', 'stroke': 'Stroke', 'TBI': 'TBI'}
PHASES = ['Acute', 'Subacute', 'Chronic']


def endpoint(file):
    if sha256(file.read_bytes()).hexdigest() != '225967d8ad2ca8de702d5da316ef3ef03ec4b938281f1009c7e3ef071a5e3f40':
        raise ValueError('Unexpected public workbook version')
    wanted = set(GENES).union(*PANELS.values())
    values = {}
    summaries = {}
    with ZipFile(file) as z:
        st = [''.join(t.itertext()) for t in ET.fromstring(z.read('xl/sharedStrings.xml'))]
        with z.open('xl/worksheets/sheet1.xml') as sheet:
            for _, row in ET.iterparse(sheet,events=['end']):
                if not row.tag.endswith('}row'):
                    continue
                try:
                    if row.get('r') == '1':
                        labels = {re.sub('[0-9]+$', '', c.get('r')):st[int(c[0].text)].strip()
                                  for c in row if len(c) and c.get('t')=='s'}
                        continue
                    if not len(row) or row[0].get('t')!='s':
                        continue
                    label = st[int(row[0][0].text)]
                    if label not in wanted:
                        continue
                    if label in values:
                        raise ValueError('Duplicate symbol '+label)
                    summaries[label] = {re.sub('[0-9]+$', '', c.get('r')):float(c[0].text)
                                        for c in row if len(c) and c.get('t') is None}
                    values[label] = {labels[re.sub('[0-9]+$', '', c.get('r'))]:float(c[0].text)
                                     for c in row if len(c) and c.get('t') is None and
                                     re.sub('[0-9]+$', '', c.get('r')) in labels and
                                     re.fullmatch(r'(Epilespy|TBI|EAE|Stroke) (Control[ASC]?|Acute|Subacute|Chronic)[123]',
                                                  labels[re.sub('[0-9]+$', '', c.get('r'))])}
                finally:
                    row.clear()
    if wanted != set(values):
        raise ValueError(sorted(wanted-set(values)))
    return values, summaries


def compare(values, summaries):
    published = {'kainate': 'BF BG BF BH BF BI', 'EAE': 'CD CE CD CF CD CG',
                 'stroke': 'DB DC DB DD DB DE', 'TBI': 'ED EE EF EG EH EI'}
    print('model','phase','ref_n','test_n','gene','ref_mean','test_mean','delta','panel',
          'panel_delta','relative','drop_min','drop_max','lower_than_n','n_markers',sep='\t')
    for model, tag in MODELS.items():
        for phase in PHASES:
            stage_ref = 'Control' + (phase[0] if model=='TBI' else '')
            def cols(stage, n):
                return [tag+' '+stage+str(i+1) for i in range(n)]
            control = cols(stage_ref,2 if stage_ref in ['ControlS','ControlC'] else 3)
            test = cols(phase,3)
            def effect(gene,omit=None):
                def average(keys):
                    return mean(log2(1+values[gene][k]) for k in keys if k!=omit)
                return average(test)-average(control)
            for gene in GENES:
                baseline = mean(values[gene][k] for k in control)
                treated = mean(values[gene][k] for k in test)
                start = 2*PHASES.index(phase)
                for col,obs in zip(published[model].split()[start:start+2],(baseline,treated)):
                    if abs(obs-summaries[gene][col])>1e-5:
                        raise ValueError((gene,col,obs,summaries[gene][col]))
                shift = effect(gene)
                for label,panel in PANELS.items():
                    def marker_delta(omit=None):
                        return mean(effect(g,omit) for g in panel)
                    adjusted = shift-marker_delta()
                    drops = [effect(gene,k)-marker_delta(k) for k in test+control]
                    low = sum(shift<effect(g) for g in panel)
                    print(model,phase,len(control),len(test),gene,f'{baseline:.5f}',f'{treated:.5f}',
                          f'{shift:.5f}',label,f'{marker_delta():.5f}',f'{adjusted:.5f}',
                          f'{min(drops):.5f}',f'{max(drops):.5f}',low,len(panel),sep='\t')


if __name__ == '__main__':
    compare(*endpoint(Path(sys.argv[1])))
