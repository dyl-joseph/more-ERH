"""Check the cyclotomic-twist witnesses using exact character arithmetic."""
import itertools
from collections import Counter

S3 = tuple(itertools.permutations(range(3)))
unit = S3[0]
transposition = (1, 0, 2)
mult = { (a,b): tuple(a[b[i]] for i in range(3)) for a in S3 for b in S3 }
trace = { a: sum(i == a[i] for i in range(3)) - 1 for a in S3 }

for m in range(2, 6):
    n = 2**m
    G = frozenset(itertools.product(S3, range(n)))
    one = (unit, 0)
    c = (transposition, n//2)
    def mul(a, b):
        return mult[a[0], b[0]], (a[1]+b[1]) % n
    def generated(gens):
        subgroup = {one}
        pending = [one]
        while pending:
            a = pending.pop()
            for b in gens:
                ab = mul(a, b)
                if ab not in subgroup:
                    subgroup.add(ab)
                    pending.append(ab)
        return frozenset(subgroup)
    subs = {frozenset([one]): ()}
    todo = list(subs)
    while todo:
        H = todo.pop()
        for g in G-H:
            gens = subs[H]+(g,)
            J = generated(gens)
            if J not in subs:
                subs[J] = gens
                todo.append(J)

    def invariants(H):
        # Reduce the character sum modulo Φ_(2^m)(X)=X^(2^(m−1))+1.
        half = n//2
        reduced = Counter()
        for perm, a in H:
            for power in (a,-a%n):
                reduced[power%half] += trace[perm] * (1 if power<half else -1)
        assert all(reduced[i] == 0 for i in range(1,half))
        assert reduced[0] >= 0 and reduced[0]%len(H) == 0
        return reduced[0]//len(H)
    real_detector_degrees = set()
    all_detector_degrees = set()
    for H in subs:
        if invariants(H):
            degree = len(G)//len(H)
            all_detector_degrees.add(degree)
            involutions = sum(perm in S3 and trace[perm] == 0 and a == n//2 for perm,a in H)
            r1 = (2*n*involutions)//len(H)
            if r1:
                assert r1 == n
                real_detector_degrees.add(degree)
    assert all_detector_degrees == {3*n, 6*n}
    assert real_detector_degrees == {3*n}
    assert invariants(frozenset([one,c])) == 2
    print(f"m={m}: {len(subs)} subgroups; detecting degrees {sorted(all_detector_degrees)}, real detector signature {(n,n)}")
