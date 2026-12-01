#!/usr/bin/env python3
"""Exact outward integer-interval certificate: one negative theta kernel.

No floating point, interval-library trust, or numerical root finding is used.
All endpoints are integers divided by 10**80, with every arithmetic operation
rounded outward. Machin's formula and alternating series enclose pi, exp, cos.
The omitted Fourier tail is bounded using |a(n)| <= d(n) <= n.

This proves a theta-kernel sign, NOT an L-function zero or a failure of ERH.
"""
from math import isqrt
from pathlib import Path
import json
from arithmetic import powers_of_two_prime

S = 10**80


def ceildiv(a,b):
    assert b > 0
    return -((-a)//b)


class I:
    def __init__(self,lo,hi=None):
        self.lo, self.hi = lo, lo if hi is None else hi
        assert self.lo <= self.hi
    @staticmethod
    def ratio(n,d=1):
        assert d > 0
        return I(n*S//d, ceildiv(n*S,d))
    def __add__(self,other):
        return I(self.lo+other.lo,self.hi+other.hi)
    def __neg__(self):
        return I(-self.hi,-self.lo)
    def __sub__(self,other):
        return self+-other
    def __mul__(self,other):
        vals=[a*b for a in [self.lo,self.hi] for b in [other.lo,other.hi]]
        return I(min(vals)//S,ceildiv(max(vals),S))
    def div_int(self,d):
        assert d > 0
        return I(self.lo//d,ceildiv(self.hi,d))
    def reciprocal(self):
        assert self.lo > 0
        return I(S*S//self.hi,ceildiv(S*S,self.lo))
    def __pow__(self,n):
        assert n >= 0
        out=I.ratio(1)
        for _ in range(n):out=out*self
        return out
    def json(self):
        return {"lower_numerator":str(self.lo),"upper_numerator":str(self.hi),
                "denominator":str(S),"decimal_interval":[self.decimal(self.lo),self.decimal(self.hi)]}
    @staticmethod
    def decimal(n):
        sign='-' if n<0 else ''
        s=str(abs(n)).zfill(81)
        return sign+s[:-80]+'.'+s[-80:]


def hull(a,b):return I(min(a.lo,b.lo),max(a.hi,b.hi))


def atan_inv(d,n=100):
    total=I.ratio(0)
    for k in range(n):
        term=I.ratio(1,(2*k+1)*d**(2*k+1))
        total=total+term if k%2==0 else total-term
    next_term=I.ratio(1,(2*n+1)*d**(2*n+1))
    next_sum=total+next_term if n%2==0 else total-next_term
    return hull(total,next_sum)


def exp_negative(x,n=60):
    assert 0 <= x.lo and x.hi < S
    term=I.ratio(1); total=term
    for k in range(1,n):
        term=(term*x).div_int(k)
        total=total+term if k%2==0 else total-term
    term=(term*x).div_int(n)
    return hull(total,total+term if n%2==0 else total-term)


def cosine(x,n=60):
    # |x| <= pi < 4: from k >= 2, term magnitudes strictly decrease.
    assert max(abs(x.lo),abs(x.hi)) < 4*S
    x2=x*x; term=I.ratio(1); total=term
    for k in range(1,n):
        term=(term*x2).div_int((2*k-1)*(2*k))
        total=total+term if k%2==0 else total-term
    term=(term*x2).div_int((2*n-1)*(2*n))
    return hull(total,total+term if n%2==0 else total-term)


def form_coefficients(form,N,D):
    a,b,c=form
    coeff=[0]*(N+1)
    vmax=isqrt(4*a*N//(-D))
    for v in range(-vmax,vmax+1):
        B=isqrt(4*a*N-(-D)*v*v)
        for u in range(ceildiv(-B-b*v,2*a),(B-b*v)//(2*a)+1):
            n=a*u*u+b*u*v+c*v*v
            assert 0<=n<=N
            if n:coeff[n]+=1
    return coeff


def main():
    D,h,j,N=-5879,101,11,512
    forms,_=powers_of_two_prime(D,h)
    forms=forms[:h]
    pi=I.ratio(16)*atan_inv(5)-I.ratio(4)*atan_inv(239)
    assert 3*S < pi.lo <= pi.hi < 4*S
    q=exp_negative((I.ratio(2)*pi).div_int(75))
    coefficients=[I.ratio(0) for _ in range(N+1)]
    for r,form in enumerate(forms):
        m=(j*r)%h
        if m>h//2:m-=h
        cs=cosine((I.ratio(2*abs(m))*pi).div_int(h))
        counts=form_coefficients(form,N,D)
        for n,count in enumerate(counts):
            if count:coefficients[n]=coefficients[n]+I.ratio(count,2)*cs
    assert coefficients[1].lo <= S <= coefficients[1].hi
    partial=I.ratio(0); power=I.ratio(1)
    for n in range(1,N+1):
        power=power*q
        partial=partial+coefficients[n]*power
    one_minus_q=I.ratio(1)-q
    tail=(q**(N+1))*(I.ratio(N+1)-I.ratio(N)*q)*(one_minus_q*one_minus_q).reciprocal()
    full=I(partial.lo-tail.hi,partial.hi+tail.hi)
    assert full.hi < -3*S
    out={
        "claim":"f_psi11(i/75) < -3, where psi11 maps the class of (2,1,735) to exp(22*pi*i/101)",
        "status":"exact outward integer-interval certificate for a theta value only; no RH/ERH statement",
        "D":D,"h":h,"character_exponent":j,"y":"1/75","N":N,
        "interval_scale":str(S),"pi":pi.json(),"q":q.json(),
        "partial_theta_sum":partial.json(),"absolute_tail_upper":I(0,tail.hi).json(),
        "full_theta_value":full.json(),
        "tail_justification":"|a(n)| <= number of integral ideals of norm n <= d(n) <= n",
        "theory_boundary":"Class-character theta-series identification and Gauss reduction theorem are mathematical inputs, not formalized here.",
    }
    path=Path(__file__).with_suffix('.json')
    path.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({"path":str(path),"full_interval":full.json()["decimal_interval"],
                      "tail_upper":I.decimal(tail.hi)},indent=2))


if __name__=='__main__':main()
