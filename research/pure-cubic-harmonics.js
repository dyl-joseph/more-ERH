// Check all six factors at k times the *full* certified zero interval.
"use strict";
const {SCALE,point,fraction,ceilDiv,plus,minus,times,divide,pad,hull,exp,cosinePoint,etaEnvelope}
    =require("./pure-cubic-432-zero.js");
const tLo=1796861307378n,tHi=1796861307379n,tDen=1000000000000n;
function harmonic(level,k,grid) {
    let a=[302299894039036200n,302299894039036400n];
    if (level===108) a=times(point(2),a);
    let integral=point(0);
    for (let j=0;j<=5*grid;++j) {
        const u=fraction(j,grid), phase=fraction(BigInt(j*k)*tLo,tDen*BigInt(grid));
        const c=pad(cosinePoint(phase[0],k<=3 ? 4 : 7),1n);
        const val=times(etaEnvelope(u,a,22,10n,level),c);
        const weight=(j===0||j===5*grid)?7:j%2?32:j%4?12:14;
        integral=plus(integral,times(point(weight),val));
    }
    integral=divide(times(point(2),integral),45*grid);
    const booleConstant=k<=3?140000000n:1300000000n;
    const phaseAndTail=k<=3?2000000010n:4n*BigInt(k)*1000000n+10n;
    return pad(integral,ceilDiv(booleConstant*SCALE,BigInt(grid)**6n)+phaseAndTail);
}
function logRatio(p,q) {
    const z=fraction(p-q,p+q), z2=times(z,z);
    let acc=point(0),power=z;
    for(let j=1;j<=41;j+=2) {acc=plus(acc,divide(power,j));power=times(power,z2);}
    return pad(times(point(2),acc),1n);
}
const log2=logRatio(2,1);
function logInteger(n) {
    let q=1,k=0;
    while(2*q<=n) {q*=2;k++;}
    return plus(times(point(k),log2),logRatio(n,q));
}
const periodic=[[1,-1],[0,1,-1],[0,1,0,-1],[0,1,0,0,0,-1,0,-1,0,0,0,1]];
const halfPi=[1570796326794896619n,1570796326794896620n];
function abelian(k,count) {
    const R=periodic.map(()=>point(0)), B=periodic.map(()=>point(0));
    const t=hull(fraction(tLo*BigInt(k),tDen),fraction(tHi*BigInt(k),tDen));
    for(let n=1;n<=count;n++) {
        const l=logInteger(n),v=times(t,l),radial=exp(minus(point(0),divide(l,2)));
        const c=pad(cosinePoint(v[0],7),v[1]-v[0]), arg=minus(halfPi,v);
        const s=pad(cosinePoint(arg[0],7),arg[1]-arg[0]);
        for(let j=0;j<4;j++) {
            const weight=point(j===0?(n%2?1:-1):periodic[j][n%periodic[j].length]);
            R[j]=plus(R[j],times(weight,times(radial,c)));
            B[j]=minus(B[j],times(weight,times(radial,s)));
        }
    }
    return R.map((r,j)=>[r,B[j]]);
}
function distanceToZero(i){return i[0]>0n?i[0]:i[1]<0n?-i[1]:0n;}
for(let k=2;k<=8;k++) {
    const grid=k<=3?400:k<=5?800:k===6?1000:2000, count=k<=3?1200:12000;
    const f=harmonic(108,k,grid),h=harmonic(432,k,grid), sums=abelian(k,count);
    if (!distanceToZero(f)||!distanceToZero(h)) throw Error("Cuspidal enclosure crosses zero");
    const distances=sums.map(parts=>parts.map(distanceToZero).reduce((x,y)=>x>y?x:y));
    // Compare the squared certified component against (2|s|/sqrt(count))^2.
    for(const d of distances) {
        if(d*d*BigInt(count)*tDen*tDen<=SCALE*SCALE*(tDen*tDen+4n*(BigInt(k)*tHi)**2n))
            throw Error("Periodic tail exceeds component");
    }
    console.log(JSON.stringify({k,level108:f.map(String),level432:h.map(String),
        minAbelianComponents:distances.map(String),terms:count,scale:String(SCALE)}));
}
