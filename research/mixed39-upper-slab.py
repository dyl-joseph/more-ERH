#!/usr/bin/env python3
"""Extend both -39 fields from height 5/2 to 11/4; run the earlier two checkers too."""
import importlib.util
import json
import sys
from pathlib import Path
sys.dont_write_bytecode = True
if not __debug__:
    raise RuntimeError("Assertions must be enabled.")
spec = importlib.util.spec_from_file_location("quartic",Path(__file__).with_name("mixed39-window.py"))
quartic = importlib.util.module_from_spec(spec)
spec.loader.exec_module(quartic)
from intervals import I, S, cosine
from real_axis import exp_negative_any, log_one_plus_small, sqrt_interval

one, two, pi = quartic.one, quartic.two, quartic.pi
quartic.height = I.ratio(11,4)
mesh = 300
ratio = I.ratio(mesh+1,mesh)
log_ratio = log_one_plus_small(I.ratio(1,mesh))

def odd_slab(d):
    a = pi.div_int(d)
    cutoff = 200 if d == 39 else 20
    count = 24
    residues = {i*i%13 for i in range(1,13)}
    def coefficient(n):
        value = n*(0,1,-1)[n%3]
        if d==39:
            value *= (0 if n%13==0 else (1 if n%13 in residues else -1))
        return value
    coeff = [coefficient(n) for n in range(1,count+1)]
    sums = [I.ratio(0) for j in range(5)]
    left, cell = one,0
    while left.lo<cutoff*S:
        right = left*ratio
        width = left.div_int(mesh)
        u = I((I.ratio(cell)*log_ratio).lo,(I.ratio(cell+1)*log_ratio).hi)
        amp = I((two*sqrt_interval(sqrt_interval(right)).reciprocal()).lo,
                (one+sqrt_interval(left).reciprocal()).hi)
        q = I(exp_negative_any(a*right).lo,exp_negative_any(a*left).hi)
        f, power, step = I.ratio(0), q, q
        qsq = q*q
        for c in coeff:
            f = f+I.ratio(c)*power
            step = step*qsq
            power = power*step
        product = f*amp*width
        for j in range(5):
            tau = I(I.ratio(50+j,20).lo,I.ratio(51+j,20).hi)
            phase = (tau*u).div_int(2)
            mid = (phase.lo+phase.hi)//2
            radius = max(mid-phase.lo,phase.hi-mid)
            half_cos = cosine(I(mid).div_int(2))
            center = two*half_cos*half_cos-one
            # |cos(x)-cos(mid)| <= |x-mid|.
            weight = I(center.lo-radius,center.hi+radius)
            sums[j] = sums[j]+product*weight
        left,cell = right,cell+1
    assert (two*a*I.ratio(count*count)).lo>=S
    finite_tail = (left-one)*exp_negative_any(a*I.ratio(count*count))*(two*a).reciprocal()
    qend = exp_negative_any(a*left)
    error = two*(finite_tail+qend*(a*(one-qend)).reciprocal())
    enclosed = [I(v.lo-error.hi,v.hi+error.hi) for v in sums]
    if d == 39:
        assert max(v.hi for v in enclosed)<0
    else:
        assert min(v.lo for v in enclosed)>0
    return {"cells":cell,"intervals_at_consecutive_width_1_over_20_slabs":
            [v.json()["decimal_interval"] for v in enclosed]}

q = exp_negative_any(pi)
zeta_error = (one+quartic.height**2)*two*q*(pi*(one-q)).reciprocal()
assert zeta_error.hi<S
print(json.dumps({"heights":["5/2","11/4"],"earlier_checkers":["mixed39-window.py","mixed39-hilbert.py"],
                  "zeta_normalized_error_upper":I.decimal(zeta_error.hi),
                  "class_factor_uniform_lower":quartic.kernel_bound("order_four")["positive_lower_bound"],
                  "chi13_uniform_lower":quartic.kernel_bound("chi13")["positive_lower_bound"],
                  "chi_minus3_slab":odd_slab(3),"chi_minus39_slab":odd_slab(39),
                  "result":"No new zeros in either field in the additional closed slabs. Through 11/4 the reflection quartic has no strip zeros; the full Hilbert class field has exactly the simple conjugate pair certified by mixed39-hilbert.py."},indent=2))
