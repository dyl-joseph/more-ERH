"""Rational certificates for translated exterior probes of the level-23 heat flow."""
from fractions import Fraction as Q
from math import comb, lcm
import sympy as sp

d, b, v = sp.symbols("d b v")
def g(z,D,b):
    n=D+z-b
    return n, n**2+4*D*b
def poly(a):
    return sp.Poly(a,d,b,domain=sp.QQ)
def avg(Y,h):
    # g at (sqrt(d) +/- h)^2. Odd powers cancel.
    if not h:
        n,q=g(Y**2,d,b)
        return poly(n),poly(q)
    a,r=g(Y**2,(v+h)**2,b)
    am,rm=g(Y**2,(v-h)**2,b)
    def even(a):
        p=sp.Poly(a,v,b,domain=sp.QQ)
        assert all(i%2==0 for (i,j),c in p.terms())
        return poly(sum(c*d**(i//2)*b**j for (i,j),c in p.terms()))
    return even(a*rm+am*r),2*even(r*rm)
A,B,C=Q(7,4),Q(7,2),Q(2)
probes=[avg(A,0),avg(B,2),avg(C,2)]
def halve(L):
    levels=[L]
    for i in range(len(L)-1):
        a=levels[-1]
        levels.append([a[j]+a[j+1] for j in range(len(a)-1)])
    n=len(L)-1
    return [[g[0] << (n-i) for i,g in enumerate(levels)],
            [g[-1] << (n-i) for i,g in reversed(list(enumerate(levels)))]]
def positive(M,depth=0):
    if min(map(min,M))>=0:
        return 1
    assert depth<26, (depth,min(map(min,M)))
    if depth%2==0:
        ch=list(zip(*(halve(row) for row in M)))
    else:
        ch=[list(zip(*x)) for x in zip(*(halve(list(row)) for row in zip(*M)))]
    return sum(positive(x,depth+1) for x in ch)
def certify(pol,W):
    p=pol.degree(d);q=pol.degree(b)
    co=[[Q(0) for j in range(q+1)] for i in range(p+1)]
    for (i,j),c in pol.terms():
        val=Q(int(c.p),int(c.q))*W**j/(comb(p,i)*comb(q,j))
        for k in range(j,q+1):
            co[i][k]+=val*comb(k,j)
    den=lcm(*(x.denominator for r in co for x in r))
    return positive([[int(x*den) for x in r] for r in co])
rows=[
    # W, c_1, |c_2|, |c_3|, rounded conservatively from the finite grid search.
    (Q(4,100),Q(271,100),Q(125,100),Q(49,100)),
    (Q(9,100),Q(252,100),Q(116,100),Q(39,100)),
    (Q(14,100),Q(239,100),Q(109,100),Q(33,100)),
    (Q(19,100),Q(223,100),Q(100,100),Q(25,100)),
    (Q(25,100),Q(207,100),Q(91,100),Q(19,100))
]
def prove():
    for W,a,e,f in rows:
        N,D=poly(0),poly(1)
        for c,(n,q) in zip([a,-e,-f],probes):
            N,D=N*q+c*n*D,D*q
        k=0
        for nc,dc in [(1,d+4*b),g(W,d,b)]:
            k+=certify(poly(nc)*D-poly(dc)*N,W)
        print("pair kernel",W,k,flush=True)

def rate(whi,row,L=Q(5969,1000)):
    _,a,e,f=row
    assert a/A-e/B-f/C > 0
    return (a*(L-Q(315,1000))/A-e*(L+Q(83,1000))/B
            -f*(L+Q(287,1000))/C-2*a/(A**2-whi)
            +2*e/(4+B**2+3*whi)+2*f/(4+C**2+3*whi))
def integrate(Q0):
    n=10000
    dw=Q0/n
    total=0;scale=10**15
    for i in range(n):
        lo=dw*i
        hi=lo+dw
        P=max(rate(hi,row) for row in rows if row[0]>=hi)
        assert P>0
        dt=dw/(2+4*lo*P)
        total+=-( -(dt.numerator*scale)//dt.denominator)
    return Q(total,scale)

def log_floor():
    # pi < 22/7 and sqrt(23) > 4.795, from elementary rational bounds.
    floor=Q(5969,1000)
    assert Q(4795,1000)**2 < 23
    partial=term=Q(1)
    for k in range(1,51):
        term*=floor/k
        partial+=term
    upper=partial+term*floor/51/(1-floor/52)
    assert upper<Q(8207,16)*Q(4795,1000)*Q(7,44)
    # log(|sigma+i(t+h)|/t) < .005 for t>=512, |h|<=2, sigma<=4.
    assert (1+Q(2,512))**2+(Q(4,512))**2 < (1+Q(5,1000))**2
if __name__=="__main__":
    log_floor()
    prove()
    bounds=[(Q(1,2),Q(73385,10**6)),(Q(3,8),Q(49162,10**6)),
            (Q(373333,10**6),Q(48841,10**6))]
    for width,upper in bounds:
        bound=integrate(width**2)
        assert bound < upper
        print("width",width,"upper time",bound)
