#!/usr/bin/env python3
"""Two odd Dirichlet factors completing the mixed39-window.py certificate.

All integrals use outward rational interval sums.  The classical odd-character
split theta integral has integrand 2 F(t) t^(-1/4) cosh((delta+i*tau)u/2),
with u=log(t), delta=Re(s)-1/2 and F=sum n chi(n) exp(-pi n^2 t / conductor).
"""
from pathlib import Path
import json
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent / "erh-global-review" /
                       "erh-large-fields-progress" / "manuscript-additions" /
                       "certificates"))
from intervals import I, S, atan_inv, cosine
from real_axis import exp_negative_any, log_one_plus_small, sqrt_interval

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")
one, two = I.ratio(1), I.ratio(2)
pi = I.ratio(16)*atan_inv(5)-I.ratio(4)*atan_inv(239)
assert pi.lo > 3*S
height = I.ratio(5,2)
mesh = 500
ratio = I.ratio(mesh+1,mesh)
log_ratio = log_one_plus_small(I.ratio(1,mesh))

def cos_value(x):
    half = cosine(x.div_int(2))
    return two*half*half-one

def chi(d,n):
    if n%3 == 0:
        return 0
    value = 1 if n%3 == 1 else -1
    if d == 39:
        if n%13 == 0:
            return 0
        value *= 1 if n%13 in (1,3,4,9,10,12) else -1
    return value

def verify(d):
    a = pi.div_int(d)
    count, cutoff = 24, (200 if d == 39 else 20)
    coefficients = [n*chi(d,n) for n in range(1,count+1)]
    assert cos_value(I.ratio(4)).hi < -S//2
    sums = {k:I.ratio(0) for k in ("axis","rectangle","quotient","at_2.1","at_2.2")}
    left, cell = one, 0
    while left.lo < cutoff*S:
        right = left*ratio
        width = left.div_int(mesh)
        u = I((I.ratio(cell)*log_ratio).lo,(I.ratio(cell+1)*log_ratio).hi)
        fourth_root = sqrt_interval(sqrt_interval(right))
        amplitude = I((two*fourth_root.reciprocal()).lo,
                      (one+sqrt_interval(left).reciprocal()).hi)
        q = I(exp_negative_any(a*right).lo,exp_negative_any(a*left).hi)
        theta, monomial, step = I.ratio(0), q, q
        q_sq = q*q
        for c in coefficients:
            theta = theta+I.ratio(c)*monomial
            step = step*q_sq
            monomial = monomial*step
        factor = width*theta
        if d == 3:
            phase = (height*u).div_int(2)
            min_cos = -S if phase.hi>=pi.lo else cos_value(I(phase.hi)).lo
            sums["rectangle"] = sums["rectangle"] + factor*amplitude*I(min_cos,S)
        else:
            sums["axis"] = sums["axis"] + factor*amplitude
            for label,tau in (("at_2.1", I.ratio(21,10)),("at_2.2",I.ratio(11,5))):
                weight = two*(I(fourth_root.reciprocal().lo,
                                 sqrt_interval(sqrt_interval(left)).reciprocal().hi))
                sums[label] = sums[label] + factor*weight*cos_value((tau*u).div_int(2))
            # Im(Lambda)/(delta*tau) has weight
            # t^-1/4 u^2 sinhc(delta*u/2) sinc(tau*u/2) / 2.
            # Its positive first part has upper bound u(1 - t^-1/2).
            prefactor = I((fourth_root.reciprocal()*u*u).div_int(2).lo,
                          (u*(one-sqrt_interval(right).reciprocal())).hi)
            phase_hi = I((height*u).div_int(2).hi)
            # sinc decreases on [0,4]: its derivative numerator x cos x - sin x
            # is negative up to pi, and cos x <= cos 4 < -1/2 on [pi,4].
            # Beyond 4 use |sin x|/x <= 1/4; sinc(4) >= -1/4.
            low = (-S//4 if phase_hi.hi>=4*S
                   else (cosine(pi.div_int(2)-phase_hi)*phase_hi.reciprocal()).lo)
            sums["quotient"] = sums["quotient"] + factor*prefactor*I(low,S)
        left,cell = right,cell+1
    log_end = I.ratio(cell)*log_ratio
    q_end = exp_negative_any(a*left)
    geom = q_end*(one-q_end).reciprocal()
    # For all t>=1 the truncated absolute tail is bounded by
    # integral_N^infty v exp(-a v^2) dv.
    assert (two*a*I.ratio(count*count)).lo >= S
    omitted = exp_negative_any(a*I.ratio(count*count))*(two*a).reciprocal()
    finite_error = (left-one)*omitted
    # For t>=U, |F(t)| <= sum n exp(-a n t); the real weights are <= 2.
    # The absolute quotient weight is <= log t. Use log(t)<=log(U)+(t-U)/U.
    inv_a = a.reciprocal()
    scalar_err = two*(finite_error+inv_a*geom)
    quotient_err = log_end*finite_error+geom*(log_end*inv_a+inv_a*inv_a*left.reciprocal())
    def enclosure(label,err):
        z = sums[label]
        return I(z.lo-err.hi,z.hi+err.hi)
    if d == 3:
        result = enclosure("rectangle",scalar_err)
        assert result.lo > 0
        return {"cells":cell,"uniform_real_part_lower": I.decimal(result.lo)}
    axis = enclosure("axis",scalar_err)
    quot = enclosure("quotient",quotient_err)
    pos = enclosure("at_2.1",scalar_err)
    neg = enclosure("at_2.2",scalar_err)
    assert axis.lo>0 and quot.lo>0 and pos.lo>0 and neg.hi<0
    return {"cells":cell,"uniform_axis_lower":I.decimal(axis.lo),
            "uniform_imaginary_quotient_lower":I.decimal(quot.lo),
            "critical_value_at_2.1":pos.json()["decimal_interval"],
            "critical_value_at_2.2":neg.json()["decimal_interval"]}

print(json.dumps({"D":-39,"field":"Hilbert class field of Q(sqrt(-39))","height":"5/2",
                  "previous_factor_verifier":"mixed39-window.py",
                  "chi_minus_3":verify(3),"chi_minus_39":verify(39),
                  "count":"One simple zero at positive height in (2.1,2.2), and its conjugate. No others in the open strip through 5/2."}, indent=2))
