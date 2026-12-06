function gaussianGluingCheck(){
const mul=(a,b)=>{let v=0;while(b){if(b&1)v^=a;b>>=1;a<<=1;if(a&4)a^=7}return v};
const vec=(A,u)=>{const x=u>>2,y=u&3;return ((mul(A[0],x)^mul(A[1],y))<<2)|(mul(A[2],x)^mul(A[3],y))};
const det=A=>mul(A[0],A[3])^mul(A[1],A[2]); const key=g=>g.slice().sort((a,b)=>a-b).join(',');
const forms=new Map(); forms.set('0',0);
for(let p=1;p<16;p++)for(let q=1;q<16;q++){const g=[];for(let t=0;t<4;t++){const m=[t,0,0,t];g.push(16*vec(m,p)+vec(m,q))}forms.set(key(g),1)}
const matrices=[];for(let m=0;m<256;m++){const A=[m>>6,(m>>4)&3,(m>>2)&3,m&3];if(det(A)){matrices.push(A);forms.set(key(Array.from({length:16},(_,p)=>16*p+vec(A,p))),2)}}
const identity=[1,0,0,1],gen=[[1,1,0,1],[1,2,0,1],[1,0,1,1],[1,0,2,1]];const seen=new Set(),orbits={0:[],1:[],2:[]};
for(const [start,d] of forms){if(seen.has(start))continue;let queue=[start];seen.add(start);let n=0;while(n<queue.length){const v=queue[n++].split(',').map(Number);for(const G of gen)for(let side=0;side<=1;side++){const A=side?identity:G,B=side?G:identity;const w=key(v.map(pq=>16*vec(A,pq>>4)+vec(B,pq&15)));if(forms.get(w)!==d)throw Error('invalid graph action');if(!seen.has(w)){seen.add(w);queue.push(w)}}}orbits[d].push(n)}
const result={field:4,group_SL2:matrices.filter(A=>det(A)===1).length,group_GL2:matrices.length,orbit_sizes_by_gluing_dimension:orbits};if(JSON.stringify(orbits)!==JSON.stringify({0:[1],1:[75],2:[60,60,60]}))throw Error('Incorrect orbits');return result}
console.log(JSON.stringify(gaussianGluingCheck()));
