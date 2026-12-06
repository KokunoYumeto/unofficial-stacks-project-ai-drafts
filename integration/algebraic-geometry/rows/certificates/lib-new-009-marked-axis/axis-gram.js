// Run node axis-gram.js. All identities are tested in integers, before division by D.
"use strict";
function assert(c,m){if(!c)throw Error(m);}
function coeff(r,j){return j<0||j>r?0n:BigInt(j%2===0?j+1:-(j+1));}
function quadratic(x,diag,off){let s=0n,z=0n;for(const a of x){s+=a*a;z+=a;}return diag*s-off*z*z;}
let terms=0,signChecks=0,shapeChecks=0;
for(let r=2;r<=80;r++){
 for(let j=0;j<=r;j++){
  let c=coeff(r,j)+2n*coeff(r,j-1)+coeff(r,j-2);
  assert(c===(j===0?1n:0n),"ambient product h^2 alpha");terms++;
 }
 assert((r%2===0?1n:-1n)*coeff(r,r)===BigInt(r+1),"signed scalar correction");
}
for(let n=5;n<=101;n+=2){
 if(Array.from({length:Math.floor(Math.sqrt(n))-1},(_,j)=>j+2).some(d=>n%d===0))continue;
 const cases=n===5?[2,n-2]:[n-2];
 for(const r of cases){
  let fact=1n;for(let i=2;i<=r+2;i++)fact*=BigInt(i);
  assert(fact>2n*BigInt(n),"strict numerical Gram bound");shapeChecks++;
  const size=2*n;
  for(const t of [1n,2n,5n]) {
   const diagonal=fact*t**BigInt(r+2), one=1n;
   let x=Array(size).fill(1n);
   assert(quadratic(x,diagonal,one)===BigInt(size)*(diagonal-BigInt(size)),"constant eigenline");
   for(let i=1;i<size;i++){
    x=Array(size).fill(0n);x[i]=1n;x[0]=-1n;
    assert(quadratic(x,diagonal,one)===2n*diagonal,"augmentation eigenvectors");signChecks++;
   }
  }
 }
}
console.log(JSON.stringify({terms,dimensionFamiliesTested:shapeChecks,eigenvectorChecks:signChecks},null,2));
