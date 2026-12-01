#!/usr/bin/env python3
"""Exact positivity certificate on Re(s) in [0,1], |Im(s)| <= 1/5.

Splits |Re(s)-1/2| and |Im(s)| into four bins each; all 16 boxes and
50 class characters are covered by interval lower quadrature bounds.
No floating point is used in the certificate. This is not global RH.
"""
import json,time
from pathlib import Path
from arithmetic import powers_of_two_prime
from intervals import I,S,ceildiv,atan_inv,cosine,form_coefficients
from real_axis import (
    sqrt_interval,exp_negative_any,log_one_plus_small,divisor_counts,tail_sums)


def main():
    started=time.monotonic()
    D,h,N,m,B=-5879,101,256,2000,10**30
    forms,_=powers_of_two_prime(D,h)
    forms=forms[:h]
    pi=I.ratio(16)*atan_inv(5)-I.ratio(4)*atan_inv(239)
    a=I.ratio(2)*pi*sqrt_interval(I.ratio(-D)).reciprocal()
    q0=exp_negative_any(a)
    cos_values=[cosine((I.ratio(2*r)*pi).div_int(h)) for r in range(h//2+1)]
    counts=[form_coefficients(f,N,D) for f in forms]
    assert all(c%2==0 for row in counts for c in row)
    coefficients=[]
    for j in range(1,(h+1)//2):
        row=[I.ratio(0) for _ in range(N+1)]
        for r in range(h):
            k=(j*r)%h;k=min(k,h-k)
            for n,count in enumerate(counts[r]):
                if count:row[n]=row[n]+I.ratio(count//2)*cos_values[k]
        assert row[1].lo<=S<=row[1].hi
        ir=[]
        for value in row:
            low=value.lo*B//S
            assert value.hi*B <= (low+2)*S
            ir.append(low)
        coefficients.append(ir)
    ds=divisor_counts(N)
    variation=I.ratio(0);harmonic=I.ratio(0);power=I.ratio(1)
    ainv=a.reciprocal()
    for n in range(1,N+1):
        power=power*q0
        variation=variation+I.ratio(2*ds[n])*power*(I.ratio(1)+ainv.div_int(n))
        harmonic=harmonic+I.ratio(ds[n])*power.div_int(n)
    geometric,weighted=tail_sums(q0,N)
    variation=variation+I.ratio(2)*(weighted+ainv*geometric)
    harmonic=harmonic+geometric
    tau=I.ratio(1,5)
    variation=variation+I.ratio(2)*tau*ainv*harmonic
    assert variation.hi < 233*S
    quadrature_error=I(0,ceildiv(variation.hi,2*m))
    fourier_error=I.ratio(2)*ainv*geometric
    horner_error_units=3*(N+1)+2*N*(N+1)*(2*N+1)//6+1
    horner_error_scaled=ceildiv(horner_error_units*S,B)
    logratio=log_one_plus_small(I.ratio(1,m))
    logmidratio=log_one_plus_small(I.ratio(1,2*m))
    ratio=I.ratio(m+1,m);midratio=I.ratio(2*m+1,2*m)
    boxes=[(i,j) for i in range(4) for j in range(4)]
    sums=[[I.ratio(0) for box in boxes] for row in coefficients]
    left=I.ratio(1);cells=0
    while left.lo < 100*S:
        midpoint=left*midratio;width=left.div_int(m)
        q=exp_negative_any(a*midpoint)
        qint=q.lo*B//S
        assert 0<=qint<B and q.hi*B <= (qint+2)*S
        midlog=I.ratio(cells)*logratio+logmidratio
        base=I.ratio(2)*sqrt_interval(midpoint).reciprocal()
        coshs=[]
        for i in range(5):
            ex=exp_negative_any((I.ratio(i)*midlog).div_int(8))
            coshs.append((ex+ex.reciprocal()).div_int(2))
        coses=[cosine((I.ratio(j)*midlog).div_int(20)) for j in range(5)]
        assert min(c.lo for c in coses)>0
        positive_weights=[base*coshs[i]*coses[j+1] for i,j in boxes]
        negative_weights=[base*coshs[i+1]*coses[j] for i,j in boxes]
        for j,row in enumerate(coefficients):
            value=0
            for c in reversed(row):value=value*qint//B+c
            f=I(value*S//B-horner_error_scaled,
                ceildiv(value*S,B)+horner_error_scaled)
            fw=f*width
            if f.lo>=0:
                for k,wp in enumerate(positive_weights):sums[j][k]=sums[j][k]+wp*fw
            elif f.hi<=0:
                for k,wn in enumerate(negative_weights):sums[j][k]=sums[j][k]+wn*fw
            else:
                for k,(wp,wn) in enumerate(zip(positive_weights,negative_weights)):
                    ppart,npart=wp*fw,wn*fw
                    sums[j][k]=sums[j][k]+I(min(ppart.lo,npart.lo),min(ppart.hi,npart.hi))
        left=left*ratio;cells+=1
        if cells%2000==0:print(json.dumps({'cells':cells,'elapsed_seconds':round(time.monotonic()-started,1)}),flush=True)
    assert (tau*I.ratio(cells)*logratio).hi < pi.lo//2
    qend=exp_negative_any(a*left)
    tail=(I.ratio(1)+left.reciprocal())*ainv*qend*(I.ratio(1)-qend).reciprocal()
    total_error=quadrature_error+fourier_error+tail
    bounds=[]
    minimum=None
    for j,row in enumerate(sums,1):
        jb=[]
        for k,total in enumerate(row):
            lower=total.lo-total_error.hi
            assert lower>574*S//10000
            jb.append(str(lower))
            if minimum is None or lower<minimum['lower']:
                minimum={'lower':lower,'character':j,'box':k,'midpoint_sum':total.json()}
        bounds.append({'character_exponent':j,'lower_numerators':jb})
    out={
        'claim':'For all j=1,...,50 and all s with 0<=Re(s)<=1 and |Im(s)|<=1/5, Re Lambda_j(s)>0.',
        'status':'exact integer-interval certificate plus stated analytic error bounds; not global RH and not Lean formalization',
        'D':D,'class_number':h,'generator_form':[2,1,735],
        'normalization':'Lambda_j(s)=(sqrt(5879)/(2*pi))^s*Gamma(s)*L_k(s,psi_j)',
        'source':'Duke--Friedlander--Iwaniec, Class group L-functions, Duke Math. J.79(1995), equations1.5-1.8.',
        'mesh_ratio':'2001/2000','cells':cells,'endpoint':left.json(),
        'fourier_truncation_N':N,'Horner_scale':str(B),'interval_scale':str(S),
        'boxes':[{'abs_sigma_minus_half_interval':[f'{i}/8',f'{i+1}/8'],
                  'abs_imag_interval':[f'{j}/20',f'{j+1}/20']} for i,j in boxes],
        'weighted_total_variation_bound':variation.json(),
        'quadrature_error_upper':quadrature_error.json(),
        'Fourier_error_upper':fourier_error.json(),
        'complex_tail_upper':tail.json(),
        'minimum':{'character_exponent':minimum['character'],'box_index':minimum['box'],
            'lower_bound':I(minimum['lower']).json(),'midpoint_sum':minimum['midpoint_sum']},
        'all_box_certificates':bounds,
        'theory_boundary':'Class group/form identification and the Hecke theta/Mellin formula are literature inputs; all finite inequalities and rounding enclosures are integer checks.',
        'elapsed_seconds':round(time.monotonic()-started,3),
    }
    path=Path(__file__).with_suffix('.json')
    path.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'path':str(path),'cells':cells,'minimum_character':minimum['character'],
        'minimum_box':minimum['box'],'uniform_lower':I.decimal(minimum['lower']),
        'quadrature_error':I.decimal(quadrature_error.hi),'tail_error':I.decimal(tail.hi),
        'elapsed_seconds':out['elapsed_seconds']},indent=2),flush=True)


if __name__=='__main__':main()
