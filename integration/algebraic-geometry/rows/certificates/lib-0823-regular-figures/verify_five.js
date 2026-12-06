// Exhaustive weak-incidence check in characteristic five, in graph coordinates.
function verifyFive(){
 const mod=x=>(x%5+5)%5,norm=(a,b)=>mod(a*a+a*b+b*b),key=(a,b)=>5*mod(a)+mod(b),decode=i=>[Math.floor(i/5),i%5],canon=a=>[...a].sort((a,b)=>a-b).join();
 const qs=Array.from({length:25},(_,i)=>i),moves=[[1,0],[0,1],[-1,1],[-1,0],[0,-1],[1,-1]],faces=qs.map(i=>{const [a,b]=decode(i);return moves.map(([x,y])=>key(x+a,y+b));});
 const edges=qs.flatMap(i=>qs.slice(i+1).filter(j=>{let [a,b]=decode(i),[c,d]=decode(j);return norm(a-c,b-d)===1;}).map(j=>[i,j]));
 const fs=new Map(faces.map((f,i)=>[canon(f),i])),es=new Map(edges.map((e,i)=>[canon(e),i]));const assert=a=>{if(!a)throw Error('invalid F5 flag');};
 assert(faces.length===25&&fs.size===25&&edges.length===75);
 const gs=[(u,v)=>[1-u-v,v],(u,v)=>[-u,u+v],(u,v)=>[u+v,-v]].map(f=>qs.map(i=>key(...f(...decode(i)))));
 const comp=(a,b)=>b.map(i=>a[i]);let ops=[qs],known=new Set([qs.join()]);for(let i=0;i<ops.length;i++)for(let g of gs){let f=comp(g,ops[i]);if(!known.has(f.join())){known.add(f.join());ops.push(f);}}assert(ops.length===300);
 const flags=[];for(let [i,f] of faces.entries())for(let [j,e] of edges.entries())if(e.every(k=>f.includes(k)))for(let v of e)flags.push([v,j,i]);
 assert(flags.length===300);let f0=flags[0],active=new Set();for(let g of ops){const v=g[f0[0]],e=es.get(canon(edges[f0[1]].map(k=>g[k]))),f=fs.get(canon(faces[f0[2]].map(k=>g[k])));assert(e!==undefined&&f!==undefined);active.add([v,e,f].join());}assert(active.size===300);
 for(let a of qs){const graph=new Map();for(let [v,e,f] of flags)if(v===a){let w=75+f;if(!graph.has(e))graph.set(e,[]);if(!graph.has(w))graph.set(w,[]);graph.get(e).push(w);graph.get(w).push(e);}
 const rem=new Set(graph.keys()),ss=[];while(rem.size){let q=[[...rem][0]];rem.delete(q[0]);for(let i=0;i<q.length;i++){assert(graph.get(q[i]).length===2);for(let k of graph.get(q[i]))if(rem.delete(k))q.push(k);}ss.push(q.length);}assert(ss.join()==='6,6');}
 const st=ops.filter(g=>g[0]===0),vgroup=[qs],vseen=new Set([qs.join()]);for(let i=0;i<vgroup.length;i++)for(let h of gs.slice(1)){let g=comp(h,vgroup[i]);if(!vseen.has(g.join())){vseen.add(g.join());vgroup.push(g);}}
 assert(st.length===12&&vgroup.length===6);return {vertices:25,edges:75,faces:25,flags:300,group:ops.length,geometricVertexStabilizer:12,rankChangeVertexSubgroup:6,linePlaneResidue:[6,6]};}
if(typeof module==='object'&&module.exports)console.log(JSON.stringify(verifyFive(),null,2));
