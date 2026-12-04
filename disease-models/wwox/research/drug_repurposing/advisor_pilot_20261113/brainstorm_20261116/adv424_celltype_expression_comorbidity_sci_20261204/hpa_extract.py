import sys, zipfile, io
# usage: python3 -I hpa_extract.py <dir_with_zips> <out_dir>
d, out = sys.argv[1], sys.argv[2]
G = "ENSG00000186153"
for z in ["rna_single_cell_type.tsv.zip", "rna_single_nuclei_cluster_type.tsv.zip", "rna_brain_region_hpa.tsv.zip"]:
    zf = zipfile.ZipFile(d + "/" + z)
    name = zf.namelist()[0]
    n = 0
    rows = []
    with zf.open(name) as fh:
        for i, line in enumerate(io.TextIOWrapper(fh, encoding="utf-8")):
            if i == 0:
                header = line
                continue
            n += 1
            if line.startswith(G + "\t") or ("\t" + G + "\t") in line[:60]:
                rows.append(line)
    with open(out + "/WWOX_" + name, "w") as o:
        o.write(header)
        o.writelines(rows)
    print(z, name, "total rows", n, "WWOX rows", len(rows))
