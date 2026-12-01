#!/usr/bin/env python3
"""Exact interval certificate of real-axis nonvanishing for 50 class L-factors.

For D=-5879, use all nontrivial characters modulo inversion of its class
group of order 101.  An interval lower bound for the completed L-function
is uniform in the real parameter 0 <= sigma <= 1.  This does not prove RH.

External mathematical input: the class-character theta identification and
Hecke's split Mellin integral, e.g. Duke--Friedlander--Iwaniec, Class group
L-functions, Duke Math. J. 79 (1995), equations (1.5)--(1.8).
All numerical operations in the certificate use integer arithmetic only.
"""
import json, time
from math import isqrt
from pathlib import Path
from arithmetic import powers_of_two_prime
from intervals import (
    I, S, ceildiv, atan_inv, exp_negative, cosine, form_coefficients)


def sqrt_interval(x):
    assert x.lo >= 0
    return I(isqrt(x.lo*S), isqrt(x.hi*S)+1)


def exp_negative_any(x):
    assert x.lo >= 0
    k=0
    while x.hi >= S:
        x=x.div_int(2)
        k+=1
    result=exp_negative(x)
    for _ in range(k): result=result*result
    return result


def log_one_plus_small(x,n=40):
    assert 0 <= x.lo <= x.hi < S
    power=x
    total=I.ratio(0)
    for k in range(1,n+1):
        term=power.div_int(k)
        total=total+term if k%2 else total-term
        power=power*x
    next_term=power.div_int(n+1)
    following=total+next_term if (n+1)%2 else total-next_term
    return I(min(total.lo,following.lo),max(total.hi,following.hi))


def divisor_counts(N):
    ds=[0]*(N+1)
    for d in range(1,N+1):
        for n in range(d,N+1,d): ds[n]+=1
    return ds


def tail_sums(q,N):
    gap=(I.ratio(1)-q).reciprocal()
    first=q**(N+1)
    geometric=first*gap
    weighted=first*(I.ratio(N+1)-I.ratio(N)*q)*gap*gap
    return geometric,weighted


def main():
    started=time.monotonic()
    D,h,N,m,B=-5879,101,256,1000,10**30
    forms,_=powers_of_two_prime(D,h)
    forms=forms[:h]
    pi=I.ratio(16)*atan_inv(5)-I.ratio(4)*atan_inv(239)
    a=I.ratio(2)*pi*sqrt_interval(I.ratio(-D)).reciprocal()
    q0=exp_negative_any(a)
    cos_values=[cosine((I.ratio(2*r)*pi).div_int(h)) for r in range(h//2+1)]
    counts=[form_coefficients(f,N,D) for f in forms]
    assert all(c%2==0 for row in counts for c in row)
    # Store coefficients as lower fixed-point approximations at scale B.
    # Their exact values differ from these approximations by less than 2/B.
    coefficients=[]
    for j in range(1,(h+1)//2):
        row=[I.ratio(0) for _ in range(N+1)]
        for r in range(h):
            k=(j*r)%h
            k=min(k,h-k)
            for n,count in enumerate(counts[r]):
                if count: row[n]=row[n]+I.ratio(count//2)*cos_values[k]
        assert row[1].lo <= S <= row[1].hi
        ir=[]
        for value in row:
            low=value.lo*B//S
            assert value.hi*B <= (low+2)*S
            ir.append(low)
        coefficients.append(ir)
    # |a_j(n)| <= d(n).  This bounds the weighted total variation of the
    # piecewise smooth integrand g_j(t)=min(2 f_j(t)/sqrt(t),(1+1/t)f_j(t)).
    ds=divisor_counts(N)
    variation=I.ratio(0)
    harmonic_sum=I.ratio(0)
    qpower=I.ratio(1)
    ainv=a.reciprocal()
    for n in range(1,N+1):
        qpower=qpower*q0
        variation=variation+I.ratio(2*ds[n])*qpower*(I.ratio(1)+ainv.div_int(n))
        harmonic_sum=harmonic_sum+I.ratio(ds[n])*qpower.div_int(n)
    geometric,weighted=tail_sums(q0,N)
    variation=variation+I.ratio(2)*(weighted+ainv*geometric)
    harmonic_sum=harmonic_sum+geometric
    assert variation.hi < 207*S
    quadrature_error=I(0,ceildiv(variation.hi,2*m))
    # For |Im(s)|<=tau, the positive weight is multiplied by
    # cos(tau*log(t)). Its derivative adds at most 2*tau/a * sum d(n)q0^n/n.
    tau=I.ratio(1,10)
    complex_variation=variation+I.ratio(2)*tau*ainv*harmonic_sum
    complex_quadrature_error=I(0,ceildiv(complex_variation.hi,2*m))
    # min(c1*f,c2*f) is Lipschitz in f with constant <= 2 for t>=1.
    # The integrated omitted Fourier tail is <= 2/a * sum_{n>N}q0^n.
    fourier_error=I.ratio(2)*ainv*geometric
    assert fourier_error.hi < S//10**6
    # Horner arithmetic error at a midpoint: every coefficient has error
    # <2/B, q has error <2/B, each multiply-round contributes <1/B, and
    # sum n|a(n)| <= sum n^2. The deliberately loose bound is uniform.
    horner_error_units=3*(N+1)+2*N*(N+1)*(2*N+1)//6+1
    horner_error_scaled=ceildiv(horner_error_units*S,B)
    left=I.ratio(1)
    ratio=I.ratio(m+1,m)
    midratio=I.ratio(2*m+1,2*m)
    logratio=log_one_plus_small(I.ratio(1,m))
    logmidratio=log_one_plus_small(I.ratio(1,2*m))
    sums=[I.ratio(0) for _ in coefficients]
    complex_sums=[I.ratio(0) for _ in coefficients]
    cells=0
    while left.lo < 100*S:
        midpoint=left*midratio
        width=left.div_int(m)
        q=exp_negative_any(a*midpoint)
        qint=q.lo*B//S
        assert 0 <= qint < B and q.hi*B <= (qint+2)*S
        wpos=I.ratio(2)*sqrt_interval(midpoint).reciprocal()
        wneg=I.ratio(1)+midpoint.reciprocal()
        midlog=I.ratio(cells)*logratio+logmidratio
        cosvalue=cosine(tau*midlog)
        assert cosvalue.lo > 0
        wpos_complex=wpos*cosvalue
        for j,row in enumerate(coefficients):
            value=0
            for c in reversed(row): value=value*qint//B+c
            vlo=value*S//B-horner_error_scaled
            vhi=ceildiv(value*S,B)+horner_error_scaled
            f=I(vlo,vhi)
            gp=wpos*f
            gn=wneg*f
            g=I(min(gp.lo,gn.lo),min(gp.hi,gn.hi))
            sums[j]=sums[j]+g*width
            gpc=wpos_complex*f
            gc=I(min(gpc.lo,gn.lo),min(gpc.hi,gn.hi))
            complex_sums[j]=complex_sums[j]+gc*width
        left=left*ratio
        cells+=1
        if cells%1000==0:
            print(json.dumps({'cells':cells,'elapsed_seconds':round(time.monotonic()-started,1)}),flush=True)
    # At and beyond the endpoint q<1/4, and
    # f_j >= q - sum_{n>=2} n q^n = 2q-q/(1-q)^2 > 0.
    qend=exp_negative_any(a*left)
    assert qend.hi < S//4
    assert (tau*I.ratio(cells)*logratio).hi < pi.lo//2
    complex_tail=(I.ratio(1)+left.reciprocal())*ainv*qend*(I.ratio(1)-qend).reciprocal()
    assert complex_tail.hi < S//250
    certificates=[]
    for j,total in enumerate(sums,1):
        lower=total.lo-quadrature_error.hi-fourier_error.hi
        assert lower > 0
        complex_lower=complex_sums[j-1].lo-complex_quadrature_error.hi-fourier_error.hi-complex_tail.hi
        assert complex_lower > 0
        certificates.append({'character_exponent':j,
            'midpoint_sum':total.json(),
            'completed_L_uniform_lower_bound':I(lower).json(),
            'complex_midpoint_sum':complex_sums[j-1].json(),
            'real_part_completed_L_on_rectangle_lower_bound':I(complex_lower).json()})
    min_entry=min(certificates,key=lambda x:int(x['completed_L_uniform_lower_bound']['lower_numerator']))
    min_complex=min(certificates,key=lambda x:int(x['real_part_completed_L_on_rectangle_lower_bound']['lower_numerator']))
    out={
        'claim':'For every j=1,...,50 and every real sigma in [0,1], the completed class L-function Lambda_j(sigma) is strictly positive.',
        'additional_claim':'For every j=1,...,50, Re Lambda_j(s) is strictly positive on 0<=Re(s)<=1, |Im(s)|<=1/10.',
        'status':'exact outward integer-interval certificate; not RH/ERH and not a Lean formalization',
        'D':D,'class_number':h,'generator_form':[2,1,735],
        'normalization':'Lambda_j(s)=(sqrt(5879)/(2*pi))^s*Gamma(s)*L_k(s,psi_j)',
        'input_source':'Duke, Friedlander, Iwaniec, Class group L-functions, Duke Math. J. 79 (1995), equations (1.5)-(1.8).',
        'coefficient_bound':'|a_j(n)| <= number of integral ideals of norm n <= d(n)',
        'mesh_ratio':'1001/1000','cells':cells,'endpoint':left.json(),
        'fourier_truncation_N':N,'coefficient_and_Horner_scale':str(B),
        'interval_scale':str(S),'pi':pi.json(),'a':a.json(),
        'weighted_total_variation_bound':variation.json(),
        'quadrature_error_upper':quadrature_error.json(),
        'complex_weighted_total_variation_bound':complex_variation.json(),
        'complex_quadrature_error_upper':complex_quadrature_error.json(),
        'absolute_complex_tail_upper':complex_tail.json(),
        'integrated_Fourier_tail_upper':fourier_error.json(),
        'Horner_point_error_upper':I(0,horner_error_scaled).json(),
        'minimum_certificate':min_entry,
        'minimum_complex_certificate':min_complex,
        'certificates':certificates,
        'theory_boundary':'Gauss form reduction/class-group labeling, Hecke theta identification, Mellin integral, and coefficient divisor bound are mathematical inputs. The interval arithmetic and the finite inequalities are checked by this script.',
        'elapsed_seconds':round(time.monotonic()-started,3),
    }
    path=Path(__file__).with_suffix('.json')
    path.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'path':str(path),'cells':cells,'minimum_character':min_entry['character_exponent'],
        'uniform_completed_L_lower':min_entry['completed_L_uniform_lower_bound']['decimal_interval'][0],
        'uniform_real_part_on_rectangle_lower':min_complex['real_part_completed_L_on_rectangle_lower_bound']['decimal_interval'][0],
        'quadrature_error':I.decimal(quadrature_error.hi),
        'complex_quadrature_error':I.decimal(complex_quadrature_error.hi),
        'complex_tail_error':I.decimal(complex_tail.hi),
        'Fourier_error':I.decimal(fourier_error.hi),'elapsed_seconds':out['elapsed_seconds']},indent=2),flush=True)


if __name__=='__main__': main()
