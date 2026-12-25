"""Fetch the extra public features for the post hoc localization check."""
import argparse
import json
from pathlib import Path
from fetch import get

EXTRA = """Mcat Oxsm Mecr Ndufab1 Lias Lipt1 Lipt2 Pdha1 Pdhb Dlat Dld Dlst Pdk1 Pdk2 Pdp1
Nnt Idh2 Glud1 Gpx4 Aifm2 Hk1 Ldha Ldhb Sirt5 Tubb3 Map2 Rbfox3 Slc17a7 Vdac1 Tomm20 Ndufs1
Nmnat1 Nmnat3 Cd38 Slc25a52 Slc25a53 Hint2 Bach1 Parp1 Ogdh Slc25a20 Crat Nadk""".split()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    folder = parser.parse_args().directory
    index = json.loads((folder/"index.json").read_text())
    get(folder, 'predicted_subclass.gz', 'metaFields/predicted_subclass.bin.gz')
    for name in EXTRA:
        if name in index:
            get(folder, name + ".bin", "exprMatrix.bin", index[name])


if __name__ == "__main__":
    main()
