"use strict";
// Primitive character sums for the two rank-one class-group witnesses at p=269.
const p=269, order=p-1, q=p*p, liftI=58724;
const mod=(x,m)=>(x%m+m)%m;
function pow(x,n,m){let y=1;x=mod(x,m);while(n){if(n%2)y=y*x%m;x=x*x%m;n=Math.floor(n/2);}return y;}
function inv(x,m){let a=m,b=mod(x,m),c=0,d=1;while(b){const v=Math.floor(a/b);[a,b]=[b,a-v*b];[c,d]=[d,c-v*d];}if(a!==1)throw Error("nonunit");return mod(c,m);}
const tau=Array.from({length:p},(_,a)=>Array.from({length:order},(_,j)=>pow(pow(a,p,q),j,q)));
const labels=[
 {name:'1',f:1,k:0,c4:0,c8:0}, {name:'chi_-4',f:4,k:0,c4:1,c8:0},
 {name:'chi_8',f:8,k:0,c4:0,c8:1},{name:'chi_-8',f:8,k:0,c4:1,c8:1},
 {name:'phi',f:16,k:1,c4:0,c8:0},{name:'phi^-1',f:16,k:3,c4:0,c8:0},
 {name:'phi chi_-4',f:16,k:1,c4:1,c8:0},{name:'phi^-1 chi_-4',f:16,k:3,c4:1,c8:0}];
const phi=new Map();
for(let s=0;s<2;s++)for(let k=0;k<4;k++)
 phi.set(mod((s?-1:1)*pow(5,k,16),16),mod((s?-1:1)*pow(-liftI,k,q),q));
function character(a,l,b,reverse){
 if(l.f>1 && a%2===0 || b && a%3===0)return 0;
 let v=l.k?pow(phi.get(mod(a,16)),reverse?4-l.k:l.k,q):1;
 if(l.c4&&a%4===3)v=-v;
 if(l.c8&&[3,5].includes(mod(a,8)))v=-v;
 if(b&&mod(a,3)===2)v=-v;
 return mod(v,q);
}
function compute(l){
 const moments=new Map();
 function B(e,b,reverse){
   e=mod(e,order);const f=l.f*(b?3:1);
   if(!e){let s=0;for(let a=1;a<=f;a++)s=(s+a*character(a,l,b,reverse))%q;return s%p*inv(f,p)%p;}
   const key=b+":"+reverse;
   if(!moments.has(key)){const m=Array(p).fill(0);
     for(let a=1;a<=f*p;a++)if(a%p)m[a%p]=(m[a%p]+a*character(a,l,b,reverse))%q;
     moments.set(key,m);}
   const m=moments.get(key);
   let s=0;for(let k=1;k<p;k++)s=(s+m[k]*tau[k][e])%q;
   if(s%p)throw Error("unexpected p-adic pole for "+l.name+", "+e);
   return (s/p)*inv(f,p)%p;
 }
 const omit=[],prod=[1,1],prodIndividual=[1,1];
 for(let r=0;r<order;r++){
   const v=[0,1].map(b=>{
     const parity=(l.k+l.c4+b+r)%2;
     // alpha=1 descends to Q; alpha=omega has -p B_(1,omega^-1)=1 mod p.
     if(!b&&l.name==='1'&&(r===0||r===order-1))return 1;
     return parity?B(r,b,true):B(-r-1,b,false);
   });
   for(let b=0;b<2;b++)if(v[b])prodIndividual[b]=prodIndividual[b]*v[b]%p;
   if(v.includes(0))omit.push(r);
   else for(let b=0;b<2;b++)prod[b]=prod[b]*v[b]%p;
 }
 return {name:l.name,omit,prod,prodIndividual};
}
function main(){if(liftI*liftI%q!==q-1)throw Error("wrong fourth root");return labels.map(compute);}

const rows=main();const a=[[],[],[],[89,92,99,168,175,178],[243,248],[19,24],[11,60,229],[38,207,256]],b=[[103,30],[225,144],[117,81],[207,143],[132,81],[132,81],[230,67],[230,67]];rows.forEach((r,i)=>{if(JSON.stringify(r.omit)!==JSON.stringify(a[i]) || JSON.stringify(r.prod)!==JSON.stringify(b[i]))throw Error("primitive witness mismatch");});console.log(JSON.stringify(rows,null,2));
