#!/usr/bin/env python3
"""Exact finite certificate for the odd quadratic theta kernel at D=-5879.

The resulting analytic estimates prove theta positivity for all t>0,
real-axis nonvanishing of L(s,chi_-5879), and positive real part of its
completion on 0<=Re(s)<=1, |Im(s)|<=1/10.  This is not RH.
"""
import json
from pathlib import Path
from arithmetic import prime_trial
from intervals import I,S,atan_inv
from real_axis import exp_negative_any


def main():
    p,N,T=5879,200,2**16
    assert prime_trial(p) and p%4==3
    partial=0
    values=[]
    for n in range(1,N+1):
        symbol=pow(n,(p-1)//2,p)
        assert symbol in [1,p-1]
        chi=1 if symbol==1 else -1
        partial+=n*chi
        assert partial>=1
        values.append({'n':n,'chi':chi,'weighted_partial_sum':partial})
    pi=I.ratio(16)*atan_inv(5)-I.ratio(4)*atan_inv(239)
    a=pi.div_int(p)
    assert (I.ratio(2*N*N)*a).lo>S
    delta=exp_negative_any(I.ratio(N*N-1)*a)*(I.ratio(2)*a).reciprocal()
    assert delta.hi<S//10**6
    theta_head=exp_negative_any(I.ratio(2)*a)*(I.ratio(1)-delta)
    assert theta_head.lo>S//2
    qT=exp_negative_any(I.ratio(T)*a)
    tail=I.ratio(2)*a.reciprocal()*qT*(I.ratio(1)-qT).reciprocal()
    assert tail.hi<S//8
    # |Im(s)|/2*log(T) <= (1/20)*16*log(2) < 4/5.
    # cos(z)>=1-z^2/2>=17/25>1/2 on this interval.
    # On [1,2], the Mellin weight is >=2*t^(-1/4)>1.
    rectangle_lower=theta_head.div_int(2)-tail
    assert rectangle_lower.lo>49*S//100
    # Also |Im(s)|<=1/5: log(2)<3/4 gives phase<6/5 on[1,2^16],
    # and cos(z)>=1-z^2/2>7/25>1/4. The same head/tail bound works.
    larger_rectangle_lower=theta_head.div_int(4)-tail
    assert larger_rectangle_lower.lo>24*S//100
    out={
        'claim':'Theta(t)>0 for all t>0, and Re Lambda_chi(s)>49/100 on 0<=Re(s)<=1, |Im(s)|<=1/10.',
        'additional_claim':'Re Lambda_chi(s)>24/100 on 0<=Re(s)<=1, |Im(s)|<=1/5.',
        'status':'exact integer certificate plus the stated theta/Mellin estimates; not RH and not Lean formalization',
        'p':p,'D':-p,'N':N,'T':T,
        'theta_definition':'Theta(t)=sum_{n>=1} n*chi(n)*exp(-pi*n^2*t/5879)',
        'chi_definition':'chi(n) is the Legendre symbol (n/5879), equal to the Kronecker character chi_-5879',
        'completion':'Lambda_chi(s)=(5879/pi)^((s+1)/2)*Gamma((s+1)/2)*L(s,chi)',
        'theta_transform':'Theta(1/t)=t^(3/2)*Theta(t)',
        'split_Mellin':'Lambda_chi(s)=integral_1^infinity Theta(t)*(t^((s-1)/2)+t^(-s/2))dt',
        'prefix_weighted_sums_minimum':min(v['weighted_partial_sum'] for v in values),
        'prefix_certificate':values,
        'theta_tail_ratio_upper':delta.json(),
        'theta_on_1_to_2_lower':theta_head.json(),
        'complex_tail_upper':tail.json(),
        'real_part_completed_L_on_rectangle_lower':rectangle_lower.json(),
        'real_part_completed_L_on_larger_rectangle_lower':larger_rectangle_lower.json(),
        'theory_source':'J. Shurman, Continuations and functional equations, sections7-12; https://people.reed.edu/~jerry/311/feqn.pdf. See also NIST DLMF25.15.',
        'theory_boundary':'Quadratic reciprocity, the Dirichlet theta transformation with root number+1, and its Mellin identification are mathematical inputs; finite Legendre/prefix/interval computations are checked here.',
    }
    path=Path(__file__).with_suffix('.json')
    path.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'path':str(path),'min_prefix':out['prefix_weighted_sums_minimum'],
        'delta_upper':I.decimal(delta.hi),'theta_head_lower':I.decimal(theta_head.lo),
        'complex_tail_upper':I.decimal(tail.hi),
        'rectangle_lower':I.decimal(rectangle_lower.lo),
        'larger_rectangle_lower':I.decimal(larger_rectangle_lower.lo)},indent=2))


if __name__=='__main__':main()
