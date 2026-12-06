"use strict";
// Independent expansion of the integral Sato frame, using d-runner hook lengths.
// Move the j-th semigroup pole order n_j to n_j-14r at weight 14r.
// A completed wedge can contribute only when the adjusted pole orders are distinct.
// The largest unfilled pole order starts at 5 and can rise only when a column moves.
// With at most six shifts, columns beyond 89 play no part in a new minor.
function binomial(n,k){let v=1n;for(let i=1;i<=k;i++)v=v*BigInt(n-i+1)/BigInt(i);return v;}
function coeff(a,r){if(!r)return 1n;return BigInt(a)*BigInt(r%2?1:-1)*binomial(7*r-a-1,r-1)/BigInt(r);}
function configs(L,R,cb){
 const orig=Array.from({length:L},(_,j)=>j>=3?j+3:2*j);
 const value=orig.slice();const occ=new Set();
 const changes=Array(7).fill(0);let largest=-1;
 function rec(j,sofar,weight){
  if(j===L||sofar===R||orig[j]>5+14*(R-sofar)+Math.max(0,largest-5)){
    changes[sofar]++;cb(sofar,weight,value);return;
  }
  const n=orig[j],old=largest;occ.add(n);rec(j+1,sofar,weight);occ.delete(n);
  for(let r=1;r<=R-sofar;r++){const m=n-14*r,c=coeff(Math.floor(n/2),r);
   if(c===0n||occ.has(m))continue;
   value[j]=m;occ.add(m);largest=Math.max(old,n);
   rec(j+1,sofar+r,c*weight);
   largest=old;occ.delete(m);value[j]=n;
  }
 }
 rec(0,0,1n);return changes;
}
function tableaux(d,full,n){
 // Convert the two increasing index sets into the residue runners.
 const L=full.length, rs=Array.from({length:d},()=>[]),cs=Array.from({length:d},()=>[]);
 let sign=1;const rsCount=Array(d).fill(0),csCount=Array(d).fill(0);
 for(let j=0;j<L;j++){
  const a=j+1,b=full[j]-2,rr=((a%d)+d)%d,rc=((b%d)+d)%d;
  let inv=0;for(let q=rr+1;q<d;q++)inv+=rsCount[q];for(let q=rc+1;q<d;q++)inv+=csCount[q];
  if(inv%2)sign=-sign;
  rsCount[rr]++;csCount[rc]++;rs[rr].push(Math.floor(a/d));cs[rc].push(Math.floor(b/d));
 }
 let hooks=1n,total=0;
 for(let q=0;q<d;q++){
  const a=rs[q],b=cs[q];if(a.length!==b.length)return 0n;
  const shape=a.map((v,i)=>v-b[i]);
  if(shape.some(v=>v<0))return 0n;
  if(shape.some((v,i)=>i&&v>shape[i-1]))throw Error("unordered runner");
  for(let i=0;i<shape.length&&shape[i]>0;i++)for(let k=0;k<shape[i];k++){
   let leg=0;for(let j=i+1;j<shape.length&&shape[j]>k;j++)leg++;
   total++;hooks*=BigInt(shape[i]-k+leg);
  }
 }
 if(total!==n)throw Error("wrong weight "+[total,n]);
 let factorial=1n;for(let i=2;i<=n;i++)factorial*=BigInt(i);
 if(factorial%hooks)throw Error("nonintegral character");
 return BigInt(sign)*factorial/hooks;
}
function replay(L){
 const sums=new Map();const orig=Array.from({length:L},(_,j)=>j>=3?j+3:2*j);
 function push(r,w,vals){
  if(![0,1,3,6].includes(r))return;
  let last=L-1;while(last>=0&&vals[last]===orig[last])last--;
  const mod=vals.slice(0,last+1);let sign=1;
  for(let i=1;i<mod.length;i++)if(mod[i]!==orig[i])for(let j=0;j<i;j++)if(mod[j]>mod[i])sign=-sign;
  mod.sort((a,b)=>a-b);
  let cut=mod.length;while(cut>0&&mod[cut-1]===orig[cut-1])cut--;
  const key=r+":"+mod.slice(0,cut).join(",");
  sums.set(key,(sums.get(key)||0n)+BigInt(sign)*w);
 }
 const configurations=configs(L,6,push), acc=new Map();
 let kept=0;
 for(const [key,w] of sums){if(!w)continue;
  kept++; const [rr,g]=key.split(":"),r=Number(rr);const xs=g?g.split(",").map(Number):[];
  const actual=xs.concat(orig.slice(xs.length));const degree=6+14*r;
  for(const d of [3,5]){if(degree%d)continue;const n=degree/d;
   const a=tableaux(d,actual,n)*w;
   const k=d+"/"+n;acc.set(k,(acc.get(k)||0n)+a);
  }
 }
 return {L,configurations,data:[...acc].map(([k,v])=>{const n=Number(k.split("/")[1]),top=4n*v,den=2n**BigInt(n);if(top%den)throw Error("bad integral normalization");return [k,String(top/den)];}),nonzeroMinors:kept};
}
const expected={"3/2":"-2","3/16":"-10206","3/30":"61091268714","5/4":"2","5/18":"-19250"};
for (const L of [90,104]) {
 const result=replay(L);
 if(result.data.length!==5||result.data.some(([key,value])=>expected[key]!==value))throw Error("unexpected derivative");
 console.log(JSON.stringify(result));
}

