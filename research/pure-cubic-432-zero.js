// Integer intervals [lo,hi] enclose real values after division by SCALE.
// Run with node pure-cubic-432-zero.js. No external packages are required.
"use strict";
const SCALE = 10n ** 18n;
const point = n => [BigInt(n) * SCALE, BigInt(n) * SCALE];
const floorDiv = (x, y) => x >= 0n ? x / y : -((-x + y - 1n) / y);
const ceilDiv = (x, y) => -floorDiv(-x, y);
function fraction(a, b) {
    const x = BigInt(a) * SCALE, y = BigInt(b);
    return [floorDiv(x, y), ceilDiv(x, y)];
}
const plus = (a, b) => [a[0] + b[0], a[1] + b[1]];
const minus = (a, b) => [a[0] - b[1], a[1] - b[0]];
function times(a, b) {
    const values = [a[0]*b[0], a[0]*b[1], a[1]*b[0], a[1]*b[1]];
    return [floorDiv(values.reduce((x,y) => x < y ? x : y), SCALE),
            ceilDiv(values.reduce((x,y) => x > y ? x : y), SCALE)];
}
const divide = (a, n) => [floorDiv(a[0], BigInt(n)), ceilDiv(a[1], BigInt(n))];
const pad = (a, n) => [a[0]-n, a[1]+n];
const hull = (a, b) => [a[0], b[1]];
const one = point(1), zero = point(0);
function expPoint(x) {
    const arg = divide([x,x], 32);
    let term = one, sum = one;
    for (let j = 1; j <= 30; ++j) {
        term = divide(times(term, arg), j);
        sum = plus(sum, term);
    }
    // |arg| < 2.81, including the level-108 harmonic audit. Taylor's remainder is below one unit at this precision.
    sum = pad(sum, 1n);
    for (let j = 0; j < 5; ++j) sum = times(sum, sum);
    return sum;
}
const exp = x => hull(expPoint(x[0]), expPoint(x[1]));
function cosinePoint(x, halvings=4) {
    const arg = divide([x,x], 2**halvings), coeff = minus(zero, times(arg,arg));
    let term = one, sum = one;
    for (let j=1; j<=12; ++j) {
        term = divide(times(term, coeff), (2*j-1)*2*j);
        sum = plus(sum, term);
    }
    sum = pad(sum, 1n);
    for (let j=0; j<halvings; ++j) sum = minus(times(point(2), times(sum,sum)),one);
    return sum;
}
function sinePoint(x) {
    const arg=[x,x], coeff=minus(zero,times(arg,arg));
    let term=arg, sum=term;
    for (let j=1; j<=18; ++j) {
        term=divide(times(term, coeff), (2*j)*(2*j+1));
        sum=plus(sum,term);
    }
    return pad(sum,1n);
}
function etaEnvelope(u, a, terms, productTail, level=432) {
    const q=exp(minus(zero,times(a,exp(u))));
    let r=one;
    for (let j=0;j<6;++j) r=times(r,q);
    const cube=times(times(r,r),r);
    let y=one, z=one, product=q;
    for (let k=1;k<=terms;++k) {
        y=times(y,r); z=times(z,cube);
        const op=level===432 && k%2 ? plus : minus;
        product=times(product,times(op(one,y),op(one,z)));
    }
    return times(times(product,pad(one,productTail)),exp(divide(u,2)));
}
function cosineIntegral(tNumerator) {
    const grid=4000, a=[302299894039036200n,302299894039036400n];
    let integral=zero;
    for (let j=0;j<=5*grid;++j) {
        const u=fraction(j,grid);
        const phase=fraction(BigInt(j)*tNumerator,1000000000000n*BigInt(grid));
        const cosine=pad(cosinePoint(phase[0]),1n);
        const value=times(etaEnvelope(u,a,22,10n),cosine);
        const endpoint = j===0 || j===5*grid;
        const weight=endpoint ? 7 : j%2 ? 32 : j%4 ? 12 : 14;
        integral=plus(integral,times(point(weight),value));
    }
    integral=divide(times(point(2),integral),45*grid);
    return pad(integral,ceilDiv(66000000n*SCALE,BigInt(grid)**6n)+10n);
}
function monotonicityIntegral() {
    const grid=200, a=[302299890000000000n,302299900000000000n];
    let integral=zero;
    for (let j=0;j<4*grid;++j) {
        const u=hull(fraction(j,grid),fraction(j+1,grid));
        let lowerEnvelope;
        if (10*(j+1)<=17*grid) {
            const midpoint=fraction(9*(2*j+1),10*grid);
            const sin=pad(sinePoint(midpoint[0]),ceilDiv(9n*SCALE,BigInt(10*grid))+1n);
            lowerEnvelope=divide(times(times(sin,u),point(5)),9);
        } else {
            const v=divide(u,2), cosh=divide(plus(exp(v),exp(minus(zero,v))),2);
            lowerEnvelope=divide(minus(zero,times(times(u,u),plus(point(2),cosh))),12);
        }
        integral=plus(integral,divide(times(etaEnvelope(u,a,12,SCALE/1000000000n),lowerEnvelope),grid));
    }
    return pad(integral,SCALE/100000n);
}
module.exports={SCALE,point,fraction,ceilDiv,plus,minus,times,divide,pad,hull,exp,cosinePoint,etaEnvelope};
if (require.main===module) {
    const lower=cosineIntegral(1796861307378n), upper=cosineIntegral(1796861307379n);
    const envelope=monotonicityIntegral();
    if (!(lower[0]>0n && upper[1]<0n && envelope[0]>0n)) throw Error("Certificate failed");
    console.log(JSON.stringify({scale:String(SCALE),lower:lower.map(String),upper:upper.map(String),
                                sineEnvelope:envelope.map(String)},null,2));
}
