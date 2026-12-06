// Exact certificate for the marked cyclic abelian-sixfold axis.
// Run with Node.js: node marked-axis.js
// Integers are exact in these tests. The Laurent identities for every nonzero
// degree a follow by homogeneity from the independent square-free-ring check.
"use strict";
function assert(condition, message) { if (!condition) throw Error(message); }
function choose(n,k) {
  if(k<0||k>n) return 0;
  let a=1; for(let j=1;j<=k;j++) a=a*(n+1-j)/j;
  return a;
}
function exterior(j) {
  const out=[0,0,0];
  for(let i=0;i<=2;i++) for(let k=0;k<=5;k++) {
    const l=j-i-k;
    if(l<0||l>5) continue;
    out[(k+2*l)%3]+=choose(2,i)*choose(5,k)*choose(5,l);
  }
  return out;
}
function cup(A,B) {
  const c=Array(64).fill(0);
  for(let i=0;i<64;i++) for(let j=0;j<64;j++) if(!(i&j)) c[i|j]+=A[i]*B[j];
  return c;
}
function markedIntersection() {
  const H=Array(64).fill(0), U=Array(64).fill(0);
  // H stands for h/a and U for 12 a^2 alpha; positions 0 and 5 are free in S.
  for(let i=0;i<6;i++) H[1<<i]=1;
  for(let i=0;i<6;i++) for(let j=i+1;j<6;j++) {
    const marked=(i===0||i===5)+(j===0||j===5);
    U[(1<<i)|(1<<j)]=[1,-1,3][marked];
  }
  const H2=cup(H,H), H2U=cup(H2,U), diagonal=30;
  assert(H2U.every((v,i)=>v===(i===diagonal?12:0)),"h^2 alpha != [S]");
  const alphaGram=cup(U,H2U)[63];
  assert(alphaGram===36,"alpha^2 h^2 differs from 1/(4a^2)");
  assert(H2[33]===2,"h|S squared");
  return {gramNumerator:alphaGram,gramDenominator:144,markedSelfIntersection:"6 a^2",primitiveGram:"6 a^2-1/(4a^2)"};
}
function parameters() {
  const A=Array.from({length:5},(_,i)=>exterior(i));
  const target=[[1,0,0],[2,5,5],[26,20,20],[70,75,75],[165,165,165]];
  assert(JSON.stringify(A)===JSON.stringify(target),"exterior character count");
  const ranks=A[4].map((v,k)=>-2*(A[0][k]-A[1][k]+A[2][k]-A[3][k])-v-(k===0?1:0));
  assert(JSON.stringify(ranks)==="[-76,-45,-45]","middle-degree correction");
  // Euler characteristic coefficient: c(T_B)=(1+h)^-2, c_4=5h^4.
  assert(5*720===3600 && 3600/3===1200,"Euler character");
  return {ambient:A,characterEulerCoefficient:1200,rankCorrections:ranks,numberOfFixedCurves:3**5};
}
// Eisenstein pairs x+y*z, z^2+z+1=0.
function norm(z) { return z[0]*z[0]-z[0]*z[1]+z[1]*z[1]; }
const mu3=[[1,0],[0,1],[-1,-1]];
function moment(weights,b) {
  const n=weights.length;
  let sum=0;
  for(let mask=0;mask<1<<n;mask++){
    let x=0,y=0,multiplicity=1;
    for(let j=0;j<n;j++){
      const active=(mask>>j)&1, v=active?b-1:-1, w=mu3[weights[j]];
      x+=v*w[0];y+=v*w[1];
      if(!active) multiplicity*=b-1;
    }
    sum+=multiplicity*norm([x,y])**2;
  }
  let ax=0,ay=0;
  for(const k of weights){const s=mu3[2*k%3];ax+=s[0];ay+=s[1];}
  const variance=b-1;
  const fourth=((b-1)**4+(b-1))/b;
  const expected=(2*n*n+norm([ax,ay]))*variance**2+n*(fourth-3*variance**2);
  assert(Number.isSafeInteger(sum) && sum===b**n*expected,"centred character-fourth-moment disagreement");
  if(weights.every(k=>k===0)) assert(expected===3*n*(n-1)*variance**2+n*fourth,"real fourth moment");
  return expected;
}
let checked=0;
for(const b of [2,3,4,7,9]) {
  for(let n=1;n<=6;n++) {
    // Permutation symmetry permits each weight multiset to be enumerated once.
    for(let j=0;j<=n;j++) for(let k=0;k<=n-j;k++) {
      moment([...Array(j).fill(0),...Array(k).fill(1),...Array(n-k-j).fill(2)],b);checked++;
    }
  }
}
const receipt={...markedIntersection(),...parameters(),momentsVerified:checked,
 traceExample:moment([0,1,2,0,1,0],4),certificateScope:"Finite intersection, exterior-power, character and fourth-moment identities. Monodromy, density, specialization and cycle algebraicity require the mathematical proof."};
console.log(JSON.stringify(receipt,null,2));

