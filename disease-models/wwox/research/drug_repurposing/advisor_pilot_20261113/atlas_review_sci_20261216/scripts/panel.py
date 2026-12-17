# Frozen marker panel (PREDICTION_RULE.md Addendum 2) plus context genes. Class = largest marker UMI sum, >= 3 marker UMIs.
PANEL = {
 "ExN":  ["Slc17a7","Camk2a","Neurod6"],
 "InN":  ["Gad1","Gad2","Slc32a1"],
 "Astro":["Aqp4","Gfap","Slc1a2","Slc1a3","Aldh1l1"],
 "Micro":["Csf1r","Cx3cr1","P2ry12","Tmem119","Hexb"],
 "Oligo":["Mbp","Plp1","Mog","Mobp"],
 "OPC":  ["Pdgfra","Cspg4"],
 "Vasc": ["Cldn5","Pecam1","Vtn"],
}
CONTEXT = ["Slc7a11","Slc1a1","Slc3a2","Wwox","Aif1","Cd68","Trem2","Lcn2","C3","Serpina3n","Hmox1","Gclm","Atf4","Ddit3","Nfe2l2","Apoe","Spp1"]
ALL = sorted({g for v in PANEL.values() for g in v} | set(CONTEXT))
