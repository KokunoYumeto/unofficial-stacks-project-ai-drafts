
function replayUpper847(){
const table=[[23,-271,3],[23,-167,3],[23,177,5],[23,209,3],[23,236,3],[23,265,3],[23,301,3],[23,449,3],[29,-404,3],[29,-391,3],[29,-287,3],[29,161,3],[29,284,3],[31,-227,3],[31,-159,5],[31,-143,3],[31,-131,3],[31,-47,3],[31,249,5],[31,253,3],[41,332,3],[71,-119,5],[71,357,5],[71,-287,11],[71,77,13]];
const polynomials={23:[[-1,1,1]],29:[[-1,2,1]],31:[[-1,-1,1]],41:[[-1,-5,1,1]],71:[[3,-5,0,1],[-3,-4,1,1]]};
const assert=(b,s)=>{if(!b)throw Error(s)},range=n=>Array.from({length:n},(_,i)=>i),mod=(v,m)=>(v%m+m)%m, gcd=(a,b)=>{while(b){let t=a%b;a=b;b=t}return Math.abs(a)},inv=(a,m)=>{a=mod(a,m);let b=m,x=1,y=0;while(b){let k=Math.floor(a/b);[a,b]=[b,a-k*b];[x,y]=[y,x-k*y]}assert(a===1,'nonunit '+a+' modulo '+m);return mod(x,m)},power=(a,e,m)=>{let r=1;while(e){if(e%2)r=r*a%m;a=a*a%m;e=Math.floor(e/2)}return r},id=n=>range(n).map(i=>range(n).map(j=>+(i===j))),tr=a=>a[0].map((_,j)=>a.map(row=>row[j])),prod=(a,b,m=0)=>a.map(row=>b[0].map((_,j)=>{let v=row.reduce((s,r,i)=>s+r*b[i][j],0);return m?mod(v,m):v})),untwist=(d,a)=>{let s=1;while(!(a%2)){if(!(d%2))return 0;if([3,5].includes(mod(d,8)))s*=-1;a/=2}let x=mod(d,a);while(x){while(!(x%2)){x/=2;if([3,5].includes(a%8))s*=-1}if(x%4===3&&a%4===3)s*=-1;[a,x]=[x,a%x]}return a===1?s:0};
function rref(A,k){A=A.map(r=>r.map(t=>mod(t,k)));let h=0,piv=[];for(let i=0;i<A[0].length&&h<A.length;i++){let j=A.findIndex((r,s)=>s>=h&&gcd(r[i],k)===1);if(j<0)continue;[A[h],A[j]]=[A[j],A[h]];let u=inv(A[h][i],k);A[h]=A[h].map(t=>mod(t*u,k));for(let j=0;j<A.length;j++)if(j!==h&&A[j][i]){let v=A[j][i];A[j]=A[j].map((x,c)=>mod(x-v*A[h][c],k))}piv.push(i);h++}return [A,piv]}
function kernel(A,k){let [B,piv]=rref(A,k),free=range(A[0].length).filter(i=>!piv.includes(i));return free.map(i=>range(A[0].length).map(j=>piv.includes(j)?mod(-B[piv.indexOf(j)][i],k):+(i===j)))}
const minv=(A,k)=>{let n=A.length,[R,p]=rref(A.map((r,i)=>r.concat(id(n)[i])),k);assert(p.slice(0,n).join()===range(n).join(),'singular matrix');return R.map(r=>r.slice(n))}, mpow=(A,e,k)=>{let T=id(A.length);while(e){if(e%2)T=prod(T,A,k);A=prod(A,A,k);e=Math.floor(e/2)}return T},axpy=(A,k,B,m)=>A.map((r,i)=>r.map((a,j)=>mod(a+k*B[i][j],m)));
let arr=[],cache={};
for(let [p,D,l] of table){
const N=p+1,iv=range(p).map(a=>a?inv(a,p):0),lbl=(c,d)=>d%p?mod(c*iv[mod(d,p)],p):p;
function path(x,y,W,scale){if(y===0)return;let a=x,b=y,u=1,v=0,sign=-1;while(b){let q=Math.floor(a/b),n=q*v+u;W[lbl(sign*mod(n,p),v)]+=scale;[u,v]=[v,n];[a,b]=[b,mod(a,b)];sign=-sign}}
function H(k){if(cache[p+'H'+k])return cache[p+'H'+k];let T=range(N).map(j=>{let w=Array(N).fill(0);const add=(a,b,s)=>{path(k*a,b,w,s);for(let i=0;i<k;i++)path(a+i*b,k*b,w,s)};if(j<p){add(0,1,-1);add(1,j,1)}else {add(1,0,-1);add(0,1,1)}return w});cache[p+'H'+k]=T;return T}
let signs=D>0?1:-1, rs=[];for(let j=0;j<N;j++){let c=j===p?1:j,d=j===p?0:1;for(let terms of [[[c,d],[d,-c]],[[c,d],[d,-c-d],[-c-d,c]]]){let v=Array(N).fill(0);for(let [a,b] of terms)v[lbl(a,b)]++;rs.push(v)}let v=Array(N).fill(0);v[j]++;v[j===p?p:mod(-j,p)]-=signs;rs.push(v)}
let m=Math.abs(D), chi=range(m).map(a=>a?untwist(D,a):0);function rawtw(a,q,w,z=1){for(let b=1;b<m;b++)if(chi[b])path(a*m+b*q,q*m,w,z*chi[b])}
let central=Array(N).fill(0);rawtw(0,1,central);
for(let pol of polynomials[p]){
const h=pol.length-1,hh=H(2),I=id(N),key=[p,signs,pol].join(':');
if(!cache[key]){
let op=I;for(let j=h-1;j>=0;j--){op=prod(op,hh);op=op.map((row,i)=>row.map((z,k)=>z+pol[j]*I[i][k]))}
let equations=rs.concat(op),L=1000003,basis=kernel(equations,L);assert(basis.length===h,'dimension '+key+' '+basis.length);
function rat(x){for(let b=1;b<=300;b++){let v=mod(x*b,L);if(v>L/2)v-=L;if(Math.abs(v)<=300)return [v,b]}throw Error('rational reconstruction')}
let cols=basis.map(v=>{let z=v.map(rat),B=z.reduce((s,[a,b])=>s/gcd(s,b)*b,1);return z.map(([a,b])=>a*(B/b))});let Q=tr(cols);assert(prod(equations,Q).every(r=>r.every(x=>x===0)),'integral constraints '+key);cache[key]=Q}
let Q=cache[key].map(r=>r.slice());if(prod([central],Q)[0].some(x=>x))continue;
for(;;){let ker=kernel(Q,l);if(!ker.length)break;let t=ker[0],i=t.findIndex(a=>a===1);assert(i>=0,'saturation');let newcol=prod(Q,t.map(x=>[x]));Q.forEach((r,j)=>{assert(newcol[j][0]%l===0,'saturation integral');r[i]=newcol[j][0]/l})}
let rows=rref(tr(Q),l)[1].slice(0,h);assert(rows.length===h,'rank');
const prec=(p===71&&D===357)?3:2,den=l**(prec+1),M=l**prec;let qi=minv(rows.map(j=>Q[j]),M);
function action(k){let W=prod(H(k),Q,M),T=prod(qi,rows.map(j=>W[j]),M);assert(JSON.stringify(prod(Q,T,M))===JSON.stringify(W),'Hecke action');return T}
let T2=action(2),T=action(l).map(r=>r.map(v=>mod(v*untwist(D,l),M))),A=T;for(let i=0;i<prec;i++)A=axpy(T,-l,minv(A,M),M);assert(JSON.stringify(prod(A,A,M))===JSON.stringify(axpy(prod(T,A,M),-l,id(h),M)),'unit root');
let log={},g=power(l+1,l-1,den),run=1;for(let j=0;j<M;j++){log[run]=j;run=run*g%den}assert(Object.keys(log).length===M,'log units');let w1=Array(N).fill(0),w2=Array(N).fill(0),low=Array(den/l).fill(0);for(let a=1;a<den;a++)if(a%l){let v=log[power(a,l-1,den)],z=mod(v*(v-1)/2,M);if(z){rawtw(a,den,w1,z);low[a%(den/l)]+=z}}
for(let b=0;b<den/l;b++)if(low[b])rawtw(b,den/l,w2,low[b]%M);
let ai=minv(A,M),C=axpy(prod(prod([w1],Q,M),mpow(ai,prec+1,M),M),-1,prod(prod([w2],Q,M),mpow(ai,prec+2,M),M),M)[0];assert(C.some(c=>c),'zero coefficient '+p+' '+D+' '+l);
function peval(X,z){return X.reduceRight((s,v)=>mod(z*s+v,M),0)}
let roots=range(l).filter(x=>peval(pol,x)%l===0),der=pol.slice(1).map((z,i)=>z*(i+1));let places=[];let comp=C.slice();
for(let r of roots){if(!peval(der,r)||peval(der,r)%l===0)continue;let z=r;while(peval(pol,z))z=mod(z-peval(pol,z)*inv(peval(der,z),M),M);
let qq=Array(h);qq[h-1]=1;for(let k=h-2;k>=0;k--)qq[k]=mod(pol[k+1]+z*qq[k+1],M);let S=id(h);for(let k=h-2;k>=0;k--)S=axpy(prod(S,T2,M),qq[k],id(h),M);S=S.map(row=>row.map(x=>mod(x*inv(peval(der,z),M),M)));let proj=prod([C],S,M)[0];assert(proj.some(c=>c),'zero place '+p+' '+D+' '+r);places.push({linear_root:r,projection:proj});comp=comp.map((x,j)=>mod(x-proj[j],M))}
if(places.length<h){assert(comp.some(c=>c),'zero complementary component');places.push({remaining_degree:h-places.length,projection:comp})}
arr.push({p,D,l,modulus:M,T2_minimal_polynomial:pol,coefficient:C,places});
}
}
assert(arr.length===25,'number of rank bounds '+arr.length);return arr
}

