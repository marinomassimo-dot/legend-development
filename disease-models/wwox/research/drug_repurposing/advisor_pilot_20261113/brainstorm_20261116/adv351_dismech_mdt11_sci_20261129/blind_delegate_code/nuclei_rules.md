# Nuclei class-assignment rule (written BEFORE any genotype count was looked at)

Data: GSE158684 ctrl pool (3182 nuclei) and ko pool (2920 nuclei). One pool per genotype; nuclei are not replicates.

Normalisation: per nucleus, counts / total UMI * 1e4, then log1p ("lognorm").

Step 1, major classes (blind to genotype; both pools clustered together):
- features: top 2000 highly variable genes (variance of lognorm among genes with detection in >= 1% nuclei, binned by mean, z-scored dispersion), EXCLUDING the 19 sterol genes
  and Cntn1 so that class labels cannot depend on the quantities tested later.
- PCA (20 PCs on scaled, clipped features) -> k-means, k = 30, k-means++ start, best of 10 restarts (fixed seed).
- Each cluster gets, for each class, score = mean over that class's markers of (cluster mean lognorm of gene / max over clusters of that gene's cluster mean).
  Cluster class = class with highest score; if the best score < 0.30 the cluster is "unassigned".
  Panels: ExN Slc17a7 Slc17a6 Neurod6 Neurod2 Satb2 Camk2a Prox1 ; InN Gad1 Gad2 Slc32a1 ;
  Astro Aqp4 Aldh1l1 Gja1 Slc1a2 Slc1a3 Agt ; OLlineage Sox10 Olig1 Olig2 Plp1 ;
  Micro Csf1r Cx3cr1 P2ry12 C1qa C1qb Ctss ; Vasc Cldn5 Flt1 Pecam1 Pdgfrb Rgs5 .
- Because Plp1/Olig2 are broadly low-level in other classes, OLlineage is required to beat the next class by the same scoring (argmax), no special treatment.

Step 2, oligodendrocyte lineage split: nuclei of OLlineage clusters are re-clustered alone (own HVGs, 10 PCs, k-means k = 8, 10 restarts); each sub-cluster is assigned by argmax of
  OPC (Pdgfra Cspg4 Pcdh15 Vcan) vs COP/NFOL = "committed/newly formed" (Bcas1 Enpp6 Gpr17 Tcf7l2 Itpr2) vs MOL = "mature" (Mog Mobp Opalin Mag Mal Cldn11)
  with the same scaled-cluster-mean score (scaling by max over the OL sub-clusters).

Secondary rule (sensitivity), per nucleus without clustering: class score = mean lognorm of panel markers in that nucleus
  (OL split by the same three panels among nuclei whose OLlineage score is highest); nucleus assigned to argmax if best > 0, else unassigned.

Counts and percentages are reported per pool afterwards. Nothing about genotype is used in either rule.
