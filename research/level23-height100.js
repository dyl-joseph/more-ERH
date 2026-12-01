"use strict";
// Standalone integer-interval certificate for the level-23 eta product.
// Run: node level23-height100.js. Analytic estimates follow the main program.
const scale = 10n ** 150n;
function fail(message) { throw Error(message); }
function assert(condition, message) { if (!condition) fail(message); }
function floorDivide(a, b) { return a >= 0n ? a / b : -((-a + b - 1n) / b); }
function ceilDivide(a, b) { return -floorDivide(-a, b); }
function point(n) { const x = BigInt(n) * scale; return [x, x]; }
function add(a, b) { return [a[0] + b[0], a[1] + b[1]]; }
function negate(a) { return [-a[1], -a[0]]; }
function sub(a, b) { return add(a, negate(b)); }
function mul(a, b) {
  const products = [a[0]*b[0], a[0]*b[1], a[1]*b[0], a[1]*b[1]];
  const lo = products.reduce((x,y) => x < y ? x : y);
  const hi = products.reduce((x,y) => x > y ? x : y);
  return [floorDivide(lo,scale), ceilDivide(hi,scale)];
}
function divInt(a, n) {
  return [floorDivide(a[0],BigInt(n)), ceilDivide(a[1],BigInt(n))];
}
function timesInt(a, n) {
  n = BigInt(n);
  return n >= 0n ? [a[0]*n,a[1]*n] : [a[1]*n,a[0]*n];
}
function reciprocal(a) {
  assert(a[0] > 0n, "denominator");
  return [floorDivide(scale*scale,a[1]), ceilDivide(scale*scale,a[0])];
}
function absUpper(a) { return -a[0] > a[1] ? -a[0] : a[1]; }
function absLower(a) { return a[0] > 0n ? a[0] : a[1] < 0n ? -a[1] : 0n; }
function sign(a, err = 0n) { return a[0] > err ? 1 : a[1] < -err ? -1 : 0; }
function power(x, n) {
  if (n === 0) return point(1);
  if (n === 1) return x;
  const p = power(x, n>>1), p2 = mul(p,p);
  return n%2 ? mul(p2,x) : p2;
}
function atanInverse(n) {
  const x = divInt(point(1),n), xx = mul(x,x);
  let p = x, s = point(0);
  for (let j = 0; j < 120; ++j) {
    const term = divInt(p,2*j+1);
    s = j%2 ? sub(s,term) : add(s,term);
    p = mul(p,xx);
  }
  return [s[0],add(s,divInt(p,241))[1]];
}
function sqrt23() {
  let x = 5n*scale;
  while (true) {
    const next = (x + 23n*scale*scale/x)/2n;
    if (next >= x) break;
    x = next;
  }
  assert(x*x <= 23n*scale*scale && (x+1n)**2n > 23n*scale*scale, "sqrt");
  return [x,x+1n];
}
const pi = sub(timesInt(atanInverse(5),16),timesInt(atanInverse(239),4));
const a = mul(timesInt(pi,2),reciprocal(sqrt23()));
function expNegative(x) {
  const y = divInt(x,1024);
  assert(y[0] >= 0n && y[1] <= scale, "exp range");
  let term = point(1), sum = point(1);
  for (let j = 1; j <= 105; ++j) {
    term = divInt(mul(term,y),j);
    sum = j%2 ? sub(sum,term) : add(sum,term);
  }
  let result = [sum[0],add(sum,divInt(mul(term,y),106))[1]];
  for (let j = 0; j < 10; ++j) result = mul(result,result);
  return result;
}
function trig(x) {
  assert(x[0] >= 0n && x[1] <= 2n*scale, "trig range");
  const xx = mul(x,x);
  let c = point(1), s = x, tc = c, ts = s;
  for (let j = 1; j <= 68; ++j) {
    tc = divInt(mul(tc,xx),2*j*(2*j-1));
    ts = divInt(mul(ts,xx),2*j*(2*j+1));
    c = j%2 ? sub(c,tc) : add(c,tc);
    s = j%2 ? sub(s,ts) : add(s,ts);
  }
  return [[sub(c,divInt(mul(tc,xx),138*137))[0],c[1]],
          [sub(s,divInt(mul(ts,xx),139*138))[0],s[1]]];
}
function complexMul(z,w) {
  return [sub(mul(z[0],w[0]),mul(z[1],w[1])),
          add(mul(z[0],w[1]),mul(z[1],w[0]))];
}
function phases(t) {
  const terms = [[point(1),point(0)],trig(divInt(t,64))];
  for (let j = 2; j <= 384; ++j) {
    terms.push(complexMul(terms[j>>1],terms[(j+1)>>1]));
  }
  return terms;
}
function weights() {
  const list = [];
  for (let j = 0; j <= 384; ++j) {
    const u = divInt(point(j),64), halfExp = reciprocal(expNegative(divInt(u,2)));
    const q = expNegative(mul(a,mul(halfExp,halfExp))), q23 = power(q,23);
    let h = q, k = q23, product = q;
    for (let n = 1; n <= 300; ++n) {
      product = mul(product,mul(sub(point(1),h),sub(point(1),k)));
      h = mul(h,q); k = mul(k,q23);
    }
    list.push(divInt(mul(halfExp,product),64));
  }
  return list;
}
const W = weights(), quadratureError = scale / 10n**125n;
function signChanges() {
  const brackets = [];
  let previous = 1;
  for (let i = 1; i <= 800; ++i) {
    const U = phases(divInt(point(i),8));
    let z = W[0];
    for (let j = 1; j <= 384; ++j) z = add(z,timesInt(mul(W[j],U[j][0]),2));
    const current = sign(z,quadratureError);
    assert(current !== 0, "critical sample at " + i + "/8");
    if (current !== previous) brackets.push(i);
    previous = current;
  }
  return brackets;
}
const topPhases = phases(point(100)), topError = scale / 10n**78n;
function topDisk(h,radius) {
  const order = 48;
  const A = Array.from({length:order+1},()=>[point(0),point(0)]);
  A[0] = [W[0],point(0)];
  const ep = reciprocal(expNegative(divInt(h,64))), em = reciprocal(ep);
  let p = point(1), m = point(1);
  for (let j = 1; j <= 384; ++j) {
    p = mul(p,ep); m = mul(m,em);
    const ru = divInt(timesInt(radius,j),64), U = topPhases[j];
    let pp = mul(W[j],p), mm = mul(W[j],m);
    for (let k = 0; k <= order; ++k) {
      const re = k%2 ? sub(pp,mm) : add(pp,mm);
      const im = k%2 ? add(pp,mm) : sub(pp,mm);
      A[k] = [add(A[k][0],mul(re,U[0])),add(A[k][1],mul(im,U[1]))];
      if (radius[1] === 0n) break;
      pp = divInt(mul(pp,ru),k+1); mm = divInt(mul(mm,ru),k+1);
    }
  }
  let variation = topError;
  for (let k = 1; k <= order; ++k) variation += absUpper(A[k][0])+absUpper(A[k][1]);
  const loRe = absLower(A[0][0]), loIm = absLower(A[0][1]);
  const lower = loRe > loIm ? loRe : loIm;
  assert(2n*variation < lower, "horizontal disk contains origin");
  return {quadrantSigns:[sign(A[0][0],topError),sign(A[0][1],topError)],
          ratioUpperThousandths:Number(ceilDivide(1000n*variation,lower))};
}
const brackets = signChanges();
assert(brackets.length === 106, "critical-line count");
const topDisks = [];
assert(topDisk(point(0),point(0)).quadrantSigns[0] === 1,"central sign");
for (let j = 0; j < 25; ++j) {
  const disk = topDisk(divInt(point(2*j+1),20),divInt(point(1),20));
  const [re,im] = disk.quadrantSigns;
  assert(re === (j <= 6 ? 1 : -1) && im === (j <= 16 ? 1 : -1), "top quadrant");
  topDisks.push(disk.ratioUpperThousandths);
}
const right = topDisk(divInt(point(5),2),point(0));
assert(right.quadrantSigns.every(v=>v===-1),"right endpoint quadrant");
// Coarse rational Stirling bounds: 4.33 < log(|3+100i|/a) < 4.34.
// Using 100 < |3+100i| < 100.05 suffices in both directions.
assert(mul(a,reciprocal(expNegative(divInt(point(433),100))))[1] < point(100)[0],
       "lower log");
assert(mul(a,reciprocal(expNegative(divInt(point(434),100))))[0] > divInt(point(10005),100)[1],
       "upper log");
// Compare against the first 30 ordinary zeta ordinates in Odlyzko's table.
// Entries below are rounded to the nearest 10^-6. The first 100 entries in
// https://www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros2 have 1000 decimals;
// completeness on the critical line also follows from Platt--Trudgian,
// https://doi.org/10.1112/blms.12460.
const ordinaryZetaMillionths = [
  14134725,21022040,25010858,30424876,32935062,37586178,40918719,43327073,
  48005151,49773832,52970321,56446248,59347044,60831779,65112544,67079811,
  69546402,72067158,75704691,77144840,79337375,82910381,84735493,87425275,
  88809111,92491899,94651344,95870634,98831194,101317851
];
const extraPhases = phases(divInt(point(1581),16));
let extra = W[0];
for (let j = 1; j <= 384; ++j) extra = add(extra,timesInt(mul(W[j],extraPhases[j][0]),2));
assert(sign(extra,quadratureError) === -1,"refined bracket sign");
assert(brackets.indexOf(791) % 2 === 0,"left refined bracket sign positive");
for (const z of ordinaryZetaMillionths.slice(0,29)) {
  for (const i of brackets) {
    const lo = 2*(i-1), hi = i === 791 ? 1581 : 2*i;
    assert((z+1)*16 < lo*1000000 || (z-1)*16 > hi*1000000, "factor overlap");
  }
}
assert(ordinaryZetaMillionths[28]+1 < 100000000 && ordinaryZetaMillionths[29]-1 > 100000000,
       "ordinary zeta count");
console.log(JSON.stringify({height:100,positiveCount:106,totalCount:212,
  cubicFieldPositiveSimpleZeros:135,refinedEtaBracket:[1580,1581,16],
  criticalLineBracketRightNumerators:brackets,bracketDenominator:8,
  topDiskRadiusUpperThousandths:topDisks},null,2));

/*
ANALYTIC CERTIFICATE

Let f(z)=eta(z)eta(23z), a=2*pi/sqrt(23), and K(u)=e^(u/2) f(i e^u/sqrt(23)).
The eta inversion formula makes K even on the strip |Im u|<pi/2.
It is positive for real u. The entire completion L*(s)=a^(-s)Gamma(s)L(s,f)
equals the bilateral integral of K(u)e^((s-1/2)u) du. All its zeros are in
0<=Re s<=1 by the primitive Hecke Euler product and the functional equation.
Its real axis is zero-free.

Quadrature. Use mesh 1/64 on |u|<=6 and the first 300 eta-product terms.
The Hecke coefficient bound |a_n|<=d(n)<=n follows from the ideal sum over
Q(sqrt(-23)). For u=x+i y, |y|=1, use evenness to obtain
 |K(u)| <= 5 exp(|x|/2-(a/2)e^|x|).
In fact |q|<=exp(-a/2)<.53 and sum n|q|^n=|q|/(1-|q|)^2.
For 0<=t<=100 and |Re(s)-1/2|<=5/2 the integral on either shifted line
is bounded by 200 e^100: substitute v=e^|x| and majorize by the complete
Gamma(3) integral. Shift the Fourier transform by +/-i and apply Poisson
summation. The total aliasing error is at most 400 e^100/(exp(128*pi)-1).
For |u|>6 the discarded grid terms are bounded by 2/64 times the tail of
exp(3u-a e^u); the ratio of successive terms is <1/2 and the first term
is <exp(-500). At real grid nodes q<.271; replacing each Euler product by
300 terms changes its value by at most 2 q^301/(1-q). After weighting, the
total effect is <=(769/64)e^18*2*.271^301/(1-.271). The sum of these three
error bounds is <10^-125. All grid coordinates and arithmetic in the program
use enclosing intervals of integers in units of 10^-150; sines, cosines and
exponentials use alternating bounds. Machin's identity gives pi.

Top side. At t=100 parametrize h=Re(s)-1/2 in [0,5/2]. Each cell of width
1/10 is centered at (2j+1)/20. Expand each finite-grid exponential in the
increment from the center through degree 48. Scaled coefficients multiply
powers of (h-center)/(1/20), hence the sum of their absolute upper bounds
controls variation. The absolute omitted remainder is at most
 (769/64)e^18 * e^.3 * .3^49/49! < 5*10^-80.
Adding the quadrature error gives <10^-78. Every exact top-side image in
one cell is contained in a disk with radius less than half its center's
modulus. Consecutive center arguments can be continued with change <pi/3.
Starting with real positive value on sigma=1/2, the center quadrants run
through I, II and III in that order. The endpoint sigma=3 is in quadrant
III. Thus the argument increment W along the top from sigma=1/2 to 3 is
in (pi,3pi/2).

Right side. Since sum_{n>=2} d(n)/n^3=zeta(3)^2-1<1, Re L(3+it)>0 throughout.
The unwrapped terminal argument R of L*(3+100i) along the right side differs
from Theta=Im log Gamma(3+100i)-100 log a by less than pi/2. Stirling on
Re s>0 gives
 Theta=100 log(|3+100i|/a)-100+(5/2)arg(3+100i)+epsilon, |epsilon|<.01.
For instance Euler--Maclaurin with the periodic B2 term gives remainder
magnitude bounded by 1/(12|s|)+(1/12) integral_0^infty dx/|s+x|^2 <.003.
The routine checks the logarithm bounds 4.33 and 4.34; 1.53<arg(s)<1.55
follows from arg(s)=pi/2-atan(.03). In particular 336<Theta<338.
R-W is a multiple of 2*pi; these enclosures force R-W=106*pi. On the
whole rectangle [-2,3]+i[0,100], the bottom image is real positive, and
reflection about the critical line conjugates values. Its winding number
is (R-W)/pi=106. All zero multiplicities contribute to this count.

The program independently finds 106 disjoint critical-line sign changes in
0<t<100. Each contains exactly one simple zero, exhausting the rectangle.
The bracket for numerator i is ((i-1)/8,i/8). The functional equation gives
the 106 negative partners. The cubic Dedekind zeta is zeta(s)L(s,f), so
comparison with the referenced ordinary zeta table gives 135 distinct simple
positive zeros and 135 negative ones through this height. No claim concerning zeros above height 100 follows.
*/
