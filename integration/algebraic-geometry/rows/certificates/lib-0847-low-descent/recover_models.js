// Recover each normalized monic integer polynomial from published simple-root
// residues and derivatives at many primes. Then test all unused congruences.
'use strict'
function mod(a,p){return (a%p+p)%p}
function dot(a,b){return a.reduce((s,x,i)=>s+x*b[i],0)}
function gram(B){
  const star=[],norm=[],mu=[]
  for(let i=0;i<B.length;i++){
    let x=B[i].slice();const row=[]
    for(let j=0;j<i;j++){
      row[j]=dot(B[i],star[j])/norm[j]
      x=x.map((v,k)=>v-row[j]*star[j][k])
    }
    star.push(x);norm.push(dot(x,x));mu.push(row)
  }
  return {norm,mu}
}
function reduce(B){
  let k=1
  while(k<B.length){
    for(let j=k-1;j>=0;j--){
      const n=Math.round(gram(B).mu[k][j])
      if(n) B[k]=B[k].map((v,i)=>v-n*B[j][i])
    }
    const {norm,mu}=gram(B)
    if(norm[k]>=(0.75-mu[k][k-1]**2)*norm[k-1])k++
    else{[B[k],B[k-1]]=[B[k-1],B[k]];k=Math.max(k-1,1)}
  }
  if(B.some(r=>r.some(z=>!Number.isSafeInteger(z))))throw Error('lattice precision')
  return B
}
function addCongruence(B,eq,p){
  const t=B.map(r=>mod(dot(r,eq),p)),j=t.findIndex(x=>x!==0)
  if(j<0)return B
  let inv=1;while(mod(inv*t[j],p)!==1)inv++
  const pivot=B[j]
  const next=B.map((r,i)=>i===j?r.map(v=>v*p):r.map((v,k)=>v-mod(t[i]*inv,p)*pivot[k]))
  return reduce(next)
}
function recover(degree,records){
  let B=Array.from({length:degree+1},(_,i)=>Array.from({length:degree+1},(_,j)=>Number(i===j)))
  let used=0
  const constraints=records.map(({q,x,d})=>{
    let pow=1,prev=0;const ev=[],der=[]
    for(let j=0;j<=degree;j++){ev.push(pow);der.push(mod(j*prev,q));prev=pow;pow=mod(pow*x,q)}
    der[degree]=mod(der[degree]-d,q)
    return {q,ev,der}
  })
  for(const{q,ev,der} of constraints){
    B=addCongruence(B,ev,q);B=addCongruence(B,der,q);used++
    for(const r of B){
      if(Math.abs(r[degree])!==1)continue
      const coefficients=r.map(v=>v*r[degree])
      if(constraints.every(({q,ev,der})=>mod(dot(coefficients,ev),q)===0&&mod(dot(coefficients,der),q)===0))
        return {coefficients,used,verified:constraints.length}
    }
  }
  throw Error('insufficient data')
}
function run(records){const answer={};for(const [p,degree]of [[29,6],[41,8]])answer[p]=recover(degree,records[p]);return answer}
if(typeof module==='object'&&require.main===module){
  const fs=require('node:fs'),records=JSON.parse(fs.readFileSync(process.argv[2],'utf8'))
  console.log(JSON.stringify(run(records),null,2))
}

