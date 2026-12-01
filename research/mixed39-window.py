#!/usr/bin/env python3
"""Rigorous real-part test for the -39 reflection quartic, using scaled integers.

Run with python -B mixed39-window.py at the workspace root.  The code reads
the archived arithmetic helpers, writes no files, and prints the certificate.
The inverse class character contributes the same L function.  For the order
four character on Cl(-39) the two order-four classes cancel, so the theta
kernel coefficients are half the difference of the principal and order-two
form representation counts.  The quadratic factor is the character mod 13.
"""
import json
import sys
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent / "erh-global-review" /
                       "erh-large-fields-progress" / "manuscript-additions" /
                       "certificates"))
from arithmetic import powers_of_two_prime, reduced_forms
from intervals import I, S, atan_inv, cosine, form_coefficients
from real_axis import exp_negative_any, log_one_plus_small, sqrt_interval, tail_sums

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")
one = I.ratio(1)
two = I.ratio(2)
pi = I.ratio(16)*atan_inv(5) - I.ratio(4)*atan_inv(239)
height = I.ratio(5, 2)
mesh = 200
ratio = I.ratio(mesh+1, mesh)
log_ratio = log_one_plus_small(I.ratio(1, mesh))

def kernel_bound(family):
    if family == "order_four":
        forms, _ = powers_of_two_prime(-39, 4)
        assert len(reduced_forms(-39)) == 4 and forms[0] == forms[4]
        assert len(set(map(tuple, forms[:4]))) == 4
        a = two*pi*sqrt_interval(I.ratio(39)).reciprocal()
        cutoff, count = 16, 40
        multiplicities = [form_coefficients(forms[i], count, -39) for i in (0,2)]
        assert all(not (v % 2) for row in multiplicities for v in row)
        coefficients = [(v-w)//2 for v,w in zip(*multiplicities)][1:]
    else:
        a = pi.div_int(13)
        cutoff, count = 112, 18
        squares = {k*k % 13 for k in range(1, 13)}
        coefficients = [(0 if n % 13 == 0 else (1 if n%13 in squares else -1))
                        for n in range(1, count+1)]

    subtotal = I.ratio(0)
    left, cell = one, 0
    while left.lo < cutoff*S:
        right = left*ratio
        width = left.div_int(mesh)
        # This box contains q=exp(-at) throughout the true geometric cell.
        q = I(exp_negative_any(a*right).lo, exp_negative_any(a*left).hi)
        if family == "order_four":
            theta = I.ratio(0)
            for coefficient in reversed(coefficients):
                theta = I.ratio(coefficient)+q*theta
            theta = q*theta
            amplitude = I((two*sqrt_interval(right).reciprocal()).lo,
                          (one+left.reciprocal()).hi)
            phase_bound = height*I.ratio(cell+1)*log_ratio
        else:
            theta, monomial, step = I.ratio(0), q, q
            q_square = q*q
            for coefficient in coefficients:
                theta = theta+I.ratio(coefficient)*monomial
                step = step*q_square
                monomial = monomial*step
            # 2 t^-3/4 <= t^(sigma/2-1)+t^((1-sigma)/2-1)
            #             <= t^-1/2+t^-1 for 0 <= sigma <= 1.
            fourth_root = sqrt_interval(sqrt_interval(right))
            amplitude = I((two*(fourth_root**3).reciprocal()).lo,
                          (sqrt_interval(left).reciprocal()+left.reciprocal()).hi)
            phase_bound = (height*I.ratio(cell+1)*log_ratio).div_int(2)
        # cos(tau log(t)) (or half that phase for the Dirichlet factor).
        # Use a point evaluation on the right boundary to retain tight bounds.
        min_cos = -S if phase_bound.hi >= pi.lo else cosine(I(phase_bound.hi)).lo
        subtotal = subtotal + width*theta*amplitude*I(min_cos, S)
        left, cell = right, cell+1

    if family == "order_four":
        # |a_n| <= d(n) <= n, with q <= exp(-a) throughout the integration.
        _, omitted = tail_sums(exp_negative_any(a), count)
    else:
        # Sum_{n>N} exp(-an^2) <= integral_N^infty t exp(-at^2) dt.
        assert (a*I.ratio(2*count*count)).lo >= S
        omitted = exp_negative_any(a*I.ratio(count*count))*(two*a).reciprocal()
    finite_error = two*(left-one)*omitted
    # Both absolute kernels at t>=U are <= sum_{n>=1} n exp(-a n t).
    q_end = exp_negative_any(a*left)
    tail_error = two*q_end*(a*(one-q_end)).reciprocal()
    lower = subtotal.lo-finite_error.hi-tail_error.hi
    assert lower > 0
    return {"positive_lower_bound": I.decimal(lower), "cells": cell,
            "tail_upper": I.decimal(tail_error.hi), "series_tail_upper": I.decimal(finite_error.hi),
            "coefficients_used": coefficients}

def main():
    # pi^-s/2 Gamma(s/2) zeta(s) = 1/[s(s-1)] + integral_1^infty
    # sum_{n>=1} exp(-pi n^2 t) (t^(s/2-1)+t^((1-s)/2-1)) dt.
    # Multiplying the integral by |s(s-1)| costs at most 1+height^2.
    q = exp_negative_any(pi)
    zeta_error = (one+height*height)*two*q*(pi*(one-q)).reciprocal()
    assert zeta_error.hi < S
    print(json.dumps({"D": -39, "field": "complex-conjugation-fixed subfield of Hilbert class field",
                      "signature": [2, 1], "height": "5/2", "real_strip": [0, 1],
                      "result": "No zeros of the reflection quartic zeta in the open critical strip up to this height.",
                      "class_factor": kernel_bound("order_four"),
                      "quadratic_base": kernel_bound("chi13"),
                      "zeta_normalized_error_upper": I.decimal(zeta_error.hi)}, indent=2))

if __name__ == "__main__":
    main()
