"""Exact rational checks for the exterior-line estimate in level23-exterior-small.md."""
from fractions import Fraction as Q
from math import isqrt

M = 65536
S = 10**12

def ceil_div(a, b):
    return -(-a // b)

def scaled_log_unit(n, d):
    # 1 <= n/d <= 2, so u <= 1/3 in the artanh series.
    u = ceil_div(S * (n-d), n+d)
    power = u
    total = 0
    for j in range(16):
        total += ceil_div(2*power, 2*j+1)
        power = ceil_div(power*u*u, S*S)
    assert 2*9*S < 8*33*3**33
    return total + 1

log2 = scaled_log_unit(2, 1)
def scaled_log(n):
    k = n.bit_length()-1
    return k*log2 + scaled_log_unit(n, 1 << k)

def pentagonal(m):
    vals = []
    j = 0
    while j*(3*j-1)//2 <= m:
        vals.append((j*(3*j-1)//2, (-1)**j))
        if j and j*(3*j+1)//2 <= m:
            vals.append((j*(3*j+1)//2, (-1)**j))
        j += 1
    return vals

coeffs = [0]*(M+1)
for i, u in pentagonal(M-1):
    for j, v in pentagonal((M-1)//23):
        n = 1+i+23*j
        if n <= M:
            coeffs[n] += u*v
s0 = s1 = 0
for n in range(2, M+1):
    g = abs(coeffs[n])
    if g:
        w = ceil_div(g*S*S, n*n*isqrt(n*S*S))
        s0 += w
        s1 += ceil_div(w*scaled_log(n), S)
assert Q(s0,S) < Q(264,1000) and Q(s1,S) < Q(244,1000)

def divisor_tail(r, j):
    # r int or half-int here, M=2^16.
    u = r-1
    L = Q(111,10)
    m_power = 65536 if r==2 else 256
    pol = (1+L)/u + 1/u**2 if j==0 else (L+L**2)/u + (1+2*L)/u**2+2/u**3
    return r*pol/m_power

t20,t21,t15,t151 = [divisor_tail(r,j) for r,j in [(Q(2),0),(Q(2),1),(Q(3,2),0),(Q(3,2),1)]]
E = Q(1362,1000)
J = Q(1009,1000)
K = Q(76,10000)
pneg = Q(137,100000)
jneg = Q(1005,1000)
assert K > J*(Q(11,7) + Q(621,400)/(1-Q(1,980)) + Q(501,1000))/490
tr0 = E*(J*t20 + pneg*jneg*t15)
tr1 = E*(J*t21 + pneg*jneg*t151)
trpsi = E*(K*t20 + pneg*jneg*Q(26,10)/490*t15)
central0,central1 = Q(1,10000), Q(8,10000)
model_neg = Q(6,1000000)
den_error = E*(J-1)+J*Q(s0,S)+tr0+central0+model_neg+Q(1,10**8)
num_error = K*(E+Q(s0,S))+J*Q(s1,S)+tr1+trpsi+central1+Q(1,10**8)
assert den_error < Q(28,100)
assert num_error/(1-den_error) < Q(38,100)
print("sparse S0 upper",s0,"/",S)
print("sparse S1 upper",s1,"/",S)
print("certified denominator loss <",ceil_div(10**6*den_error.numerator,den_error.denominator),"/ 10^6")
err = num_error / (1-den_error)
print("certified derivative error <",ceil_div(10**6*err.numerator,err.denominator),"/ 10^6")


# Further abscissae. All nonintegral powers below are bounded by integer roots.
from math import factorial
def exp_neg_upper(x):
    return 1/sum((x**j/Q(factorial(j)) for j in range(60)), Q(0))

def sparse_sums(sigma):
    k = int(8*sigma)
    assert Q(k,8)==sigma
    u0 = u1 = 0
    for n in range(2,M+1):
        g = abs(coeffs[n])
        if g:
            root = isqrt(isqrt(isqrt(n**k*S**8)))
            w = ceil_div(g*S*S,root)
            u0 += w
            u1 += ceil_div(w*scaled_log(n),S)
    return Q(u0,S),Q(u1,S)

def tail_at(r,j):
    u=r-1
    n=int(16*u)
    assert n==16*u
    L=Q(111,10)
    pol=(1+L)/u+1/u**2 if j==0 else (L+L**2)/u+(1+2*L)/u**2+2/u**3
    return r*pol/2**n

assert 1+sparse_sums(Q(3,2))[0]+tail_at(Q(3,2),0)<Q(205,100)
def line_bounds(sigma):
    u=min(sigma-Q(3,2), Q(1))
    b=Q(59,10)
    jj=int(8*u)
    assert jj==8*u
    # h>=0, followed by bins [−j/8,−(j−1)/8].
    ds=[E*J*tail_at(sigma,j) for j in range(2)]
    dpsi=E*K*tail_at(sigma,0)
    for j in range(1,jj+1):
        p=exp_neg_upper(2*b*(j-1)/8)/2
        for k in range(2):
            ds[k]+=E*jneg*p*tail_at(sigma-Q(j,8),k)
        dpsi+=E*jneg*p*Q(26,4900)*tail_at(sigma-Q(j,8),0)
    neg_tangent=E*exp_neg_upper(2*u*b)/2
    if sigma<Q(5,2):
        cb=Q(22,10)*Q(229,1000)**int(4*u)
        if 4*u != int(4*u):
            cb=Q(22,10)*Q(479,1000)**int(8*u)
            assert Q(479,1000)**8>Q(4,1470)
        assert Q(229,1000)**4>Q(4,1470)
        cent0=cb*exp_neg_upper(Q(96,100)*u*b)/2
        cent1=cb*(Q(154,100)/u*exp_neg_upper(Q(91,100)*u*b)+Q(635,1000)*b*exp_neg_upper(Q(96,100)*u*b))
        ref=Q(5,10**6)
    else:
        cent0,cent1,ref=central0,central1,Q(1,10**8)
    z0,z1=sparse_sums(sigma)
    loss=E*(J-1)+J*z0+ds[0]+cent0+neg_tangent+ref
    diff=K*(E+z0)+J*z1+ds[1]+dpsi+cent1+ref
    assert loss<1
    return loss,diff/(1-loss)

rows={}
for s in (Q(2),Q(17,8),Q(9,4),Q(19,8),Q(5,2),Q(11,4),Q(3),Q(13,4),Q(7,2),Q(15,4),Q(4)):
    loss,err=line_bounds(s)
    rows[s]=ceil_div(10**6*err.numerator,err.denominator)
    print("sigma",s,"upper scaled error",rows[s],"/ 10^6")

# An Euler-product-centered estimate. Keep the complex saddle shift in L.
def inv_power(n,sigma):
    k=int(8*sigma)
    assert k==8*sigma
    return Q(ceil_div(S*S,isqrt(isqrt(isqrt(n**k*S**8)))),S)

def prime_data(sigma):
    sieve=bytearray([1])*(M+1)
    sums=[Q(0), Q(0)]
    for p in range(2,M+1):
        if not sieve[p]:
            continue
        if p*p<=M:
            sieve[p*p:M+1:p]=bytes((M-p*p)//p+1)
        legendre=pow(p,11,23)
        det= -1 if legendre==22 else legendre
        older,tr=2,coeffs[p]
        pk,j=p,1
        while pk<=M:
            weight=abs(tr)*inv_power(pk,sigma)
            sums[0]+=weight/j
            sums[1]+=weight*Q(scaled_log(p),S)
            older,tr=tr,coeffs[p]*tr-det*older
            pk*=p
            j+=1
    # p^k>M, use |tr|<=2 and bound by all n>M.
    r=sigma-1
    m_power=2**int(16*r)
    sums[0]+=Q(2,m_power)/r
    sums[1]+=Q(2,m_power)*(Q(111,10)/r+1/r**2)
    return sums

def centered_error(sigma):
    u=min(sigma-Q(3,2),Q(1)); b=Q(59,10)
    # Get lower cut, Dirichlet tails, and gamma derivative from the old estimate;
    # replace JS_j by (J-1)S_j and use a separate estimate for the arithmetic.
    loss,coarse=line_bounds(sigma)
    sj=sparse_sums(sigma)
    err0=loss-sj[0]*J
    err1=coarse*(1-loss)-sj[1]*J
    shifts=[Q(0),Q(0)]
    cuts=[Q(0),Q(0)]
    epscut=exp_neg_upper(2*u*b)/2
    for n in range(2,M+1):
        if not coeffs[n]:continue
        an=abs(coeffs[n])*inv_power(n,sigma)
        ln=Q(scaled_log(n),S)
        # e^(-2lambda b ln n)(e^(lambda ln^2 n)-1)
        shift=min(Q(1),ln/(Q(271,100)*(2*b-ln)))
        cut=Q(1)
        if n<=256:
            pwr=2*u
            # n^(2u) <= ceil( (n^(4*2u))^(1/4) *S)/S
            cut=epscut*Q(isqrt(isqrt(n**int(4*pwr)*S**4))+1,S)
            cut=min(cut,Q(1))
        for j in range(2):
            shifts[j]+=an*ln**j*shift
            cuts[j]+=an*ln**j*cut
    # Whole model L(s+2lambda V) remaining n>M with Re>=sigma.
    err0+=(J-1)*sj[0]+shifts[0]+cuts[0]+tail_at(sigma,0)
    err1+=(J-1)*sj[1]+shifts[1]+cuts[1]+tail_at(sigma,1)
    U0,U1=prime_data(sigma)
    # e^(-U0) >= 1-U0+...−U0^7/7! for 0<U0<1
    assert 0<U0<1
    Llo=sum(((-U0)**j/Q(factorial(j)) for j in range(8)),Q(0))
    assert Llo>err0
    return U1+(err1+U1*err0)/(Llo-err0)

def lower_log_unit(n,d):
    u=(n-d)*S//(n+d)
    power=u
    ans=0
    for j in range(16):
        ans+=2*power//(2*j+1)
        power=power*u*u//(S*S)
    return ans

def local_pair_saving(sigma):
    ans=Q(0)
    for p in range(2,257):
        if coeffs[p]!=-1 or pow(p,11,23)!=1 or any(p%d==0 for d in range(2,isqrt(p)+1)):
            continue
        k=p.bit_length()-1
        loglo=Q(k*lower_log_unit(2,1)+lower_log_unit(p,1<<k),S)
        root=isqrt(isqrt(isqrt(p**int(16*sigma)*S**8)))+1
        ans+=2*loglo*Q(S,root)
    return ans

for s in (Q(2),Q(17,8),Q(9,4),Q(19,8),Q(5,2),Q(11,4),Q(3),Q(13,4),Q(7,2),Q(15,4),Q(4)):
    error=centered_error(s)
    print("Euler-centered sigma",s,"upper scaled error",ceil_div(10**6*error.numerator,error.denominator),"/ 10^6")
    lower=error-local_pair_saving(s)
    print("one-sided lower error",s,ceil_div(10**6*lower.numerator,lower.denominator),"/ 10^6")
