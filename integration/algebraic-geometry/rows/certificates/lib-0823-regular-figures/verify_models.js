// Exact affine flag and integral ideal tests for the nine printed parameter pairs.
// Run with node verify_models.js. Ring elements are the two coefficients of u+v*t, t^2=1-t.
function verifyModels(){
 const P=(a=0,b=0)=>[a,b],add=(a,b)=>P(a[0]+b[0],a[1]+b[1]),neg=a=>P(-a[0],-a[1]),sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>P(a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]-a[1]*b[1]);
 const one=P(1),zero=P(),T=P(0,1),U=P(-1,-1),n=P(-1),col=(M,j)=>M.map(r=>r[j]),dot=(v,w)=>v.reduce((s,x,i)=>add(s,mul(x,w[i])),zero);
 function matrix(M,N){return M.map(r=>[0,1,2,3].map(j=>dot(r,col(N,j))));}
 const I=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>P(+(i===j))));
 const iszero=a=>a[0]===0&&a[1]===0,nonzero=xs=>xs.some(p=>!iszero(p));
 function minors2(A,B){const x=[];for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++)x.push(sub(mul(A[i],B[j]),mul(A[j],B[i])));return x;}
 function minors3(A,B,C){const x=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)for(let k=j+1;k<4;k++)x.push(add(sub(mul(A[i],sub(mul(B[j],C[k]),mul(B[k],C[j]))),mul(A[j],sub(mul(B[i],C[k]),mul(B[k],C[i])))),mul(A[k],sub(mul(B[i],C[j]),mul(B[j],C[i])))));return x;}
 function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b){[a,b]=[b,a%b]}return a;}
 const assert=b=>{if(!b)throw Error('failed integral certificate');};
 const cases=[['tetrahedron',n,n,4,6,4,24,6,55],['cube',zero,n,8,12,6,48,9,253],['octahedron',n,zero,6,12,8,48,9,253],['icosahedron',n,T,12,30,20,120,15,1711],['dodecahedron',T,n,20,30,12,120,15,1711],['great icosahedron',n,U,12,30,20,120,15,1711],['great stellated dodecahedron',U,n,20,30,12,120,15,1711],['great dodecahedron',T,U,12,30,12,120,9,1251],['small stellated dodecahedron',U,T,12,30,12,120,9,1251]];
 let results=[];
 for(const [name,a,b,nv,ne,nf,group,diam,total] of cases){const golden=a[1]!==0||b[1]!==0;
 const s0=[[n,a,a,one],[zero,one,zero,zero],[zero,zero,one,zero],I[3]], s1=[[zero,one,neg(add(one,b)),zero],[one,zero,add(one,b),zero],[zero,zero,one,zero],I[3]],s2=[I[0],I[2],I[1],I[3]];
 const xy=matrix(s0,s1),faceTrace=add(xy[0][0],xy[1][1]);assert(faceTrace.join()===a.join());
 const mats=[I],invs=[I],depth=[0],seen=new Set([I.join()]);
 for(let i=0;i<mats.length;i++)for(const s of [s0,s1,s2]){const g=matrix(s,mats[i]),id=g.join();if(seen.has(id))continue;seen.add(id);mats.push(g);invs.push(matrix(invs[i],s));depth.push(depth[i]+1);assert(mats.length<=group);}
 assert(mats.length===group&&Math.max(...depth)===diam);
 const points=[],planes=[],lines=[],flags=new Set();
 function obj(L,x,get,projective){for(let j=0;j<L.length;j++){const y=get(L[j]);if(projective?!nonzero(minors2(get(x),y)):get(x).join()===y.join())return j;}L.push(x);return L.length-1;}
 for(let i=0;i<mats.length;i++){const g=mats[i],u=col(g,0),v=col(g,3),w=minors2(u,v);
 const pid=obj(points,v,x=>x,false),eid=obj(lines,{u,v,w},x=>x.w,true),fid=obj(planes,invs[i][2],x=>x,true);flags.add([pid,eid,fid].join());}
 assert(points.length===nv&&lines.length===ne&&planes.length===nf&&flags.size===group);
 const counts=[0,0,0,0,0,0],types=[];
 function test(vals,type){if(!nonzero(vals))return true;
 let d=0;if(!golden){for(const [u,v] of vals){assert(v===0);d=gcd(d,u);}}
 else{const vv=vals.flatMap(([u,v])=>[[u,v],[v,u-v]]);for(let j=0;j<vv.length;j++)for(let k=j+1;k<vv.length;k++)d=gcd(d,vv[j][0]*vv[k][1]-vv[j][1]*vv[k][0]);}
 assert(d===1);counts[type]++;return false;}
 for(let i=0;i<nv;i++)for(let j=i+1;j<nv;j++)assert(!test(points[i].map((u,k)=>sub(u,points[j][k])),0));
 for(let i=0;i<ne;i++)for(let j=i+1;j<ne;j++)assert(!test(minors2(lines[i].w,lines[j].w),1));
 for(let i=0;i<nf;i++)for(let j=i+1;j<nf;j++)assert(!test(minors2(planes[i],planes[j]),2));
 const ve=points.map(P=>lines.map(E=>test(minors3(P,E.u,E.v),3))),vf=points.map(P=>planes.map(F=>test([dot(F,P)],4))),ef=lines.map(E=>planes.map(F=>test([dot(F,E.u),dot(F,E.v)],5)));
 let nfla=0;for(let v=0;v<nv;v++)for(let e=0;e<ne;e++)if(ve[v][e])for(let f=0;f<nf;f++)if(ef[e][f]){assert(vf[v][f]&&flags.has([v,e,f].join()));nfla++;}
 assert(nfla===group&&counts.reduce((a,b)=>a+b)===total);
 results.push({name,vertices:nv,lines:ne,planes:nf,group,wordDiameter:diam,faceRotationTrace:faceTrace,forbiddenTests:counts});}
 assert(results.flatMap(r=>r.forbiddenTests).reduce((a,b)=>a+b)===9907);return results;}
if(typeof module==='object'&&module.exports)console.log(JSON.stringify(verifyModels(),null,2));
