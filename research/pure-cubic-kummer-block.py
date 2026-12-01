"""Exact coefficient checks for the Eisenstein Vaughan block, away from 2 and 3.
An ideal is represented by a sorted tuple of (rational prime, orientation).
The value 0 denotes a degree-two inert prime, and +/-1 are conjugate primes.
"""
from collections import Counter, defaultdict
from itertools import chain
from math import exp, fsum, gcd, isqrt, log, prod


def primes(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[:2] = bytes(2)
    for i in range(2, isqrt(limit) + 1):
        if flags[i]:
            flags[i*i::i] = bytes((limit-i*i)//i + 1)
    return [i for i in range(2, limit+1) if flags[i]]


def norm(factor):
    p, direction = factor
    return p if direction else p*p


def ideals(limit):
    result = [(1, ())]
    for p in primes(limit):
        if p in (2, 3):
            continue
        factors = [(p, 1), (p, -1)] if p % 3 == 1 else [(p, 0)]
        for factor in factors:
            n = norm(factor)
            if n > limit:
                continue
            old = tuple(result)
            power, norm_power = (), 1
            while norm_power*n <= limit:
                power += (factor,)
                norm_power *= n
                result.extend((v*norm_power, fs+power) for v, fs in old if v*norm_power <= limit)
    return sorted(result)


def fingerprint(fs):
    exponents = Counter()
    for p, direction in fs:
        exponents[p] += direction
    return tuple(sorted((p, k % 3) for p, k in exponents.items() if k % 3))


def audit(x, u, h):
    assert u**3 > h
    universe = ideals(h//u)
    prime_powers = [(n, fs) for n, fs in universe if n > u and len(set(fs)) == 1]
    divisors = [(n, fs, (-1)**len(fs)) for n, fs in universe
                if n > u and len(fs) == len(set(fs))]
    cofactors = [(n, fs) for n, fs in universe if n*u*u < h]
    actual, expected = Counter(), Counter()
    # A key includes the underlying rational prime so that the log weight
    # is preserved without floating-point arithmetic.
    forced = set()
    for n, fs in prime_powers:
        p, direction = fs[0]
        if direction and len(fs) == 1 and n*n <= h:
            expected[n*n, p] -= 1
        for d, ds, mu in divisors:
            if n*d > h:
                break
            for k, ks in cofactors:
                product_norm = n*d*k
                if product_norm > h:
                    break
                all_factors = tuple(chain(fs, ds, ks))
                if fingerprint(all_factors):
                    continue
                if direction and len(fs) == 1:
                    assert (p, -direction) in ds
                    actual[product_norm, p] += mu
                else:
                    local = dict(fingerprint(fs+ks))
                    prescribed = {(r, -1 if b == 1 else 1) for r, b in local.items()}
                    assert prescribed <= set(ds)
                    rational_part = [f for f in ds if f not in prescribed]
                    assert all((r, -sign) in rational_part for r, sign in rational_part)
                    forced.add((fs, ks, tuple(sorted(prescribed))))
    assert +actual == +expected and +(-actual) == +(-expected)
    main = fsum(c*log(p)*exp(-v/x) for (v,p),c in expected.items())
    return len(expected), len(forced), main


def squarefree_average(x=500, u=13, h=1700, low=10000, high=20000):
    # Complex conjugation pairs every tuple, so only real parts are needed.
    # The sum itself is numerical; the structural audit above is exact.
    terms = defaultdict(float)
    universe = ideals(h//u)
    for m, ms in universe:
        if m <= u or len(set(ms)) != 1:
            continue
        for d, ds in universe:
            if m*d > h:
                break
            if d <= u or len(set(ds)) != len(ds):
                continue
            for k, ks in universe:
                v = m*d*k
                if v > h:
                    break
                fs = ms + ds + ks
                support = tuple(sorted({p for p, _ in fs}))
                terms[fingerprint(fs), support] += (-1)**len(ds) * log(norm(ms[0])) * exp(-v/x)
    limit = fsum(c*prod(p/(p+1) for p in support) for (signature,support),c in terms.items()
                 if not signature)
    primes_in_block = {p for _, support in terms for p in support}
    exponent = {}
    for p in primes_in_block:
        if p % 3 == 1:
            cube_roots = sorted({pow(a, (p-1)//3, p) for a in range(1,p)})
            table = {root: j for j, root in enumerate(cube_roots)}
            exponent[p] = [0] + [table[pow(a,(p-1)//3,p)] for a in range(1,p)]
    small_primes = primes(isqrt(high))
    family = [a for a in range(low+1,high+1) if gcd(a,6)==1 and
              all(a%(p*p) for p in small_primes)]
    value = 0.0
    for (signature,support), coeff in terms.items():
        total = 0
        for a in family:
            if any(a % p == 0 for p in support):
                continue
            power = sum(k*exponent[p][(2*a)%p] for p,k in signature)
            total += 2 if power % 3 == 0 else -1
        value += coeff*total/(2*len(family))
    return len(family), value, limit


if __name__ == "__main__":
    for pars in [(500, 13, 1700), (10000, 65, 180000)]:
        print(pars, audit(*pars))
    print("squarefree family", squarefree_average())
