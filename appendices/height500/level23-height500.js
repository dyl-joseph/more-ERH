'use strict';

// Standalone certificate. Run with Node.js >= 14, without dependencies.
const scale = 10n ** 425n;
const mesh = 256;
const lastK = 7 * mesh;
const nMax = 900;
const grid = 16;
const height = 500;
const end = 520;
const assert = (ok, label) => { if (!ok) throw Error(label); };

// Every interval records integer endpoints in units of 1/scale.
function floorDiv(a, b) { return a >= 0n ? a / b : -((-a + b - 1n) / b); }
function ceilDiv(a, b) { return -floorDiv(-a, b); }
function point(i) { const a = BigInt(i) * scale; return [a, a]; }
function add(a, b) { return [a[0] + b[0], a[1] + b[1]]; }
function sub(a, b) { return [a[0] - b[1], a[1] - b[0]]; }
function times(a, n) { n = BigInt(n); assert(n >= 0n, 'scalar sign'); return [a[0] * n, a[1] * n]; }
function over(a, n) { n = BigInt(n); assert(n > 0n, 'divisor sign'); return [floorDiv(a[0], n), ceilDiv(a[1], n)]; }
function mul(a, b) {
  assert(a[0] >= 0n && b[0] >= 0n, 'nonnegative interval product');
  return [floorDiv(a[0] * b[0], scale), ceilDiv(a[1] * b[1], scale)];
}
function quotient(a, b) {
  assert(a[0] >= 0n && b[0] > 0n, 'nonnegative interval quotient');
  return [floorDiv(a[0] * scale, b[1]), ceilDiv(a[1] * scale, b[0])];
}
function integerSqrt(n) {
  let x = 1n << BigInt(Math.ceil(n.toString(2).length / 2));
  while (true) {
    const next = (x + n / x) / 2n;
    if (next >= x) return x;
    x = next;
  }
}
function atanReciprocal(n) {
  let sum = point(0);
  for (let j = 0; j < 325; j++) {
    const k = BigInt(2 * j + 1);
    const term = over(point(1), k * BigInt(n) ** k);
    sum = j % 2 ? sub(sum, term) : add(sum, term);
  }
  sum[0] -= ceilDiv(scale, 651n * BigInt(n) ** 651n);
  return sum;
}
const pi = sub(times(atanReciprocal(5), 16), times(atanReciprocal(239), 4));
const root = integerSqrt(23n * scale * scale);
const sqrt23 = [root, root + 1n];
const c = quotient(times(pi, 2), sqrt23);

function expPositive(x) {
  const b = over(x, 4096);
  assert(b[0] >= 0n && b[1] <= scale, 'exponential series range');
  let term = point(1), sum = point(1);
  for (let j = 1; j <= 251; j++) {
    term = over(mul(term, b), j);
    sum = add(sum, term);
  }
  sum[1] += 2n * over(mul(term, b), 252)[1];
  for (let j = 0; j < 12; j++) sum = mul(sum, sum);
  return sum;
}
function cosine(x) {
  assert(x[0] >= 0n && x[1] <= 3n * scale, 'cosine range');
  const square = mul(x, x);
  let term = point(1), sum = point(1);
  for (let m = 1; m <= 161; m++) {
    term = over(mul(term, square), (2 * m) * (2 * m - 1));
    sum = m % 2 ? sub(sum, term) : add(sum, term);
  }
  sum[1] += over(mul(term, square), 324 * 323)[1];
  return sum;
}
function logCore(v) {
  assert(v[0] >= scale && v[1] <= 2n * scale, 'logarithm reduced argument');
  const y = quotient(sub(v, point(1)), add(v, point(1)));
  const square = mul(y, y);
  let power = y, sum = y;
  for (let k = 1; k <= 75; k++) {
    power = mul(power, square);
    sum = add(sum, over(power, 2*k + 1));
  }
  sum[1] += 2n * over(mul(power, square), 153)[1];
  return times(sum, 2);
}
const log2 = logCore(point(2));
function logPositive(v) {
  let k = 0;
  while (v[0] >= 2n * scale) { v = over(v, 2); k++; }
  return add(logCore(v), times(log2, k));
}

// Truncation constants from the proof.
assert(expPositive(over(point(13),10))[0] * 28n > 100n * scale, 'q <= .28');
assert(c[0] > 13n * scale / 10n, 'c > 1.3');
assert(mul(c, cosine(point(1)))[0] > 65n * scale/100n, 'c cos(1) > .65');
assert(2000n * 28n ** 901n * scale < 100n ** 901n, 'eta tail');
const aliasExponent = sub(times(pi, 2*mesh), point(end));
assert(expPositive(aliasExponent)[0] > 40n * scale * 10n**425n, 'alias tail');
const realExponent = mul(over(point(13),10), expPositive(point(7)));
assert(expPositive(realExponent)[0] > 4n * scale * 10n**425n, 'real tail');

function pentagonal(i) { return i * (3*i - 1) / 2; }
const coefficients = Array(nMax + 1).fill(0);
for (let r = -40; r <= 40; r++) {
  for (let s = -40; s <= 40; s++) {
    const n = 1 + pentagonal(r) + 23*pentagonal(s);
    if (n <= nMax) coefficients[n] += (r + s) % 2 ? -1 : 1;
  }
}
const weights = [];
for (let k = 0; k <= lastK; k++) {
  const v = over(point(k), mesh);
  const q = quotient(point(1), expPositive(mul(c, expPositive(v))));
  let power = point(1), sum = point(0);
  for (let n = 1; n <= nMax; n++) {
    power = mul(power, q);
    const term = times(power, Math.abs(coefficients[n]));
    sum = coefficients[n] < 0 ? sub(sum, term) : add(sum, term);
  }
  // The eta product is strictly positive on the imaginary axis.
  sum[0] = sum[0] > 1n ? sum[0] - 1n : 0n;
  sum[1] += 1n;
  const weight = mul(sum, expPositive(over(v, 2)));
  assert(weight[1] - weight[0] < scale / 10n**400n, 'kernel enclosure width');
  assert(weight[1] < 5n * scale, 'weight bound');
  weights.push((weight[0] + weight[1]) / 2n);
}
const changes = [];
let previousSign = 0, minAbs = 10n * scale;
for (let j = 0; j <= end * grid; j++) {
  const phase = cosine(over(point(j), mesh * grid));
  assert(phase[1] - phase[0] < 3000n, 'cosine enclosure width');
  let y = (phase[1] + phase[0]) / 2n;
  if (y > scale) y = scale;
  assert(y >= -scale, 'Chebyshev range');
  let b = 0n, next = 0n;
  for (let k = lastK; k >= 1; k--) {
    const old = b;
    b = 2n*y*b/scale - next + 2n*weights[k];
    next = old;
  }
  const value = (weights[0] + y*b/scale - next) / BigInt(mesh);
  const abs = value < 0n ? -value : value;
  assert(abs > scale / 10n**375n, 'unresolved sign at ' + j);
  if (abs < minAbs) minAbs = abs;
  const sign = value > 0n ? 1 : -1;
  if (j && sign !== previousSign) changes.push(j);
  previousSign = sign;
}

// Booker Theorem 4.5 with r=2, theta=0, X=100. The proof bounds integral S < 6.
const lambda = quotient(sqrt23, times(pi, 2));
function primitive(t) {
  return sub(over(times(logPositive(times(lambda, t)), t*t), 2), over(point(3*t*t),4));
}
const phaseIntegral = quotient(add(sub(primitive(end), primitive(height)), over(point(end-height), height)), pi);
const trailing = changes.filter(j => j > grid*height);
const count = changes.length - trailing.length;
const rightSum = trailing.reduce((total, j) => total + grid*end - j, 0);
const upper = over(sub(add(phaseIntegral, point(6)), over(point(rightSum), grid)), end-height);
assert(upper[1] < BigInt(count+1) * scale, 'Turing completeness bound');
assert(count === 787 && trailing.length === 38 && rightSum === 6034, 'regression');
console.log(JSON.stringify({
  positiveHeight:height, positiveCount:count, trailingCount:trailing.length,
  integratedRightCountNumerator:rightSum, integratedRightCountDenominator:grid,
  phaseIntegralUpperCeiling1e9:String(ceilDiv(phaseIntegral[1], scale/10n**9n)),
  countUpperCeiling1e9:String(ceilDiv(upper[1], scale/10n**9n)),
  smallestComputedAbsoluteValueNumerator:String(minAbs), scalePower10:425,
  signChangeRightNumerators:changes, gridDenominator:grid
}, null, 2));
