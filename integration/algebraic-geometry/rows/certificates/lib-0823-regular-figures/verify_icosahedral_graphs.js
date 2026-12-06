// Reconstruct the two icosahedral graphs directly over F4 and F5.
'use strict'
const assert=require('node:assert/strict')
const F4={
  q:4,add:(a,b)=>a^b,neg:a=>a,
  mul(a,b){let c=0;while(b){if(b&1)c^=a;b>>=1;a<<=1;if(a&4)a^=7}return c}
}
const F5={q:5,add:(a,b)=>(a+b)%5,neg:a=>(5-a)%5,mul:(a,b)=>(a*b)%5}
function dot(F,a,b,c,d){return F.add(F.mul(a,b),F.mul(c,d))}
function det(F,M){return dot(F,M[0],M[3],F.neg(M[1]),M[2])}
function matmul(F,M,N){
  return [dot(F,M[0],N[0],M[1],N[2]),dot(F,M[0],N[1],M[1],N[3]),
    dot(F,M[2],N[0],M[3],N[2]),dot(F,M[2],N[1],M[3],N[3])]
}
function inv(F,M){
  let u=1;while(F.mul(u,det(F,M))!==1)u++
  return [M[3],F.neg(M[1]),F.neg(M[2]),M[0]].map(x=>F.mul(x,u))
}
function matrices(F){
  let result=[]
  for(let a=0;a<F.q;a++)for(let b=0;b<F.q;b++)
    for(let c=0;c<F.q;c++)for(let d=0;d<F.q;d++)result.push([a,b,c,d])
  return result
}
function graphProfile(g){
  const vertices=g.map((_,i)=>i)
  let triangles=0
  for(let i of vertices)for(let j of vertices.filter(j=>j>i&&g[i][j]))
    for(let k of vertices.filter(k=>k>j&&g[i][k]&&g[j][k]))triangles++
  let automorphisms=0
  function extend(image,used){
    const i=image.length
    if(i===vertices.length){automorphisms++;return}
    for(let j of vertices)if(!used.has(j)&&image.every((b,a)=>g[i][a]===g[j][b])){
      used.add(j);image.push(j);extend(image,used);image.pop();used.delete(j)
    }
  }
  extend([],new Set())
  const nEdges=g.flat().filter(Boolean).length/2
  for(let i of vertices){
    const neighbors=vertices.filter(j=>g[i][j])
    assert.equal(neighbors.length,5)
    for(let j of neighbors)assert.equal(neighbors.filter(k=>g[j][k]).length,2)
  }
  assert.equal(nEdges,30);assert.equal(triangles,20);assert.equal(automorphisms,120)
  return {vertices:vertices.length,edges:nEdges,triangles,automorphisms}
}
function actionSize(F,points,action,filter){
  const keys=new Map(points.map((p,i)=>[String(p),i]))
  const perms=new Set()
  for(const M of matrices(F).filter(filter)){
    const p=points.map(x=>keys.get(String(action(M,x))))
    assert(!p.includes(undefined));perms.add(String(p))
  }
  return perms.size
}
function verify(){
  const trace=M=>F4.add(M[0],M[3])
  const points4=matrices(F4).filter(M=>trace(M)===1&&det(F4,M)===2)
  const pair4=(x,y)=>trace(matmul(F4,x,y))
  const stats4=[2,3].map(value=>graphProfile(points4.map((x,i)=>points4.map((y,j)=>i!==j&&pair4(x,y)===value))))
  const rotations4=actionSize(F4,points4,(M,x)=>matmul(F4,matmul(F4,M,x),inv(F4,M)),M=>det(F4,M)===1)
  assert.equal(rotations4,60)
  for(let x of points4){
    let anti=[x[0]^1,x[1],x[2],x[3]^1]
    let off=points4.filter(y=>String(y)!==String(x)&&![2,3].includes(pair4(x,y)))
    assert.equal(String(off),String(anti))
  }
  const norm=(x,y)=>5*x+y<5*((5-x)%5)+(5-y)%5?[x,y]:[(5-x)%5,(5-y)%5]
  const points5=[]
  for(let x=0;x<5;x++)for(let y=0;y<5;y++)if((x||y)&&String([x,y])===String(norm(x,y)))points5.push([x,y])
  const stats5=[[1,4],[2,3]].map(values=>graphProfile(points5.map(a=>points5.map(b=>values.includes(det(F5,[...a,...b]))))))
  function action(M,[x,y]){return norm(dot(F5,M[0],x,M[1],y),dot(F5,M[2],x,M[3],y))}
  const pairAction=actionSize(F5,points5,action,M=>det(F5,M)!==0)
  const singleAction=actionSize(F5,points5,action,M=>[1,4].includes(det(F5,M)))
  assert.equal(pairAction,240);assert.equal(singleAction,120)
  return {characteristicTwo:{graphs:stats4,rotationOrder:rotations4},
          characteristicFive:{graphs:stats5,graphAction:singleAction,unorderedPairAction:pairAction}}
}
if(typeof module==='object'&&require.main===module)console.log(JSON.stringify(verify(),null,2))

