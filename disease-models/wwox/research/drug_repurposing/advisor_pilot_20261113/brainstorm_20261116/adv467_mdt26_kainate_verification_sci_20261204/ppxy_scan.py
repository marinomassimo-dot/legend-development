"""ADV-467: PPxY / LPxY scan of the canonical human sequences named in MDT_26 (public UniProt FASTA).
usage: python3 -I ppxy_scan.py OUTDIR   (fetches 8 public records; sends nothing else)
"""
import sys
import urllib.request
from pathlib import Path

ACC = {"P39086": "GRIK1", "Q13002": "GRIK2", "Q13003": "GRIK3", "Q16099": "GRIK4", "Q16478": "GRIK5",
       "Q8TDF5": "NETO1", "Q8NC67": "NETO2", "O60318": "(control: MCM3AP, not used)"}
out = ["accession\tgene\tlength\tPPxY_positions\tLPxY_positions"]
for acc, gene in ACC.items():
    if acc == "O60318":
        continue
    with urllib.request.urlopen(f"https://rest.uniprot.org/uniprotkb/{acc}.fasta", timeout=30) as r:
        txt = r.read().decode()
    seq = "".join(txt.split("\n")[1:])
    pp = [f"{i+1}:{seq[i:i+4]}" for i in range(len(seq) - 3) if seq[i] == "P" and seq[i+1] == "P" and seq[i+3] == "Y"]
    lp = [f"{i+1}:{seq[i:i+4]}" for i in range(len(seq) - 3) if seq[i] == "L" and seq[i+1] == "P" and seq[i+3] == "Y"]
    out.append(f"{acc}\t{gene}\t{len(seq)}\t{','.join(pp) or '-'}\t{','.join(lp) or '-'}")
Path(sys.argv[1]).mkdir(parents=True, exist_ok=True)
Path(sys.argv[1], "ppxy_scan.tsv").write_text("\n".join(out) + "\n")
print("\n".join(out))
