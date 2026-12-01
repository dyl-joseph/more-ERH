from math import comb, factorial
from mpmath import iv

iv.dps = 55
I = iv.mpf
unit = 1 << 112
den = 2048
last = 9 * den
beta = I(25) / 16
heat = I(71) / 2000
height = I(4953) / 10
z0 = iv.mpc(0, beta)
base = -(2 * iv.pi / iv.sqrt(I(23))) * iv.exp(z0)
degree_heat, degree_space = 25, 14
degree = 2 * (degree_heat + degree_space)
sums_r = [0] * (degree + 1)
sums_i = [0] * (degree + 1)
mass = 0

def fix(x):
    r = unit*x
    assert r.delta < 1
    return int(r.a)

def cmul(v,w):
    a,b = v
    c,d = w
    return ((a*c-b*d)//unit,(a*d+b*c)//unit)

def cpow(v, n):
    out = (unit,0)
    while n:
        if n % 2: out = cmul(out,v)
        v = cmul(v,v)
        n //= 2
    return out

def pent(q, count):
    r1, r2, q3 = q, cmul(q,q), cpow(q,3)
    p1 = p2 = (unit,0)
    sr, si = unit, 0
    sign = -1
    for j in range(1,count+1):
        p1, p2 = cmul(p1,r1), cmul(p2,r2)
        sr += sign*(p1[0]+p2[0])
        si += sign*(p1[1]+p2[1])
        r1, r2 = cmul(r1,q3), cmul(r2,q3)
        sign *= -1
    return (sr,si)

for j in range(last+1):
    u = I(j)/den
    z = u+z0
    qball = iv.exp(base*iv.exp(u))
    q = (fix(qball.real),fix(qball.imag))
    m = iv.exp(z/2+heat*z*z+iv.j*height*u)
    pre = (fix(m.real),fix(m.imag))
    g = cmul(pre,cmul(q,cmul(pent(q,58),pent(cpow(q,23),14))))
    weight = 1 if j in (0,last) else 2
    gr, gi = weight*g[0], weight*g[1]
    mass += abs(gr)+abs(gi)
    for k in range(degree+1):
        sums_r[k] += gr
        sums_i[k] += gi
        gr *= j
        gi *= j

M = [iv.mpc(I(sums_r[k]),I(sums_i[k]))/(2*den*unit*(den**k)) for k in range(degree+1)]
mass = I(mass)/(2*den*unit)
print('mass',mass, flush=True)
c = []
for k in range(degree_heat+1):
    row = []
    for m in range(degree_space+1):
        v = sum(comb(2*k,j)*z0**(2*k-j)*M[j+2*m] for j in range(2*k+1))
        row.append(v.real * heat**k / (factorial(k)*factorial(2*m)*(4**m)))
    c.append(row)

def horner(seq,x):
    out = I(0)
    for v in reversed(seq):
        out = out*x+v
    return out

smallest = 1
accepted = 0
pending = [(-1,1,0,1,0)]
while pending:
    x0,x1,y0,y1,depth = pending.pop()
    X,Y=I([x0,x1]),I([y0,y1])
    enclosure = horner([horner(row,Y) for row in c],X)
    if enclosure.a > I('.105'):
        smallest = min(smallest,float(enclosure.a))
        accepted += 1
    else:
        assert depth<22, (x0,x1,y0,y1,str(enclosure))
        if x1-x0>=y1-y0:
            mid=(x0+x1)/2
            pending.extend([(x0,mid,y0,y1,depth+1),(mid,x1,y0,y1,depth+1)])
        else:
            mid=(y0+y1)/2
            pending.extend([(x0,x1,y0,mid,depth+1),(x0,x1,mid,y1,depth+1)])
print("boxes",accepted,"lower_bound",smallest, flush=True)

assert mass < 39
assert smallest > .105
delta = I(1)/256
cusp = 2*iv.pi/iv.sqrt(I(23))
assert cusp*iv.cos(beta+delta) > I('.0056')
assert cusp*iv.cos(beta) > I('.010')
line = 24*40000*iv.exp(I('.071')*144+12)+80000
alias = 2*iv.exp(height*delta)*line/(iv.exp(2*iv.pi*den*delta)-1)
assert alias < I('.0001')
taylor = iv.exp(I('7.5'))*(I(3)**26/factorial(26) + I('4.5')**30/factorial(30))
assert taylor*mass < I('.000000012')
print('alias_bound', alias, 'taylor_bound', taylor*mass)
