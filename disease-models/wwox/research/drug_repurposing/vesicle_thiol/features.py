"""Public mouse contrasts. Freeze small route definitions, keep missing Gpx4 explicit."""
paths={
 'A':'Atp6v1a','V0':'Atp6v0a1 Atp6v0c Atp6v0d1','V1partners':'Atp6v1b2 Atp6v1c1 Atp6v1d Atp6v1e1 Atp6v1f Atp6v1h',
 'assembly':'Dmxl2 Rogdi Wdr7', 'retrieval':'Dnm1 Ap2m1 Cltc', 'uncoat':'Synj1 Dnajc6 Hspa8',
 'vesicle':'Syp Sv2a Vamp2 Syn1', 'inhibition':'Gad1 Gad2 Slc32a1','uptake':'Slc6a1','input':'Slc1a1 Slc7a11',
 'synthesis':'Gclc Gclm Gss','recycle':'Gsr','peroxidase':'Gpx1 Gpx4','glutaredoxin':'Glrx Glrx2',
 'thioredoxin':'Txn1 Txnrd1','cytPrdx':'Prdx1 Prdx2','oxPPP':'G6pdx Pgd','dismutation':'Sod1 Sod2',
 'mito':'Slc25a39 Nnt Prdx3','control':'Ndufs1 Sdha','glycolysis':'Aldoa Pgk1 Pkm',
 'ion':'Atp1a3 Clcn3 Clcn4','fuel':'Hk1 Mpc1 Ckb Ckmt1','pv':'Pvalb Kcnc1 Kcnc2 Syt2','neuron':'Rbfox3 Snap25 Tubb3',
 'glia':'Gfap Glul Slc1a2 Aqp4','other':'Srxn1 Park7 Cat Txnip Gsto1 Gstp1 Nqo1 Glrx3 Glrx5 Wwox Sst Syt1 Stxbp1 Slc17a7 Slc38a1 Slc6a8 Slc6a11'}
pan={k:v.split() for k,v in paths.items()}
glist=sorted(set(' '.join(paths.values()).split()))
