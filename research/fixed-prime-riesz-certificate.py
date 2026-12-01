"""Rational bounds for the three Poisson norms and optional finite Riesz sign test.
No nonstandard dependencies. The logs in the continuum-bound check are enclosed
by rational series; the optional finite test uses conservative Decimal rounding.
"""
import math, sys
from fractions import Fraction as F
from functools import lru_cache
from decimal import Decimal, localcontext, ROUND_CEILING

def primes(n):
    marks = bytearray(b'\1') * (n+1)
    marks[:2] = b'\0\0'
    for p in range(2, math.isqrt(n)+1):
        if marks[p]: marks[p*p::p] = bytes(1+(n-p*p)//p)
    return [j for j in range(2,n+1) if marks[j]]

# ln(x) monotone; x>=1.  Binary range reduction then atanh power series.
@lru_cache(None)
def unit_log(x):
    u=(x-1)/(x+1); n=16
    lo=2*sum(u**(2*j+1)/(2*j+1) for j in range(n))
    return lo,lo+2*u**(2*n+1)/((2*n+1)*(1-u*u))
@lru_cache(None)
def logs(x):
    x=F(x); assert x>=1
    b=max(0,x.numerator.bit_length()-x.denominator.bit_length())
    if 2**b>x: b-=1
    x/=2**b
    l,h=unit_log(x); l2,h2=unit_log(F(2))
    return l+b*l2,h+b*h2
def psiup(x):
    return logs(x+256)[1]-sum(1/(x+k) for k in range(256))
# Reduction mod x^3-x-1, coefficient vectors low to high.
def m3(a,b,p):
    aa,bb,cc=a; x,y,z=b
    w=bb*z+cc*y; v=cc*z
    return ((aa*x+w)%p,(aa*y+bb*x+w+v)%p,(aa*z+bb*y+cc*x+v)%p)
def disc23roots(p):
    if p==23:return None
    if p==2:return 0
    if pow(-23%p,(p-1)//2,p)==p-1:return 1
    a=(1,0,0); b=(0,1,0); n=p
    while n:
        if n&1:a=m3(a,b,p)
        b=m3(b,b,p); n//=2
    return 3 if a==(0,1,0) else 0
def pure(p):
    return 1 if p%3==2 else (3 if pow(2,(p-1)//3,p)==1 else 0)
def types(r):
    return {3:[1,1,1],1:[1,2],0:[3]}[r]
def loc(p,K):
    if K==0:
        if p in (2,3): return [] # lower bound, ramified Euler factors omitted
        f=math.lcm({1:2,3:1,0:3}[pure(p)],1 if p%4==1 else 2)
        return [f]*(12//f)
    if K==1:return [1] if p in (2,3) else types(pure(p))
    return [] if p==23 else types(disc23roots(p))
def upper8(x):
    v=x<<256
    for _ in range(3):v=math.isqrt(v)
    return F(v+1,2**32)

for K,(D,r1,r2,limit) in enumerate([(313456656384,0,6,500),(108,1,1,200),(23,1,1,200)]):
    a=F(7,8); s=F(11,8); pi0=F(314159,100000)
    # psi(x)<log(x) by Jensen on Gamma(x,1).
    b= logs(D)[1]/2+r1*(psiup(s/2)-logs(pi0)[0])/2+r2*(psiup(s)-logs(2*pi0)[0])+1/s+1/(s-1)
    # Round each prime lower bound down to 1e-8 to avoid large denominator.
    L=0
    for p in primes(limit):
        for f in loc(p,K):
            term=f*logs(p)[0]/(upper8(p**(11*f))-1)
            L+=int(term*10**8)
    B=a*(b-F(L,10**8)); lim=[3.96,.89,.69][K]
    print("K",K,"unramified/allowed Euler lower",L/1e8,
          "Poisson a*S upper",math.ceil(B*10**8)/1e8)
    assert B<F(str(lim))
# Optional finite certificate for every positive integer n<=N using
# exact integer sums and one upwards-rounded log per prime.
if len(sys.argv)>1:
    N=int(sys.argv[1]); counts=[[0]*(N+1) for k in range(3)]
    Q=10**12
    with localcontext() as c:
        c.prec=50
        for p in primes(N):
            L=int((Decimal(p).ln().next_plus()*Q).to_integral_value(rounding=ROUND_CEILING))
            if p>3:
                r=pure(p);counts[0][p]=12*L if r==3 and p%4==1 else 0
                counts[1][p]=r*L
            r=disc23roots(p); counts[2][p]=(r or 0)*L
    for K, coeff in enumerate(counts):
        A=0; S=0; worst=(0,1)
        for n in range(1,N+1):
            S+=A; A+=coeff[n]
            assert 2*S<Q*n*n, (K,n)
            if S*worst[1]>worst[0]*n*n:worst=(S,n*n)
        print('positive integer Riesz checks:',K,N,'max S/(n²/2) <=', math.ceil(2*10**9*worst[0]/(Q*worst[1]))/10**9)
