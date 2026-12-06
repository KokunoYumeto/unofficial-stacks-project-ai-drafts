// Check polynomial invariants as formal coefficients, including nonreduced rings.
'use strict'
const assert = require('node:assert/strict')
function mod(value, q) { return ((value % q) + q) % q }
function monomials(m) {
  const pairs = [[0, 0]]
  for (let i = 1; i <= m; i++) pairs.push([0, i])
  for (let i = 1; i <= m; i++) {
    for (let j = i; j <= m; j++) pairs.push([i, j])
  }
  return pairs
}
function representationSystem(m, b, q) {
  const basis = monomials(m)
  const index = new Map(basis.map(([i,j], k) => [i*(m+1)+j,k]))
  const system = []
  for (let s = 0; s < m; s++) {
    const linear = Array.from({length:m+1},(_,i) =>
      Array.from({length:m+1},(_,j) => Number(i===j)))
    linear[s+1][s+1] = -1
    if (s===0) linear[1][0]=1
    else linear[s+1][s]=1
    if (s+1<m) linear[s+1][s+2]=b[s]
    const change = basis.map(()=>Array(basis.length).fill(0))
    for (let k=0;k<basis.length;k++) {
      const [i,j]=basis[k]
      change[k][k]--
      for (let u=0;u<=m;u++) for (let v=0;v<=m;v++) {
        const key=Math.min(u,v)*(m+1)+Math.max(u,v)
        change[index.get(key)][k]+=linear[i][u]*linear[j][v]
      }
    }
    system.push(...change.map(row=>row.map(x=>mod(x,q))))
  }
  const f=Array(basis.length).fill(0)
  f[index.get(1)]=q-1
  let c=1
  for (let i=1;i<=m;i++) {
    f[index.get(i*(m+1)+i)]=c
    if(i<m) { c=mod(c*b[i-1],q); f[index.get(i*(m+1)+i+1)]=mod(-c,q) }
  }
  assert(system.every(row=>mod(row.reduce((a,v,i)=>a+v*f[i],0),q)===0))
  return system
}
// Unit pivots can be eliminated over Z/p^e. Once entries all lie in pR,
// the residual system reduces to p times a system over Z/p^(e-1).
function kernelSize(A,columns,p,q) {
  if(q===1 || columns===0) return 1n
  if(A.length===0) return BigInt(q)**BigInt(columns)
  let i=-1,j=-1
  for(let k=0;k<A.length&&i<0;k++) for(let l=0;l<columns;l++) {
    if(A[k][l]%p!==0) {i=k;j=l;break}
  }
  if(i===-1){
    return BigInt(p)**BigInt(columns)*kernelSize(A.map(row=>row.map(x=>x/p)),columns,p,q/p)
  }
  let inverse=1
  while(mod(A[i][j]*inverse,q)!==1) inverse++
  const pivot=A[i]
  const smaller=A.filter((_,k)=>k!==i).map(row=>{
    const factor=row[j]*inverse
    return row.map((v,k)=>mod(v-factor*pivot[k],q)).filter((_,k)=>k!==j)
  })
  return kernelSize(smaller,columns-1,p,q)
}
function parameterLists(m, q) {
  let current=[[]]
  for(let i=1;i<m;i++) current=current.flatMap(w=>Array.from({length:q},(_,j)=>[...w,j]))
  return current
}
function verify() {
  const receipts=[]
  for(const [p,q] of [[2,2],[3,3],[2,4],[5,5],[2,8],[3,9]]) {
    let cases=0
    for(let m=2;m<=(q<=5?4:3);m++) {
      for(const b of parameterLists(m,q)) {
        const A=representationSystem(m,b,q)
        assert.equal(kernelSize(A,A[0].length,p,q),BigInt(q*q))
        cases++
      }
    }
    receipts.push({characteristic:q,cases,expectedInvariantCount:q*q})
  }
  return receipts
}
if(typeof module==='object'&&require.main===module) console.log(JSON.stringify(verify(),null,2))

