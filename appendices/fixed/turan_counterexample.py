from fractions import Fraction as Q
from math import factorial, prod

DELTA = Q(1, 10**6)

def moment(n, terms):
    p = Q(2*n+1, 2)
    return sum((-DELTA)**k * prod(p+i for i in range(3*k)) / factorial(k)
               for k in range(terms+1))

def add(x, y):
    return x[0]+y[0], x[1]+y[1]

def scale(x, a):
    ys = a*x[0], a*x[1]
    return min(ys), max(ys)

def multiply(*intervals):
    x = Q(1), Q(1)
    for y in intervals:
        ys = tuple(a*b for a in x for b in y)
        x = min(ys), max(ys)
    return x

# Taylor remainder for e^(-z), z>=0, is positive after odd orders
# and negative after even orders. Gaussian integration turns each
# normalized moment into an interval with rational endpoints.
d,c,b,a = [scale((moment(n, 7), moment(n, 8)), m)
           for n,m in enumerate((1,3,3,1))]
disc = (0,0)
for coeff, factors in [(1, (b,b,c,c)), (-4, (a,c,c,c)),
                       (-4, (b,b,b,d)), (-27, (a,a,d,d)),
                       (18, (a,b,c,d))]:
    disc = add(disc, scale(multiply(*factors), coeff))
assert Q(-971, 10**12) < disc[0] <= disc[1] < Q(-970, 10**12)
print("Verified cubic discriminant in (-971, -970) * 10^-12.")
