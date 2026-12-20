"""Quality checks only. Read 58 public MTBLS12344 negative-mode mzXML files.

Select a single 20-second interval per formula on pooled QC only. A peak
even if reproducible cannot identify an isomer, cell type or metabolic flux.
"""
from base64 import b64decode
from pathlib import Path
import sys
from hashlib import sha256
import xml.etree.ElementTree as ET
import numpy as np
from ms_support import ATOMS

FORMULAS = {'C3H9O6P': (3, 9, 0, 6, 1), 'C3H7O6P': (3, 7, 0, 6, 1)}
MASSES = [np.dot(ATOMS, f) - 1.007276466621 for f in FORMULAS.values()]


def read(path):
    hits = [[] for _ in MASSES]
    for _, node in ET.iterparse(path):
        if node.tag.rsplit('}', 1)[-1] != 'scan':
            continue
        if node.get('msLevel') == '1':
            assert node.get('polarity') == '-'
            stamp = node.attrib['retentionTime']
            assert stamp.startswith('PT') and stamp.endswith('S')
            time = float(stamp[2:-1])
            block = node.find('{*}peaks')
            assert block.get('byteOrder') == 'network' and block.get('precision') == '64'
            assert block.get('contentType') == 'm/z-int' and block.get('compressionType') == 'none'
            arr = np.frombuffer(b64decode(block.text or ''), dtype='>f8').reshape(-1, 2)
            assert len(arr) == int(node.attrib['peaksCount'])
            mz = arr[:, 0].astype(float)
            assert np.all(np.diff(mz) >= 0)
            for i, mass in enumerate(MASSES):
                a, b = np.searchsorted(mz, [mass*(1-5e-6), mass*(1+5e-6)])
                if b > a:
                    signal = arr[a:b, 1].max()
                    if signal > 0:
                        hits[i].append((time, signal))
        node.clear()
    return hits


def main(folder):
    groups = {'qc': [], 'blank': [], 'other': []}
    files = sorted(folder.glob('*.mzXML'))
    digest = sha256(b''.join(sorted(sha256(path.read_bytes()).digest() for path in files))).hexdigest()
    assert digest == 'c75cdc875591d73058d666452694fa3f8753ec88319599c7f84627b43755e49d'
    for path in files:
        key = 'qc' if path.stem.startswith('pooled_') else (
            'blank' if path.stem.startswith('matrix_blank_') else 'other')
        groups[key].append(read(path))
    assert [len(v) for v in groups.values()] == [12, 6, 40]
    print('formula mz start_s qc_three_of12 study_three_of40 blank_three_of6 qc_cv_pct max_blank_pct_qc best_disjoint_qc_n'.replace(' ', '\t'))
    for i, (name, mass) in enumerate(zip(FORMULAS, MASSES)):
        scans = [h[i] for series in groups.values() for h in series]
        # One point per scan. Use fixed-window summed intensities as a QC proxy for area.
        size = int(max(t for s in scans[:12] for t, _ in s)) + 1
        counts, sums = np.zeros((2, len(scans), size))
        for k, s in enumerate(scans):
            for t, intensity in s:
                interval = slice(max(0, int(np.ceil(t-20))), int(t)+1)
                counts[k, interval] += 1
                sums[k, interval] += intensity
        score = (counts[:12] >= 3).sum(0)
        t = max(range(size), key=lambda x: (score[x], np.median(sums[:12, x])))
        alt = max(v for j, v in enumerate(score) if abs(j-t) > 20)
        qc = sums[:12, t]
        blank = sums[12:18, t]
        print(name, f'{mass:.6f}', t, score[t], sum(counts[18:, t]>=3),
              sum(counts[12:18, t]>=3), f'{100*qc.std(ddof=1)/qc.mean():.2f}',
              f'{100*blank.max()/qc.mean():.2f}', alt, sep='\t')


if __name__ == '__main__':
    main(Path(sys.argv[1]))
