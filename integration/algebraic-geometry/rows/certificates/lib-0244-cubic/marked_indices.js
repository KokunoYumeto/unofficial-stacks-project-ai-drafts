function markedIndices(bound=200,collectPositive=false) {
 function gcd(a,b){while(b){[a,b]=[b,a%b]}return Math.abs(a)}
 function val(n){if(n===0n)throw Error("valuation of zero");let v=0;while(n%3n===0n){n/=3n;v++}return v}
 const infinity=[1n,1n,0n];
 function double(P){const [x,y,z]=P;if(!z||!y)return infinity;const yy=y*y,ss=4n*x*yy,m=3n*x*x,xx=m*m-2n*ss;return [xx,m*(ss-xx)-8n*yy*yy,2n*y*z]}
 function add(P,Q){if(!P[2])return Q;if(!Q[2])return P;const [x,y,z]=P,[X,Y,Z]=Q,U=x*Z*Z,V=X*z*z,S=y*Z**3n,T=Y*z**3n,h=V-U,r=T-S;if(!h)return !r?double(P):infinity;const h2=h*h,h3=h*h2,A=r*r-h3-2n*U*h2;return [A,r*(U*h2-A)-S*h3,z*Z*h]}
 function triple(P){return add(double(P),P)}
 const cubes=Array.from({length:2*bound+1},(_,n)=>{if(n===0)return[0,0];let d=n,h=1;for(let p=2;p*p*p<=d;p++)while(d%(p*p*p)===0){d/=p*p*p;h*=p}return[d,h]});
 const groups=new Map();let parameterCount=0;const total={},cases=[],positive=[];
 for(let b=1;b<=bound;b++)for(let a=-bound;a<=bound;a++){
  if(a===0||a===b||gcd(a,b)!==1)continue;
  parameterCount++;
  const A=cubes[Math.abs(a)],B=cubes[b],C=cubes[Math.abs(a-b)];
  const d=A[0]*B[0]*C[0],q=A[1]*B[1]*C[1]*Math.sign(a*(a-b));
  if(d*q**3!==a*b*(a-b))throw Error("cube-class normalization");
  const dd=BigInt(d),den=BigInt(b);
  const P=[4n*dd*BigInt(q)*den,4n*dd*BigInt(2*a-b)*den**2n,den];
  if(P[1]*P[1]!==P[0]**3n+16n*dd*dd*P[2]**6n)throw Error("marked point");
  const c=d%3===0?3:([2,7].includes(d%9)?2:1);
  const T=triple(P);const R=c===1?T:c===2?double(T):triple(T);
  let k="T";
  if(R[2]!==0n){
    if(R[0]===0n||R[1]===0n)throw Error("unexpected finite torsion");
    k=val(R[0])+val(R[2])-val(R[1])-2;
    if(k<0)throw Error("negative local index");
  }
  total[k]=(total[k]??0)+1;
  if(!groups.has(d))groups.set(d,new Map());const row=groups.get(d);
  row.set(k,(row.get(k)??0)+1);
  if(k==="T"||k>=5)cases.push([d,a,b,k]);
  if(collectPositive&&typeof k==="number"&&k>0)positive.push([d,a,b,k]);
 }
 const hist={},byModel=[];
 for(const [d,row] of [...groups].sort((a,b)=>a[0]-b[0])){
  const txt=[...row.entries()].sort((a,b)=>String(a[0]).localeCompare(String(b[0]))).map(e=>e[0]+"="+e[1]).join(",");
  const type=[...row.keys()].sort((a,b)=>String(a).localeCompare(String(b))).join(",");
  hist[type]=(hist[type]??0)+1;byModel.push([d,txt]);
 }
 if(bound===200&&(groups.size!==11538||!cases.some(v=>v[0]===2&&v[3]==="T")))throw Error("reference cardinality");
 return{parameterCount,models:groups.size,total,modelTypes:hist,largeOrTorsion:cases,byModel,...(collectPositive?{positive}:{})}
}
if (require.main === module) console.log(JSON.stringify(markedIndices(200)));
module.exports={markedIndices};
