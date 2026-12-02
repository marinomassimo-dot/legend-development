Blind recompute of T (two-arm), null A and W from PRE_REGISTRATION sections 0 and 2 only; script blind.py, outputs out/blind_T.tsv, out/blind_W.tsv.
Run with python3 -I, numpy only. No results/, RESULT.md or overlap.py was opened.
Universe: genes with total count >= 10 over the six libraries (19,694 genes found); U_D = those with a decoder value that is numeric and exactly non-zero.
Percentile: midrank (1-based, ties averaged) over U_D divided by |U_D|.
Choice 1: gene symbols matched exactly as written (no case change); duplicate symbols inside a list were collapsed.
Choice 2: null A pools the up and down genes that are in U_D, permutes labels, keeps arm sizes; 2,000 draws, numpy default_rng(7), one stream continuing across decoders and sets in order hepg2,k562,tahoe,l1000 x S1,S3,S0.
Choice 3: null SD uses ddof=1; two-sided empirical p = (1 + #{|T_null| >= |T_obs|}) / (2000 + 1).
Choice 4: W marker genes not in U_D would be dropped (n_in_UD reported; all 6 were present).
Ambiguity: the sets' up and down lists were assumed disjoint; not checked beyond pooling.
No evaluability threshold (>= 50 per arm) was applied beyond reporting the counts.
