"""Finite rational checks for fixed-prime-650-decades.md, no dependencies."""
from fractions import Fraction as F
def r(x):return F(str(x))
pi0=r(3.14159);pi1=r(3.14160);l10lo=r(2.302);l10hi=r(2.303)
def exp_lo(x,terms):
    term=1;total=1
    for j in range(1,terms+1):
        term*=x/j;total+=term
    return total
def exp_up(x,terms):
    term=x**(terms+1); f=1
    for j in range(2,terms+2):f*=j
    return exp_lo(x,terms)+term/f/(1-x/(terms+2))
# Elementary enclosures of pi via Machin, and ln 10 via the inverse exp.
def atan_r(n,ell):
    return sum((-1)**j*F(1,(2*j+1)*n**(2*j+1)) for j in range(ell))
assert pi0 < 16*atan_r(5,12)-4*atan_r(239,13)
assert pi1 > 16*atan_r(5,13)-4*atan_r(239,12)
assert exp_up(l10lo,24)<10<exp_lo(l10hi,24)
a=F(7,8);s0=r(.78);T=508
assert r(2.507)**2>2*pi1
assert r(2.507)*(25+a*a)/a/exp_lo(5*pi0/2,40)<r(.03)
assert 2+2*1091*F(1,1000)<6 # removed length <3, with room
assert 2*1091*F(1,1000)<3
assert 14+325+5 < r(1.56)*508/l10hi # gives error <1e-5
assert 14+55000+6 < F(508**2,2)/l10hi
assert s0*r(.03)+F(2000,10**6)+F(1,10**5)<r(.027)
assert s0*exp_up(F(1,8),16)*(25+a*a)/a/exp_lo(F(25,2),45)+F(350,10**6)+F(1,10**6)<r(.001)
u0=r(.008);sqrtpilo=r(1.77245);sqrtpihi=r(1.77246)
assert sqrtpilo**2<pi0<pi1<sqrtpihi**2
assert 3*r(.496)*(sqrtpilo/2-2*u0**3/3)>r(1.318)
assert 3*(r(1.01)*sqrtpihi/2+2*u0**3)<r(2.69)
assert r(1.318)-r(.027)>r(1.28)
assert r(2.69)+r(.004)+r(.027)+F(10,10**12)<r(2.75)
assert r(11)/(160*22)<r(.004) and r(22)/(160*22)<r(.009) # log(8e9)>22
assert exp_lo(F(1,8),16)/2+2/r(2.506)<r(1.37)
assert exp_up(F(1,8),16)/2+2/r(2.506)<r(1.37)
assert r(2.506)**2<2*pi0
assert 3*(exp_lo(F(1,8),16)/4-r(.004)*r(1.37)-4*F(1,10**12))>r(.833)
assert 3*(exp_up(F(1,8),16)/2+r(.01)*r(1.37)+4*F(1,10**12))<r(1.742)
assert r(.833)-r(.001)>r(.83)
assert r(1.742)+r(.004)+r(.001)<r(1.76)
assert 12*F(1,10**4)+36*(24*l10hi)*F(1,10**6)+F(11,10**12)<r(.004)
print("All finite margin checks pass.")
