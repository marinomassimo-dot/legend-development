"""Reproduce the demand contrast for each substrate in PMID 30582748, Table 1."""
from statecell import save,Path,sys
def run(out):
    # Rates per minute per mg protein. H2O2 pmol, respiration nmol. Ratios of published group means.
    data=[("malate_pyruvate",143,55,15.2,140.2),("succinate_glutamate",1748,142,52,242.4),
          ("glycerol3phosphate",1308,124,29.1,82.5),("succinate",1137,134,48.7,186.8)]
    rows=[]
    for fuel,p,q,o,r in data:
        rows.append([fuel,p,q,o,r,q/p,r/o,p/o,q/r,(p/o)/(q/r)])
    save(out/'demand166.tsv','fuel H2O2_no_ADP H2O2_ADP respiration_no_ADP respiration_ADP peroxide_fold respiration_fold pmol_per_nmol_no_ADP pmol_per_nmol_ADP drop_factor',rows)
if __name__=='__main__':run(Path(sys.argv[1]))
