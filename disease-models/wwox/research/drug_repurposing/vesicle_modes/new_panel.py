"""Generate candidate paths for regulatory, energetic and reference actions, not per-patient data."""
from tools_vt import *
import coding_paths,feature_keys
groups=dict(
    TLDc='MEAK7 TLDC1 TLDC2 TBC1D24 NCOA7 OXR1',
    lysosome='ATP6V1A ATP6V0D1 DMXL1 DMXL2 WDR7 ROGDI MCOLN1 TMEM175 LAMP1 RAB7A MTOR RPTOR RICTOR TFEB TFE3 RHEB',
    ion='CLCN3 CLCN4 SLC9A6 SLC9A9 SLC17A6 SLC17A7 SLC17A8 SLC32A1 SLC6A17 SLC17A5 SLC4A8',
    loader='GAD1 GAD2 SLC6A1 SLC6A11 ABAT ALDH5A1 GPHN ARHGEF9 GLUL GLS GLS2 SLC38A1 SLC38A2 SLC38A3',
    shuttle='SLC16A1 SLC16A3 SLC16A7 BSG EMB ACAT1 ACAT2 OXCT1 BDH1 BDH2 AACS HMGCS2 HMGCL LDHA LDHB MPC1 MPC2 CKB CKMT1A CKMT1B',
    synapse='SYN1 VAMP2 SYN2 SV2A SV2B SV2C SYP STX1A SNAP25 SYT1 SYT2 SYT7 RAB3A RAB11A ARF6 ARF1 PIP5K1C UNC13A SYNJ1',
    anchor='WWOX MAP2 TUBB3 RBFOX3 NEUROD6 DLX1 DLX2 LHX6 NKX2-1 SOX2 SOX11 PVALB CALB1 SST VIP DCX GABRA1 GABRA3 GFAP AQP4 ALDH1L1 MBP OLIG2 PECAM1',
    isoform='SRRM3 SRRM4 RBFOX1 RBFOX2 PTBP1 PTBP2 NOVA1 NOVA2 ELAVL3 ELAVL4 DLG4 NRCAM L1CAM NCAM1 ANK3 BIN1 APBB1 SHANK2 SHANK3 ITSN1 CASK CPEB4')
gene=' '.join(groups.values()).split()
assert len(set(gene))==len(gene)
def build(root,ref,out,stage):
    if stage=='first':
        coding_paths.glist=gene
        coding_paths.write=lambda f,h,r:write('extension_'+f,h,r)
        coding_paths.build(root,ref,out)
    feature_keys.write=lambda f,h,r:write('extension_'+f,h,r)
    feature_keys.build(out)
if __name__=='__main__':build(*map(Path,sys.argv[1:4]),sys.argv[4])
