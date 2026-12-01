from collections import Counter
from itertools import chain, combinations


def multiply(a, b):
    return tuple(a[x] for x in b)


def perm(n, transpositions):
    p = list(range(n))
    for a, b in transpositions:
        p[a], p[b] = p[b], p[a]
    return tuple(p)


def structure(p):
    unseen = set(range(len(p)))
    result = Counter()
    while unseen:
        j = i = min(unseen)
        length = 0
        while j in unseen:
            unseen.remove(j)
            j = p[j]
            length += 1
        assert j == i
        result[length] += 1
    return result


def inv_pairs(start, stop):
    return list(zip(range(start, stop, 2), range(start + 1, stop, 2)))


pairings = (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2)))
even_cases, odd_cases, cycle_cases = 0, 0, 0
for n in range(2, 17):
    identity = tuple(range(n))
    for k in range(1, n // 2 + 1):
        target = Counter({2: k, 1: n - 2 * k})
        if k % 2 == 0:
            a, b, d = (perm(n, ((i + x, i + y) for i in range(0, 2*k, 4)
                                for x, y in pairing)) for pairing in pairings)
            assert len({a, b, d}) == 3
            assert all(structure(x) == target and multiply(x, x) == identity for x in (a, b, d))
            assert multiply(a, b) == multiply(b, a) == d
            even_cases += 1
        elif k >= 3:
            rest = inv_pairs(4, 2*k)
            a, b = (perm(n, chain(rest, pairing)) for pairing in pairings[1:])
            assert structure(a) == structure(b) == target
            assert multiply(a, b) == multiply(b, a) == perm(n, pairings[0])
            for signs in range(1 << k):
                if signs.bit_count() % 2 != 1:
                    continue
                if all(((signs >> i) ^ (signs >> j)) & 1 == 0
                       for i, j in combinations(range(k), 2)):
                    assert signs == (1 << k) - 1
            odd_cases += 1
    for m in range(2, n + 1):
        a = tuple((1-x) % m if x < m else x for x in range(n))
        b = tuple(-x % m if x < m else x for x in range(n))
        g = tuple((x+1) % m if x < m else x for x in range(n))
        assert multiply(a, a) == multiply(b, b) == identity
        assert multiply(a, b) == g
        assert (structure(a)[2] + structure(b)[2]) % 2 == (m-1) % 2
        cycle_cases += 1
print(f"Passed through n=16: {even_cases} even types, {odd_cases} odd types with k >= 3, {cycle_cases} cycle decompositions.")
