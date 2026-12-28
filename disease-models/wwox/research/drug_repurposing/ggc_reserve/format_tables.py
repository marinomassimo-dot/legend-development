"""Preserve terminal empty fields explicitly for a clean Git whitespace check."""
import csv
from pathlib import Path
for name in 'attenuation background_calls capacity common_drivers gss_comparison labels mouse_access nuclear read_effects'.split():
    f=Path(name+'.tsv')
    source=f.read_text()
    formatted=source.replace('\t\n','\t""\n')
    if formatted!=source:
        def records(t):
            return list(csv.reader(t.splitlines(),delimiter='\t'))
        assert records(source)==records(formatted)
        f.write_text(formatted)
