"""Exact checks for the A5 odd-degree transfer obstruction."""
import itertools
import warnings

import sympy as s
from sympy.utilities.exceptions import SymPyDeprecationWarning

def mul(a, b):
    return tuple(a[b[i]] for i in range(5))

def group(*gens):
    reached = {one}
    todo = [one]
    while todo:
        g = todo.pop()
        for h in gens:
            gh = mul(g, h)
            if gh not in reached:
                reached.add(gh)
                todo.append(gh)
    return frozenset(reached)

one = tuple(range(5))
G = frozenset(p for p in itertools.permutations(one)
              if sum(p[i] > p[j] for i in one for j in range(i + 1, 5)) % 2 == 0)
assert len(G) == 60
subs = {frozenset([one]): ()}
todo = list(subs)
while todo:
    H = todo.pop()
    for g in G - H:
        gens = subs[H] + (g,)
        Q = group(*gens)
        if Q not in subs:
            subs[Q] = gens
            todo.append(Q)
c = (1, 0, 3, 2, 4)
C = sum(mul(g, c) == mul(c, g) for g in G)
assert C == 4
S = frozenset(g for g in G if mul(c, g) == mul(g, c))
assert len(S) == 4 and all(mul(g, g) == one for g in S)
assert {len(H) for H in subs if 60 // len(H) % 2} == {4, 12, 60}
assert not any(len(H) in (15, 30) for H in subs)

# No 5-cycle classes enter these subgroup averages.
values = {1: (1, 3, 3, 4, 5), 2: (1, -1, -1, 0, 1), 3: (1, 0, 0, 1, -1)}
def order(g):
    k, h = 1, g
    while h != one:
        k, h = k + 1, mul(h, g)
    return k
def check_subgroup(H, signature, perm):
    d = 60 // len(H)
    real = C * sum(order(g) == 2 for g in H) // len(H)
    coeff = tuple(sum(values[order(g)][i] for g in H) // len(H) for i in range(5))
    assert (real, (d-real)//2) == signature and coeff == perm
    return coeff
p5 = check_subgroup(frozenset(g for g in G if g[4] == 4), (1, 2), (1, 0, 0, 1, 0))
p15 = check_subgroup(S, (3, 6), (1, 0, 0, 1, 2))
p30 = check_subgroup(frozenset([one, c]), (2, 14), (1, 1, 1, 2, 3))
p10 = check_subgroup(group((1, 2, 0, 3, 4), (1, 0, 2, 4, 3)), (2, 4), (1, 0, 0, 1, 1))
assert tuple(p30[i] - p15[i] - p10[i] + (i == 0) for i in one) == (0, 1, 1, 0, 0)
assert tuple(p30[i] - p15[i] for i in one) == (0, 1, 1, 1, 1)

x = s.symbols("x")
f = x**5 + 3*x**3 - 6*x**2 + 2*x - 1
assert s.discriminant(f, x) == 653**2
assert s.count_roots(f, -s.oo, s.oo) == 1
with warnings.catch_warnings():
    warnings.simplefilter("ignore", SymPyDeprecationWarning)
    assert s.Poly(f, x, modulus=2).is_irreducible
    assert sorted((s.degree(g), e) for g, e in s.factor_list(f, modulus=5)[1]) == [
        (1, 1), (1, 1), (3, 1)]
print(f"Verified all {len(subs)} subgroups, four signatures and decompositions, and A5 polynomial.")
