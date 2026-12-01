"""Reproduce the exact counterexample, the sine integral and shifted moment checks.

Run with Python 3.10 or later. The first two tests use only rational arithmetic.
The accompanying note gives the uniform integration error for the moment check.
"""
from decimal import Decimal, getcontext
from fractions import Fraction
from math import factorial

F = Fraction
D = Decimal


def multiply(left, right):
    products = [x * y for x in left for y in right]
    return min(products), max(products)


def subtract(left, right):
    return left[0] - right[1], left[1] - right[0]


PI_TEXT = "3.14159265358979323846264338327950288419716939937510582097494"


def pi_certificate():
    def atan_bounds(reciprocal, terms):
        x = F(1, reciprocal)
        total = sum((-1)**j * x**(2*j+1)/(2*j+1) for j in range(terms))
        next_term = (-1)**terms * x**(2*terms+1)/(2*terms+1)
        return min(total, total+next_term), max(total, total+next_term)
    a, b = atan_bounds(5, 48), atan_bounds(239, 16)
    lo, hi = 16*a[0]-4*b[1], 16*a[1]-4*b[0]
    assert F(PI_TEXT) < lo < hi < F(PI_TEXT) + F(1, 10**59)
    assert 0 < F(710,113) - 2*hi < F(710,113) - 2*lo < F(6, 10**7)


def sextic_discriminant():
    epsilon = F(1, 10**6)
    g = []
    for n in range(4):
        term = F(1)
        partial = term
        for j in range(1, 14):
            for k in range(3):
                term *= F(2*n + 1, 2) + 3*(j - 1) + k
            term *= -epsilon / j
            partial += term
        g.append((partial, partial - term))

    t1 = subtract(multiply(g[1], g[1]), multiply(g[0], g[2]))
    t2 = subtract(multiply(g[2], g[2]), multiply(g[1], g[3]))
    mixed = subtract(multiply(g[1], g[2]), multiply(g[0], g[3]))
    lo, hi = multiply(t1, t2)
    lo, hi = subtract((4*lo, 4*hi), multiply(mixed, mixed))
    bounds = (27*lo*10**30//1, -((-27*hi*10**30)//1))
    assert bounds == (-970113645193806250873, -970113645193806250872)
    print("Sextic discriminant times 10^30, outward endpoints", *bounds)


def sine_integral():
    q = F(45, 34)
    r = F(710, 113)
    a, b, c = F(97,80)*q**2, F(13,125)*q**4, F(17,5000)*q**6
    polynomial = [F(1)]
    term = [F(1)]
    for j in range(1, 21):
        new_term = [F(0)] * (len(term) + 3)
        for degree, value in enumerate(term):
            for k, coefficient in enumerate((-a, -b, -c), 1):
                new_term[degree + k] += value * coefficient / j
        polynomial.extend([F(0)] * (len(new_term) - len(polynomial)))
        for k, value in enumerate(new_term):
            polynomial[k] += value
        term = new_term
    integral = sum(
        v * (-1)**k * r**(2*k+1) / (factorial(2*k+1) * (3+2*j+2*k))
        for j, v in enumerate(polynomial) for k in range(18)
    )
    assert 735454 < integral * 10**9 < 735455
    assert (a + b + c)**21 / factorial(21) < F(1, 10**11)
    assert r**37 / factorial(37) < F(1, 10**11)
    print("Sine integral surrogate times 10^9, floor", int(integral * 10**9))


def moment_check(a, b):
    ctx = getcontext()
    ctx.prec = 60
    ctx.Emin, ctx.Emax = -999999, 999999
    pi = D(PI_TEXT)
    scale = 2 * pi / D(a*b).sqrt()
    weights = []
    squares = []
    for j in range(9*128 + 1):
        u = D(j)/128
        q = (-scale * u.exp()).exp()
        weight = (u/2).exp() * q
        qa, qb = q**a, q**b
        pa, pb = qa, qb
        for _ in range(80):
            weight *= (1-pa) * (1-pb)
            pa *= qa
            pb *= qb
        if j == 0:
            weight /= 2
        weights.append(weight)
        squares.append(u*u)

    sums = []
    for _ in range(303):
        sums.append(sum(weights, D(0)))
        weights = [w*x for w, x in zip(weights, squares)]
    denominator, error = 1 << 50, 112591
    ratios = []
    for j in range(301):
        x = (2*j+1) * sums[j] * sums[j+2] / ((2*j+3) * sums[j+1]**2)
        ratios.append(int((denominator * x).to_integral_value()))
    margins = []
    absolute_margins = []
    for x, y in zip(ratios, ratios[1:]):
        h = denominator
        assert error < min(x, y) <= max(x, y) < h-error
        lower = 4 * (h-x-error) * (h-y-error) * h**2
        upper = (h**2 - (x-error)*(y-error))**2
        assert lower > upper
        absolute_margins.append(10**12 * (lower-upper) // h**4)
        margins.append(1000 * (lower-upper) // (h*(h-x)**3))
    print("Level, shifts, minimum scaled margin, minimizer",
          a*b, len(margins), min(margins), margins.index(min(margins)))
    print("Lower bound times 10^12 and minimizer", min(absolute_margins),
          absolute_margins.index(min(absolute_margins)))


if __name__ == "__main__":
    pi_certificate()
    sextic_discriminant()
    sine_integral()
    for a in (1, 2, 3, 4, 6, 8, 12):
        moment_check(a, 24-a)
