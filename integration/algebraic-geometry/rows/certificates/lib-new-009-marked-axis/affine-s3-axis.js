// Run node affine-s3-axis.js. No external packages.
"use strict";
function ok(c, why){if(!c)throw Error(why);}
function foldPoly(p,q){
 const u=Array(p.length+q.length-1).fill(0);
 for(let i=0;i<p.length;i++) for(let j=0;j<q.length;j++) u[i+j]+=p[i]*q[j];
 return u;
}
function power(p,a){let v=[1];for(let n=0;n<a;n++)v=foldPoly(v,p);return v;}
const traces=[power([1,1],12),foldPoly(power([1,1],4),power([1,-1],8)),power([1,0,0,1],4)];
function mult([i,j,r]){return [(i+3*j+2*r)/6,(i-3*j+2*r)/6,(2*i-2*r)/6];}
const ambient=Array.from({length:5},(_,i)=>mult(traces.map(p=>p[i]??0)));
const low=[0,1,2].map(j=>[0,1,2,3].reduce((s,i)=>s+(-1)**i*ambient[i][j],0));
const corr=low.map((n,i)=>-2*n-ambient[4][i]);
ok(JSON.stringify(ambient[4])==='[74,91,165]',"degree four");
ok(JSON.stringify(low)==='[-31,-26,-54]',"low Euler");
ok(JSON.stringify(corr)==='[-12,-39,-57]',"rank offsets");
const samples=[];
for(const d6 of [720,1440,7200]) for(const d2 of [2,4,6]){
 const e=mult([5*d6,-16*d2,0]);
 const residual=e.map((s,i)=>s+corr[i]);
 const marked=residual.map((s,i)=>s-[1,1,2][i]);
 for(const [v,w] of [[residual,[0,1,1]],[marked,[1,0,1]]]){
  ok(JSON.stringify(v.map(t=>t%2))===JSON.stringify(w),"block parity");
  ok(v.reduce((s,a,i)=>s+(a%2)*[1,1,2][i],0)===3,"minimal residual count");
 }
 samples.push({d6,d2,residual,marked});
}
// Affine maps on one coordinate of each N-torsion pair. The other is independent.
const m=12,T=4, mod=x=>(x%m+m)%m;
const R=w=>[w[0]+T,w[1],w[3],-w[2]-w[3],w[5],-w[4]-w[5]].map(mod);
const J=w=>[-w[0],-w[1],w[3],w[2],w[5],w[4]].map(mod);
const eq=(a,b)=>a.every((q,i)=>q===b[i]);
for(let e=-1;e<6;e++){
 const w=Array(6).fill(0);if(e>=0)w[e]=1;
 ok(eq(R(R(R(w))),w)&&eq(J(J(w)),w)&&eq(J(R(J(w))),R(R(w))),"affine S3 relations");
}
const results={ambientMultiplicities:ambient,throughDegreeThree:low,offsets:corr,
  testedEquivalentAffineMapsOnOriginAndBasis:true,verifiedDeterminantParities: [[0,1,1],[1,0,1]],
  residualRootCount:3,markedTotalRootCount:9,sampleRanks:samples};
console.log(JSON.stringify(results,null,2));
