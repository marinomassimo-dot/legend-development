"""Public mouse symbols. Annotation and availability are checked separately."""
panels=dict(
  sv='Syp Sv2a Vamp2 Syn1',
  v1='Atp6v1a Atp6v1b2 Atp6v1c1 Atp6v1d Atp6v1e1 Atp6v1f Atp6v1g2 Atp6v1h',
  v0='Atp6v0a1 Atp6v0b Atp6v0c Atp6v0d1 Atp6v0e',
  gly='Gapdh Pgk1 Pkm',
  ox='Atp5a1 Atp5b Ndufs1 Sdha',
  ck='Ckb Ckmt1', endo='Dnm1 Synj1 Sh3gl2', release='Syt2 Cplx1 Unc13a Cacna1a',
  gad='Gad1 Gad2', excit='Slc17a7 Slc17a6', neuron='Rbfox3 Map2 Tubb3')
extras='Slc32a1 Slc6a1 Wwox Pvalb Tac1 Sst Reln Gabra1 Gphn Kcnc1 Kcnc2 Slc12a5 Atp6v1g1 Clcn3 Slc17a5 Slc6a17 Slc38a1 Slc38a2 Gls Glul Atp6ap1 Atp6ap2 Nmnat2 Sarm1 Slc6a8 Scn1a Atp1a3 Tomm20'.split()
genes=sorted(set(' '.join(panels.values()).split()+extras))
