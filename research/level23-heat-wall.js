'use strict';

const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const source = fs.readFileSync(path.join(__dirname, 'level23-height500.js'), 'utf8');
const marker = 'const changes = [];';
const stop = source.indexOf(marker);
if (stop < 0) throw Error('missing kernel-certificate boundary');
const names = '{scale, mesh, lastK, weights, assert, point, over, cosine, floorDiv, ceilDiv}';
const {scale, mesh, lastK, weights, assert, point, over, cosine, floorDiv, ceilDiv} =
  vm.runInNewContext(source.slice(0, stop) + '\n(' + names + ')');

const numerator = 8207;
const denominator = 16;
const momentCount = 400;
const polynomialDegree = 40;
const fixedGrid = BigInt(lastK * lastK);

function cosineMoments() {
  const arc = cosine(over(point(numerator), mesh * denominator));
  assert(arc[1] - arc[0] < 3000n, 'cosine enclosure');
  const realCosine = (arc[0] + arc[1]) / 2n;
  assert(-scale <= realCosine && realCosine <= scale, 'Chebyshev range');
  let previous = scale;
  let current = realCosine;
  const sums = Array(momentCount + 1).fill(0n);
  sums[0] = weights[0];
  for (let k = 1; k <= lastK; k++) {
    let term = 2n * current * weights[k] / scale;
    const squaredIndex = BigInt(k * k);
    for (let m = 0; m <= momentCount; m++) {
      sums[m] += term;
      term = term * squaredIndex / fixedGrid;
    }
    const next = 2n * realCosine * current / scale - previous;
    previous = current;
    current = next;
  }
  return sums.map(sum => sum / BigInt(mesh));
}

const factorial = [1n];
for (let n = 1; n <= momentCount; n++) factorial.push(factorial[n - 1] * BigInt(n));
const choose = (n, k) => factorial[n] / (factorial[k] * factorial[n-k]);
const moments = cosineMoments();
const degree = polynomialDegree;
const coefficients = Array.from({length: degree + 1}, (_, j) =>
  Array.from({length: degree + 1}, (_, k) => {
    if (j + k > degree) return 0n;
    const numerator = moments[j + k] * 49n ** BigInt(j + k);
    const denominator = (8n ** BigInt(j)) * factorial[j] * (4n ** BigInt(k)) * factorial[2*k];
    return floorDiv(numerator, denominator);
  }));

function bernsteinLowerCoefficients(monomials) {
  return Array.from({length: degree + 1}, (_, r) =>
    monomials.slice(0, r + 1).reduce((sum, value, j) =>
      sum + floorDiv(value * choose(r,j), choose(degree,j)), 0n));
}

const rows = coefficients.map(bernsteinLowerCoefficients);
let min = null;
for (let s = 0; s <= degree; s++) {
  for (const value of bernsteinLowerCoefficients(rows.map(row => row[s]))) {
    if (min === null || value < min) min = value;
  }
}
let omitted = 0n;
for (let n = degree + 1; n <= momentCount; n++) {
  const magnitude = moments[n] < 0n ? -moments[n] : moments[n];
  omitted += ceilDiv(magnitude * 49n ** BigInt(n), (4n ** BigInt(n)) * factorial[n]);
}
assert(scale === 10n ** 425n && mesh === 256 && lastK === 7 * mesh, 'normalization');
assert(min - omitted > 5n * 10n ** 75n + 10n ** 36n, 'strict wall bound');
console.log(JSON.stringify({
  barrier: numerator + '/' + denominator,
  scale: '10^425',
  lowerBernsteinCoefficient: min.toString(),
  tailUpper: omitted.toString(),
  lowerAfterRoundingAndTails: '5e-350'
}, null, 2));
