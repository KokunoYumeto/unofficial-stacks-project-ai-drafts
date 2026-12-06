// Necessary two-cover conditions using the quadratic subfield of each branch field.
'use strict'
const spec={29:{A:[10,11,2,2],B:[2,3,2,0],unit:[2,1],two:[[2,0]]},
41:{A:[-31,-42,-12,4,2],B:[5,6,2,0,0],unit:[27,10],two:[[3,1],[4,-1]]}}
const mod=(a,q)=>((a%q)+q)%q
function mul(x,y,c){return [x[0]*y[0]+c*x[1]*y[1],x[0]*y[1]+x[1]*y[0]+x[1]*y[1]]}
function norm(x,c){return x[0]*x[0]+x[0]*x[1]-c*x[1]*x[1]}
function conj([a,b]){return [a+b,-b]}
function primeFactor(q,c){
 for(let b=0;b<=100;b++)for(let a=-1500;a<=1500;a++)if(Math.abs(norm([a,b],c))===q)return [a,b]
 throw Error('No small prime generator '+q)
}
function candidates(p,D){
 const s=spec[p],c=(p-1)/4,q=-D,pi=primeFactor(q,c)
 const gs=[[-1,0],s.unit,...s.two,[-1,2],pi,conj(pi)].map(x=>x.map(BigInt))
 let Z=[[1n,0n]];for(let g of gs)Z.push(...Z.map(x=>mul(x,g,BigInt(c))))
 function isSquare(n){if(n<0n)return false;let x=n;if(x===0n)return true;let y=(x+1n)/2n;while(y<x){x=y;y=(x+n/x)/2n}return x*x===n}
 return Z.filter(u=>{let t=norm(u,BigInt(c))*BigInt(D);return isSquare(t)})
}
function local(p,D,C,m,ell){
 const s=spec[p],c=(p-1)/4,n=s.A.length-1
 const canon=x=>x.map(t=>mod(t,m)),key=([a,b])=>a*m+b
 const P=s.A.map((a,i)=>[(a-s.B[i])/2,s.B[i]])
 const sq=[]
 for(let u=0;u<m;u++)for(let v=0;v<m;v++)sq.push(canon(mul([u,v],[u,v],c)))
 const uniq=Array.from(new Map(sq.map(x=>[key(x),x])).values())
 function evalPoly(a,rec){
   let x=[0,0];const co=rec?P.slice().reverse():P
   for(let i=n;i>=0;i--)x=[mod(x[0]*a+co[i][0],m),mod(x[1]*a+co[i][1],m)]
   return x
 }
 const units=n%2?Array.from({length:m},(_,i)=>i).filter(x=>x%ell!==0):[1]
 const vals=new Set()
 for(const reverse of [false,true]){
   for(let a=0;a<m;a+=reverse?ell:1){
     const x=evalPoly(a,reverse)
     for(let unit of units)vals.add(key(canon([x[0]*unit,x[1]*unit])))
   }
 }
 return C.filter(o=>{
   const t=o.map(x=>Number((x%BigInt(m)+BigInt(m))%BigInt(m)))
   return uniq.some(s=>vals.has(key(canon(mul(t,s,c)))))
 })
}
function run(cases){let out={};for(const p of [29,41])for(const D of cases[p]){
 let C=candidates(p,D);const counts=[['norm',C.length]]
 for(const [modulus,ell] of [[8,2],[32,2],[p,p],[-D,-D],[3,3],[5,5],[7,7],[11,11],[13,13],[17,17],[19,19],[23,23],[64,2]]){
   if(!C.length)break
   C=local(p,D,C,modulus,ell);counts.push([modulus,C.length])
 }
 out[p+','+D]={counts}
}return out}
if(typeof module==='object'&&require.main===module){
 const cases=JSON.parse(require('node:fs').readFileSync(process.argv[2],'utf8'))
 console.log(JSON.stringify(run(cases),null,2))
}

