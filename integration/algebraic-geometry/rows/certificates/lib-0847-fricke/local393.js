
function local393(){
const p=31,D=393,F=[-27,-98,-159,-94,-14,4,1],K=[-27,-17,0,1],delta=[1736,363,-151],beta=[10,2,-1]; function degree(p){return p.length-1} 
let answer=[];
for(let q of [3,131]){
 const red=(a,m=q)=>((a%m)+m)%m, ev=(f,t)=>f.reduceRight((z,c)=>red(z*t+c),0),rts=Array.from({length:q},(_,i)=>i).filter(t=>!ev(K,t)); let fac=rts.map(r=>[-r,1]);if(rts.length===1){let r=rts[0];fac.push([r*r-17,r,1])}if(!fac.length)fac=[K];const h=5,m=BigInt(q)**BigInt(h),Q=BigInt(q),mod=(u,v=m)=>((u%v)+v)%v;
 let Fp=F.slice(1).map((v,i)=>v*(i+1)),rs=Array.from({length:q},(_,i)=>i).filter(t=>!ev(F,t)),rows=[];
 for(let R of rs){
  let local=[];for(let F0 of fac){
   let f=F0.map(BigInt),n=degree(f),zero=Array(n).fill(0n),unit=zero.slice();unit[0]=1n;let lift=u=>{let a=zero.slice();a[0]=mod(BigInt(u));return a},add=(a,b)=>a.map((v,i)=>mod(v+b[i])),sub=(a,b)=>a.map((v,i)=>mod(v-b[i])),mul=(a,b)=>{let c=Array(2*n-1).fill(0n);for(let i=0;i<n;i++)for(let j=0;j<n;j++)c[i+j]+=a[i]*b[j];for(let i=c.length-1;i>=n;i--)for(let j=0;j<n;j++)c[i-n+j]-=c[i]*f[j];return c.slice(0,n).map(v=>mod(v))},pow=(a,e)=>{let v=unit;while(e>0n){if(e%2n)v=mul(v,a);a=mul(a,a);e/=2n}return v},evalK=(b,x)=>b.reduceRight((v,z)=>add(mul(v,x),lift(z)),zero),invu=a=>{let v=pow(a,Q**BigInt(n)-2n);for(let i=0;i<4;i++)v=mul(v,sub(lift(2),mul(v,a)));if(mul(v,a).some((z,i)=>z!==unit[i]))throw Error('nonunit');return v},val=a=>{let z=0;while(z<h&&a.every(i=>i%Q**BigInt(z+1)===0n))z++;if(z>=h)throw Error('precision');return z};
   let a=n===1?lift(-f[0]):[0n,1n,...Array(n-2).fill(0n)];for(let i=0;i<4;i++)a=sub(a,mul(evalK(K,a),invu(evalK([-17,0,3],a))));if(evalK(K,a).some(x=>x!==0n))throw Error('root');let b=evalK(beta,a),de=evalK(delta,a),ar=sub(lift(R),a),br=sub(lift(R),b),special=[ar,br].findIndex(x=>x.every(z=>z%Q===0n));let test;if(special>=0){let other=special===0?br:ar;test=mul(de,mul(evalK(Fp,lift(R)),invu(other)))}else{test=mul(mul(de,lift(D)),invu(mul(ar,br)))}let v=val(test);let u=test.map(z=>z/Q**BigInt(v));let reg=pow(u,(Q**BigInt(n)-1n)/2n).map(z=>Number(z%Q));let square=v%2===0&&reg[0]===1;local.push({field_factor:F0,exceptional_root:special>=0,valuation:v,residue_character:reg[0]===1?1:-1,square})
  }rows.push({t_mod_q:R,local,survives:local.every(i=>i.square)})
 }
 answer.push({q,allowed_primitive_residues:rows})
}
return answer}

