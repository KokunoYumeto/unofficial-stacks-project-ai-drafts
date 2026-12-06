function enumerateNine(nilFactors) {
  const residues=[0,1,2,3,4,5,6,7,4], v=[0,1,2,3,-4,-3,-2,-1,4], n=[0,2,4,6,0,2,8,6,0];
  const zero=residues.map(()=>0), identity=residues.map((_,i)=>i);
  const generators=[
    [[0,3,6,1,4,7,2,5,8],zero],[residues.map(z=>(1+z)%8),zero],[residues.map(z=>(9-z)%8),zero],
    ...nilFactors.map(b=>[n,v.map(z=>z*b)])
  ];
  const act=(p,s,t)=>s.map((j,i)=>p[j]-p[s[0]]+t[i]);
  const compose=(r,s)=>s.map(j=>r[j]);
  const mod8=x=>(x%8+8)%8;
  const pair=(a,b)=>a.map((x,j)=>x+b[j]);
  const nV=act(v,n,zero), uV=act(v,generators[0][0],zero);
  if(pair(v,nV).join()!==uV.join()||v[1]*uV[2]-v[2]*uV[1]!==-8)throw Error("determinant");
  const points=[zero], index=new Map([[zero.join(),0]]),trans=generators.map(()=>[]);
  const deltas=new Set();
  for(let i=0;i<points.length;i++){
    const p=points[i];if(!p.every((x,j)=>mod8(x-p[1]*residues[j])===0))throw Error("column");
    deltas.add((p[8]-p[4])/8);
    for(let g=0;g<generators.length;g++){const [s,t]=generators[g],q=act(p,s,t),key=q.join();if(!index.has(key)){index.set(key,points.length);points.push(q)} trans[g][i]=index.get(key)}
  }
  const rows=[identity], rowids=new Map([[identity.join(),0]]),rowNext=[], idRow=r=>{const k=r.join();if(!rowids.has(k)){rowids.set(k,rows.length);rows.push(r)}return rowids.get(k)};
  for(let i=0;i<rows.length;i++)rowNext.push(generators.map(([s])=>{const r=compose(rows[i],s);return r.every(x=>x===r[0])?-1:idRow(r)}));
  const pids=[0], rids=[0], parent=[[-1,-1]], seen=new Set([0]);let constEdges=0;
  const uset=new Set(),scalar=new Set();
  for(let i=0;i<pids.length;i++){const r=rows[rids[i]],pt=pids[i],a=residues[r[0]],chi=mod8(residues[r[1]]-a),b=mod8(points[pt][1]);scalar.add([chi,a,b].join());if(chi%2)uset.add(r.join());
    if(!r.every((x,j)=>mod8(residues[x]-a-chi*residues[j])===0))throw Error("row");
    for(let g=0;g<generators.length;g++){const nr=rowNext[rids[i]][g];if(nr<0){constEdges++;continue}const np=trans[g][pt],key=nr*points.length+np;if(!seen.has(key)){seen.add(key);pids.push(np);rids.push(nr);parent.push([i,g])}}
  }
  return {residues,v,n,identity,zero,generators,act,compose,mod8,pointList:points,index,trans,rows,rowids,rowNext,pids,rids,parent,seen,summary:{nilFactors,points:points.length,outside:pids.length,band:9*points.length,order:pids.length+9*points.length,pointEdges:points.length*generators.length,actorEdges:pids.length*generators.length,constantEdges:constEdges,unitRows:uset.size,scalarOutside:scalar.size,delta:[...deltas].sort(),minor:-8}}
}

function checkPrimitive(model,nilFactors){
  const {residues:a,generators,act,compose,mod8,pointList:p,index,trans,rows,rowids,rowNext,pids,rids,summary}=model(nilFactors);
  const dim=3,cols=9,lookup=new Map(pids.map((j,i)=>[rids[i]*p.length+j,i]));
  const parity=a.map(x=>x%2), signs=[1,-1,1,-1,1,-1,1,-1], kvec=P=>{
    const b=P[1],num=-b*(4+signs.reduce((n,s,i)=>n+s*P[i],0));
    if(num%8)throw Error("nonintegral k");
    return a.map((x,i)=>2*b*Number(x%4===2)+(num/8)*parity[i])};
  const K=p.map(kvec),F=p.map(P=>[P[1],(P[8]-P[4])/8,P[1]*(P[8]-P[4])/8]);
  const H=[],Q=[],constH=(A,pid)=>[a.map(x=>-A*F[pid][0]*x),a.map(()=>0),a.map(()=>0)];
  for(let i=0;i<pids.length;i++){const r=rows[rids[i]], j=pids[i], A=a[r[0]], c=mod8(a[r[1]]-A), [b,d]=F[j],eps=+(r[8]!==r[4]),omega=signs.reduce((n,s,k)=>n+s*+(r[k]===8),0); H.push([K[j].map((x,k)=>mod8(c*x-A*b*a[k])),a.map(()=>0),parity.map(pi=>mod8(-c*b*omega*pi))]);Q.push([[c,0,c*d],[0,eps,eps*b],[0,0,c*eps]])}
  let nFeatures=0,nCheck=0,bandActorGP=0;
  for(let g=0;g<generators.length;g++){const [s,t]=generators[g],jgen=index.get(t.join()),gi=lookup.get(rowids.get(s.join())*p.length+jgen),hg=H[gi],matrix=Q[gi],f0=F[jgen];
    for(let j=0;j<p.length;j++)for(let v=0;v<dim;v++){if(mod8(F[trans[g][j]][v]-f0[v]-F[j].reduce((z,k,u)=>z+k*matrix[u][v],0)))throw Error("feature");nFeatures++}
    for(let i=0;i<pids.length;i++){const rr=rows[rids[i]],j=pids[i],nr=rowNext[rids[i]][g],nj=trans[g][j],hp=nr<0?constH(a[rr[s[0]]],nj):H[lookup.get(nr*p.length+nj)],h=H[i],q=Q[i];
      for(let u=0;u<dim;u++)for(let v=1;v<cols;v++){const diff=q[u].reduce((z,w,k)=>z+w*hg[k][v],0)-hp[u][v]+h[u][s[v]]-h[u][s[0]]-(u===0?a[rr[0]]*t[v]:0);if(mod8(diff))throw Error("cochain "+[i,g,u,v,diff]);nCheck++}}
    for(let row=0;row<9;row++)for(let j=0;j<p.length;j++){const A=a[row],nj=trans[g][j],b=F[j][0],bNew=F[nj][0];for(let v=1;v<9;v++){if(mod8(A*(bNew*a[v]-b*(a[s[v]]-a[s[0]])-t[v])))throw Error("band-cochain");bandActorGP++}}
  }
  return {summary,featureCoordinates:nFeatures,outsideCochainCoordinates:nCheck,bandFirstNontrivialCoordinates:bandActorGP};
}

function verifyActionAndImage(factory,nil){
 const {pids,rids,rows,pointList:p,mod8,residues:a,index,trans,rowNext,rowids,generators}=factory(nil),out=new Set,band=new Set,zero=Array.from({length:3},()=>[0,0,0]),M=[],lookup=new Map;
 for(const [i,j] of pids.entries()){
  const r=rows[rids[i]],A=a[r[0]],c=mod8(a[r[1]]-A),b=mod8(p[j][1]),d=(p[j][8]-p[j][4])/8,e=+(r[8]!==r[4]);out.add([c,A,b].join());M.push([[c,0,c*d],[0,e,e*b],[0,0,c*e]]);lookup.set(rids[i]*p.length+j,i);
 }for(const P of p)for(const A of a)band.add([0,A,mod8(P[1])].join());
 let entries=0;for(let g=0;g<generators.length;g++){const [s,t]=generators[g],S=M[lookup.get(rowids.get(s.join())*p.length+index.get(t.join()))];
 for(let i=0;i<pids.length;i++){const nr=rowNext[rids[i]][g],j=trans[g][pids[i]],Z=nr<0?zero:M[lookup.get(nr*p.length+j)],R=M[i];for(let h=0;h<3;h++)for(let k=0;k<3;k++){if(mod8(R[h].reduce((v,z,l)=>v+z*S[l][k],0)-Z[h][k]))throw Error("matrix product");entries++}}}
 const total=[...new Set([...out,...band])];return{nil,image:total.length,bySlope:Array.from({length:8},(_,c)=>total.filter(z=>Number(z[0])===c).length),outsideImage:out.size,bandImage:band.size,overlap:[...band].filter(k=>out.has(k)).length,actionProductEntries:entries}
}

function verifyUniversal(){
 const a=[0,1,2,3,4,5,6,7,4],pi=a.map(x=>x%2),sgn=a.slice(0,8).map(x=>1-2*(x%2)),R=[],ri=new Map();
 const put=(r,c,A)=>{if(ri.has(r.join()))throw Error("duplicate row");ri.set(r.join(),R.length);R.push({r,c,A,eps:+(r[8]===8)-+(r[4]===8),om:sgn.reduce((s,e,i)=>s+e*+(r[i]===8),0)})};
 for(let c=0;c<8;c++)for(let A=0;A<8;A++){const core=a.slice(0,8).map(i=>(A+c*i)%8);if(c%2){for(const v of core[4]===4?[4,8]:[core[4]])put([...core,v],c,A)}
 else{const hits=core.map((v,i)=>v===4?i:-1).filter(i=>i>=0);for(let bit=0;bit<2**hits.length;bit++){const r=core.slice();hits.forEach((k,j)=>r[k]+=4*((bit>>j)&1));put([...r,r[4]],c,A)}}}
 const vzero=a.map(()=>0),add=(P,Q)=>P.map((x,i)=>x+Q[i]), action=(P,r)=>r.map(x=>P[x]-P[r[0]]);
 const E=[a,...Array.from({length:7},(_,k)=>vzero.map((_,i)=>i===k+2?8:0))],stencil=[vzero,...E,...E.map(P=>add(P,P))];
 for(let i=0;i<8;i++)for(let j=0;j<i;j++)stencil.push(add(E[i],E[j]));
 const k=P=>{const b=P[1],u=sgn.reduce((s,e,i)=>s+e*P[i],0),num=-b*(u+4);if(num%8)throw Error("non-integral k");return pi.map((e,i)=>2*b*+(a[i]%4===2)+num/8*e)};
 let covariance=0,polarization=0,pureExtra=0,hc=0,products=0;
 for(const S of R){const {r,c,A,om}=S;
  for(const P of stencil){const Z=action(P,r),h=k(P),hz=k(Z);for(let i=1;i<9;i++){if((h[r[i]]-h[r[0]]-c*hz[i]+c*A*P[1]*a[i])%4)throw Error('covariance');covariance++}}
  if(c===2||c===6)for(const P of E){const Z=action(P,r),hz=k(Z),d=(P[8]-P[4])/8;
   for(const Q of E){const hq=k(Q),hs=k(add(Q,Z));for(let i=1;i<9;i++){if((hs[i]-hq[i]-hz[i]-d*Q[1]*om*pi[i])%2)throw Error('polarization');polarization++}}}
  if(c%2===0)for(const d of [1,2]){const Z=action(vzero.map((_,i)=>i===8?8*d:0),r);for(const Q of stencil){const hq=k(Q),hs=k(add(Q,Z));for(let i=1;i<9;i++){if((c*(hs[i]-hq[i])+c*d*Q[1]*om*pi[i])%8)throw Error("extra");pureExtra++}}}}
 for(const t of R)for(const s of R){const row=s.r.map(i=>t.r[i]),u=R[ri.get(row.join())];if(!u||u.c!==t.c*s.c%8||u.A!==(t.A+t.c*s.A)%8||u.eps!==t.eps*s.eps)throw Error('row product');products++;
 const bd=[];if(t.c%2===0)bd.push([1,0]);if(s.c%2===0)bd.push([0,1]);for(const [B,D] of bd)for(let i=1;i<9;i++){const hs=-s.c*D*s.om*pi[i],hu=-u.c*(D+s.c*B)*u.om*pi[i],tr=-t.c*B*t.om*(pi[s.r[i]]-pi[s.r[0]]);if((t.c*t.eps*hs-hu+tr)%8)throw Error("hc");hc++}}
 return {rowMaps:R.length,rowProducts:products,latticeStencil:stencil.length,covariance,polarization,pureExtra,hc};
}

const results=[...[[0,1],[0,1,2,4]].map(f=>checkPrimitive(enumerateNine,f)),...[[0,1],[0,1,2,4]].map(f=>verifyActionAndImage(enumerateNine,f)),verifyUniversal()];
console.log(JSON.stringify(results,null,2));
