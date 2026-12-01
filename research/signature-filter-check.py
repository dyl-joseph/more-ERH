"""Exact checks for the manuscript examples in degrees five and seven."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import factorial


def check_polynomial(n):
    # Coefficients in ascending degree for (X^2+16) times the linear factors.
    coefficients = [16, 0, 1]
    centers = [(0, 4), (0, -4)]
    for j in range(1, n - 1):
        root = 4 * j
        shifted = [0] + coefficients
        for i, coefficient in enumerate(coefficients):
            shifted[i] -= root * coefficient
        coefficients = shifted
        centers.append((root, 0))
    coefficients[0] += 2

    assert len(coefficients) == n + 1 and coefficients[-1] == 1
    assert all(a % 2 == 0 for a in coefficients[:-1])
    assert coefficients[0] % 4 == 2

    # On a unit circle around each center the unperturbed product has
    # modulus >= 3^(n-1). Rouché gives one root in each disk; each real
    # center has a conjugation-stable disk and hence a real root.
    for (a, b), (c, d) in combinations(centers, 2):
        assert (a - c) ** 2 + (b - d) ** 2 >= 16
    assert 3 ** (n - 1) > 2
    assert sum(imag == 0 for _, imag in centers) == n - 2
    print(f"n={n}  Eisenstein at 2  polynomial signature=({n-2}, 1)")


def sign(permutation):
    inversions = sum(a > b for a, b in combinations(permutation, 2))
    return (-1) ** inversions


def check_subgroup(n):
    group = list(permutations(range(n)))
    identity = tuple(range(n))
    signs = {g: sign(g) for g in group}
    # J = <(0 1)> x A_{n-2}. Tuples act on the coordinate vectors.
    subgroup = {
        g for g in group if set(g[:2]) == {0, 1} and sign(g[2:]) == 1
    }
    vector_stabilizer = {
        g for g in group if (g[:2] if signs[g] == 1 else g[1::-1]) == (0, 1)
    }
    assert subgroup == vector_stabilizer  # Stabilizer of e_0-e_1 in W.
    assert len(subgroup) == factorial(n - 2)
    index = len(group) // len(subgroup)
    assert index == n * (n - 1)

    fixed_representatives = 0
    for g in group:
        # g^-1 (0 1) g exchanges the two preimages of 0 and 1.
        a, b = g.index(0), g.index(1)
        conjugate = list(identity)
        conjugate[a], conjugate[b] = conjugate[b], conjugate[a]
        fixed_representatives += tuple(conjugate) in subgroup
    assert fixed_representatives == 2 * len(subgroup)

    # W = sign tensor the standard representation.
    character = {
        g: signs[g] * (sum(g[i] == i for i in range(n)) - 1) for g in group
    }
    alternating = [g for g in group if signs[g] == 1]
    assert sum(character[g] for g in subgroup) == len(subgroup)
    assert sum(character[g] for g in alternating) == 0
    assert sum(character[g] ** 2 for g in alternating) == len(alternating)
    print(f"  |J|={len(subgroup)}  index={index}  c-fixed cosets=2")
    print(f"  dim W^J=1  dim W^A_n=0  character norm squared on A_n=1")


def cycle_type(g):
    unused = set(range(len(g)))
    lengths = []
    while unused:
        pos = next(iter(unused))
        length = 0
        while pos in unused:
            unused.remove(pos)
            length += 1
            pos = g[pos]
        lengths.append(length)
    return tuple(sorted(lengths, reverse=True))


def check_s5_identity():
    group = list(permutations(range(5)))
    classes = {g: cycle_type(g) for g in group}
    sizes = Counter(classes.values())
    cyclic = {
        tuple((x + shift) % 3 for x in range(3)) + (3, 4): 1
        for shift in range(3)
    }
    # Each S5 class is inverse-stable, so conjugate character values pair.
    # On A4/V4 the nonidentity cube roots have real part -1/2.
    alternating = {
        g: Fraction(-1, 2) if 3 in classes[g] else 1
        for g in group if g[4] == 4 and sign(g) == 1
    }
    # N(C5) acts on F5 by x -> ax+b. Its quotient by translations is F5*.
    real_part = {1: 1, 2: 0, 4: -1, 3: 0}
    normalizer = {
        tuple((a * x + b) % 5 for x in range(5)): real_part[a]
        for a in range(1, 5) for b in range(5)
    }
    assert (len(cyclic), len(alternating), len(normalizer)) == (3, 12, 20)

    translations = {tuple((x + b) % 5 for x in range(5)): 1 for b in range(5)}
    pair_stabilizer = {g: 1 for g in group if set(g[:2]) == {0, 1}}
    pair_sign = {g: sign(g[:2]) for g in pair_stabilizer}
    subgroup_j = {g: 1 for g in pair_stabilizer if sign(g[2:]) == 1}
    assert (len(translations), len(pair_stabilizer), len(subgroup_j)) == (5, 12, 6)

    def induced(values, kind):
        class_sum = sum(value for h, value in values.items() if classes[h] == kind)
        return Fraction(len(group), sizes[kind] * len(values)) * class_sum

    print("S5 class sums: original, mixed-field, C5, positive C3")
    for kind in sorted(sizes):
        fixed = kind.count(1)  # Ind from the point stabilizer S4.
        parity = (-1) ** (5 - len(kind))
        signed_standard = parity * (fixed - 1)
        lambda_ind = induced(alternating, kind)
        mu_ind = induced(normalizer, kind)
        c3_ind = induced(cyclic, kind)
        original = c3_ind + 1
        mixed = induced(subgroup_j, kind) - induced(pair_stabilizer, kind)
        c5_ind = induced(translations, kind)
        assert original == 2 * signed_standard + 2 * fixed + parity + lambda_ind + 2 * mu_ind, kind
        assert mixed == signed_standard + mu_ind, kind
        assert c5_ind == 1 + parity + lambda_ind + 2 * mu_ind, kind
        assert c3_ind == 2 * signed_standard + 1 + parity + lambda_ind + 2 * induced(pair_sign, kind), kind
        print(f"  {kind}: {original}, {mixed}, {c5_ind}, {c3_ind}")


if __name__ == "__main__":
    for degree in (5, 7):
        check_polynomial(degree)
        check_subgroup(degree)
    check_s5_identity()
