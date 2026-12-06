function census(G,N){
const states=new Map, queue=[], ids=new Map;let cursor=0;
function perms(a){if(!a.length)return [[]];return a.flatMap((x,i)=>perms(a.filter((_,j)=>i!==j)).map(y=>[x,...y]))}
const ps={};function canon(a){let v=a.g.length, p=ps[v]??=perms(Array.from({length:v},(_,i)=>i));let best=null;
 for(const o of p){const g=Array(v),legs=a.l.map(i=>o[i]),ed=a.e.map(([x,y])=>[Math.min(o[x],o[y]),Math.max(o[x],o[y])]).sort((a,b)=>a[0]-b[0]||a[1]-b[1]);a.g.forEach((w,i)=>g[o[i]]=w);const k=JSON.stringify([g,legs,ed]);if(best===null||k<best)best=k}return best}
function insert(a){const k=canon(a);if(!states.has(k)){states.set(k,{a,id:queue.length,parents:[]});queue.push(k)}return k}
insert({g:[G],l:Array(N).fill(0),e:[]});
while(cursor<queue.length){const k=queue[cursor++],{a}=states.get(k);const en=(b)=>{const s=states.get(insert(b));if(!s.parents.includes(k))s.parents.push(k)};
 for(let i=0;i<a.g.length;i++){if(a.g[i]>0){const g=a.g.slice();g[i]--;en({g,l:a.l,e:[...a.e,[i,i]]})}
 const flags=[];a.l.forEach((x,j)=>{if(x===i)flags.push([-1,j])});a.e.forEach((e,j)=>e.forEach((x,s)=>{if(x===i)flags.push([j,s])}));let d=flags.length,v=a.g.length;
 for(let g1=0;g1<=a.g[i];g1++){let g2=a.g[i]-g1;for(let m=0;m<(1<<d);m++){let ones=0;for(let j=0;j<d;j++)if((m>>j)&1)ones++;
 if(2*g1-2+d-ones+1<=0||2*g2-2+ones+1<=0)continue;
 const g=[...a.g,g2];g[i]=g1;const l=a.l.slice(),e=a.e.map(p=>p.slice());flags.forEach(([j,h],b)=>{if((m>>b)&1){if(j===-1)l[h]=v;else e[j][h]=v}});e.push([i,v]);en({g,l,e})}}}}
const anc=[];for(const k of queue){let z=states.get(k),s=new Set([z.id]);for(const p of z.parents)for(const j of anc[states.get(p).id])s.add(j);anc.push(s)}
let no=0,withBest=0,fail=0,witness=null;
for(let i=0;i<queue.length;i++)for(let j=i+1;j<queue.length;j++){const comm=queue.map((_,x)=>x).filter(x=>anc[x].has(i)&&anc[x].has(j));if(!comm.length){no++;continue}const min=comm.filter(x=>!comm.some(y=>x!==y&&anc[x].has(y)));if(min.length===1)withBest++;else {fail++;if(!witness||min[0]+min[1]<witness.score)witness={score:min[0]+min[1],graphs:[i,j,...min].map(x=>JSON.parse(queue[x]))}}}
const byEdges={};for(const z of states.values())byEdges[z.a.e.length]=(byEdges[z.a.e.length]||0)+1;return {g:G,n:N,count:queue.length,byEdges,noCommon:no,uniqueMin:withBest,manyMin:fail,witness};}
console.log([[1,1],[1,2],[1,3],[2,0],[1,4],[2,1],[3,0],[0,5]].map(x=>census(...x)));

