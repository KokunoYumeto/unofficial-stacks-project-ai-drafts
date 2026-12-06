// Replay the projective group and its folded triangular map over F_13.
// Run with node verify_fold.js. Inputs are the four printed projective matrices.
function verifyFold() {
 const p=13, I=[1,0,0,1], x=[0,1,12,0], y=[1,2,5,11], a=[1,10,5,12], h=[1,7,7,12];
 const eq=(v,w)=>v.join()===w.join(), mod=n=>((n%p)+p)%p;
 function assert(k){if(!k)throw new Error('failed finite invariant');}
 function norm(v){v=v.map(mod);let k=v.find(q=>q);assert(k);let j=1;while(k*j%p!==1)j++;return v.map(n=>j*n%p);}
 function mul(u,v){return norm([u[0]*v[0]+u[1]*v[2],u[0]*v[1]+u[1]*v[3],u[2]*v[0]+u[3]*v[2],u[2]*v[1]+u[3]*v[3]]);}
 const inv=v=>norm([v[3],-v[1],-v[2],v[0]]), z=inv(mul(x,y));
 const members=[I], seen=new Set([I.join()]);
 for(let k=0;k<members.length;k++)for(const b of [x,y]){const v=mul(members[k],b),s=v.join();if(!seen.has(s)){seen.add(s);members.push(v);}}
 const U=[I];while(!eq(mul(U.at(-1),z),I)){U.push(mul(U.at(-1),z));assert(U.length<9);}
 assert(members.length===1092&&U.length===7);
 function coset(v){return U.map(u=>mul(v,u).join()).sort()[0];}
 const keys=[],index=new Map(), reps=[];
 for(const g of members){let k=coset(g);if(!index.has(k)){index.set(k,keys.length);keys.push(k);reps.push(g);}}
 const vid=g=>index.get(coset(g)), canon=vs=>vs.slice().sort((a,b)=>a-b).join(',');
 const es=new Set(),fs=new Set();
 for(const g of members){es.add(canon([vid(g),vid(mul(g,x))]));fs.add(canon([vid(g),vid(mul(g,y)),vid(mul(mul(g,y),y))]));}
 const edges=Array.from(es,s=>s.split(',').map(Number)),faces=Array.from(fs,s=>s.split(',').map(Number));
 const lambda=reps.map(g=>vid(mul(g,a)));
 const neighbors=reps.map(()=>[]);
 edges.forEach(([v,w])=>{neighbors[v].push(w);neighbors[w].push(v);assert(!es.has(canon([lambda[v],lambda[w]])));});
 let sphere;
 for(let k=0;k<reps.length;k++){assert(lambda[k]!==k&&lambda[lambda[k]]===k);
 const layer=new Map([[k,0]]),queue=[k];
 for(let j=0;j<queue.length;j++){let q=queue[j];for(let w of neighbors[q])if(!layer.has(w)){layer.set(w,layer.get(q)+1);queue.push(w);}}
 const ns=[];for(let d of layer.values())ns[d]=(ns[d]||0)+1;
 assert(eq(ns,[1,7,21,56,63,8])&&layer.get(lambda[k])===5);sphere=ns;}
 const folded=Array.from(new Set(lambda.map((w,i)=>Math.min(w,i)))).sort((a,b)=>a-b);
 const fi=new Map(folded.map((v,i)=>[v,i])),fold=v=>fi.get(Math.min(v,lambda[v]));
 const E=edges.map(v=>v.map(fold)),F=faces.map(v=>v.map(fold));
 assert(folded.length===78&&new Set(E.map(canon)).size===546&&new Set(F.map(canon)).size===364);
 const flags=[],eid=new Map(E.map((e,i)=>[canon(e),i])),fid=new Map(F.map((f,i)=>[canon(f),i]));
 for(const [i,f] of F.entries()){assert(new Set(f).size===3);for(let j=0;j<3;j++){let v=f[j],u=f[(j+1)%3],k=eid.get(canon([v,u]));assert(k!==undefined);flags.push([v,k,i],[u,k,i]);}}
 let links=[];
 for(let v=0;v<78;v++){const graph=new Map();for(const f of F)if(f.includes(v)){let [q,r]=f.filter(w=>w!==v);for(const [j,k] of [[q,r],[r,q]]){if(!graph.has(j))graph.set(j,[]);graph.get(j).push(k);}}
 const un=new Set(graph.keys()),counts=[];while(un.size){let v=[...un][0],fr=[v];un.delete(v);for(let j=0;j<fr.length;j++)for(let k of graph.get(fr[j]))if(un.delete(k))fr.push(k);counts.push(fr.length);}
 assert(eq(counts,[7,7])&&[...graph.values()].every(a=>a.length===2));links=counts;}
 const idperm=folded.map((v,i)=>i), fp=g=>fold(vid(g)), lx=folded.map(v=>fp(mul(x,reps[v]))),ly=folded.map(v=>fp(mul(y,reps[v]))),r=folded.map(v=>fp(mul(mul(mul(h,reps[v]),inv(h)),x)));
 const compose=(a,b)=>b.map(v=>a[v]);
 function group(gs){const ops=[idperm],s=new Set([idperm.join()]);for(let i=0;i<ops.length;i++)for(let q of gs){let w=compose(q,ops[i]),k=w.join();if(!s.has(k)){s.add(k);ops.push(w);}}return ops;}
 const H=group([lx,ly,r]),J=group([compose(r,ly),compose(r,lx)]);
 const base=fold(vid(I));const orbit=new Set();const f0=flags[0];
 for(let g of H){const edge=eid.get(canon(E[f0[1]].map(v=>g[v]))),face=fid.get(canon(F[f0[2]].map(v=>g[v])));assert(edge!==undefined&&face!==undefined);orbit.add([g[f0[0]],edge,face].join());}
 const stab=H.filter(q=>q[base]===base).length;
 const rankmove=new Map();for(let k=0;k<3;k++)for(let i=0;i<flags.length;i++){let j=k+':'+flags[i].filter((_,s)=>s!==k).join();if(!rankmove.has(j))rankmove.set(j,[]);rankmove.get(j).push(i);}
 assert(Array.from(rankmove.values()).every(xs=>xs.length===2));
 const hist=new Set([0]),q=[0];for(let i=0;i<q.length;i++)for(let k=0;k<3;k++){let key=k+':'+flags[q[i]].filter((_,s)=>s!==k).join();for(let id of rankmove.get(key))if(!hist.has(id)){hist.add(id);q.push(id);}}
 assert(H.length===2184&&J.length===14&&stab===28&&orbit.size===2184&&q.length===2184);
 return {rotationGroup:members.length,originalVertices:keys.length,edges:E.length,triangles:F.length,spheres:sphere,pairDistance:5,foldedVertices:folded.length,ordinaryLinkCycles:links,flagOrbit:orbit.size,connectedFlags:q.length,vertexStabilizer:stab,complementarySubgroup:J.length};}
if(typeof module==='object'&&module.exports)console.log(JSON.stringify(verifyFold(),null,2));
