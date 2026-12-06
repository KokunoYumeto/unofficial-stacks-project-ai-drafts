"use strict";
// Count affine E(F_q) for y^2=x^3-x, without using the Frobenius polynomial.
const p=5;
function affineCount(modulus){
    const e=modulus.length-1,q=p**e;
    const digits=n=>Array.from({length:e},(_,i)=>Math.floor(n/p**i)%p);
    const pack=c=>c.reduceRight((v,x)=>p*v+(x%p+p)%p,0);
    function mul(a,b){
        const A=digits(a),B=digits(b),c=Array(2*e-1).fill(0);
        for(let i=0;i<e;i++)for(let j=0;j<e;j++)c[i+j]+=A[i]*B[j];
        for(let n=2*e-2;n>=e;n--)for(let j=0;j<e;j++)c[n-e+j]-=c[n]*modulus[j];
        return pack(c.slice(0,e));
    }
    function power(x,n){let y=1;while(n){if(n%2)y=mul(y,x);x=mul(x,x);n=Math.floor(n/2);}return y;}
    const squareCount=Array(q).fill(0);
    for(let y=0;y<q;y++){
        if(y && power(y,q-1)!==1)throw Error("chosen modulus is reducible");
        squareCount[mul(y,y)]++;
    }
    let count=0;
    for(let a=0;a<q;a++){const b=digits(mul(mul(a,a),a)),c=digits(a);count+=squareCount[pack(b.map((x,j)=>x-c[j]))];}
    return count;
}
const fields=[[0,1],[2,0,1],[1,1,0,1],[2,0,0,0,1]];
const counts=fields.map(affineCount),expected=[7,31,103,639];
if(counts.some((v,i)=>v!==expected[i]))throw Error("unexpected affine count");
console.log(JSON.stringify(counts));