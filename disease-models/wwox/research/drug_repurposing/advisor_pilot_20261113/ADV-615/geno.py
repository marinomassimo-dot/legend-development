import analyse as A
A.init('.')
ref, ins = "GCTGCGCTACGC", "GCTGCGCTTACGC"
for run in ["SRR12453542","SRR12453540","SRR12453541","SRR12453543","SRR12453544","SRR12453545"]:
    seqs = open(f'out/{run}.reads').read().split()
    c = {"ref": 0, "insT": 0, "left_flank_only_other": 0}
    for s in seqs:
        for r in (s, A.rc(s)):
            if ref in r: c["ref"] += 1; break
            if ins in r: c["insT"] += 1; break
    # unexplained upstream parts entering exon 4
    a = A.EXONS[3][0]; key = A.GEN.s[a:a+16]; ex = []
    for s in seqs:
        for r in (s, A.rc(s)):
            p = r.find(key)
            if p >= 12:
                prev = A.GEN.s[A.EXONS[2][1]-p:A.EXONS[2][1]]
                intron = A.GEN.s[a-p:a]
                mm1 = sum(x != y for x, y in zip(r[:p], prev[-p:]))
                mm2 = sum(x != y for x, y in zip(r[:p], intron))
                if mm1 > 3 and mm2 > 3: ex.append((p, r[:p]))
    print(run, c, len(ex))
    for e in ex[:5]: print('   ', e)
