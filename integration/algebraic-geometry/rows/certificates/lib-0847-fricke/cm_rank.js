/* The elementary interval bounds and the Mellin identities used below are described
 * in CM_rank_method.md. Run with node cm_rank.js beside hecke_eigen.js. */
const fs = require('fs'), path=require('path'), here=__dirname;
const eigen = new Function(fs.readFileSync(path.join(here,'hecke_eigen.js'),'utf8')+'\nreturn heckeEigen847(arguments[0],arguments[1]);');
function kronecker(d,n) {
 let sign=1, a=d;while(n%2===0){if(a%2===0)return 0;let t=(a%8+8)%8;if(t===3||t===5)sign=-sign;n/=2}
 a=(a%n+n)%n;while(a){while(a%2===0){a/=2;if(n%8===3||n%8===5)sign=-sign}if(a%4===3&&n%4===3)sign=-sign;[a,n]=[n%a,a]}
 return n===1?sign:0;
}
function mul([a,e],[b,f]){return [a*b,Math.abs(a)*f+Math.abs(b)*e+e*f+3e-14*(1+Math.abs(a*b))]}
function sub([a,e],[b,f]){return [a-b,e+f+3e-14*(1+Math.abs(a)+Math.abs(b))]}
function coeffs(H,N){
 let spf=new Uint32Array(N+1);for(let p=2;p<=N;p++)if(!spf[p])for(let n=p;n<=N;n+=p)if(!spf[n])spf[n]=p;
 let arr=[null,H.coefficients[2].map(()=>[1,0])];
 for(let n=2;n<=N;n++){let q=spf[n],m=n/q;arr[n]=arr[m].map((r,i)=>{let a=mul(r,H.coefficients[q][i]);return (m%q===0&&q!==H.level)?sub(a,mul([q,0],arr[m/q][i])):a})}
 return arr;
}
function bracket(p,d,arr){
 const M=32, c=2*Math.PI/(Math.sqrt(p)*Math.abs(d)),N=Math.ceil(20/c),K=M*N,F=1000000000000000n,B=Number(F);
 const x=c/M;if(x>0.03)throw Error("Taylor range");let term=1,nz=1;
 for(let j=1;j<=9;j++){term*=-x/j;nz+=term;}
 const zL=BigInt(Math.floor((nz-5e-14)*B)),zU=BigInt(Math.ceil((nz+5e-14)*B));
 let a=F,b=F,lo=new Float64Array(K+1),hi=new Float64Array(K+1);for(let k=0;k<=K;k++){lo[k]=Number(a)/B-2e-16;hi[k]=Number(b)/B+2e-16;a=a*zL/F;b=(b*zU+F-1n)/F}
 const split=kronecker(d,p)>0,h=arr[1].length;let val=Array(h).fill(0),error=Array(h).fill(0),low=0,high=0;
 const resTail=hi[K]/((c-1e-13)*N);
 for(let k=K;k>=M;k--){let lt=lo[k]/k,ut=hi[k]/k;
   if(k%M===0){let n=k/M,wmin,wmax;if(split){let TL=low+lt/2-(k===K?lt/2:0);
     let TU=high+ut/2-(k===K?ut/2:0);
     let curve=hi[k]*((c+1e-13)/n+1/(n*n))/(8*M*M);
     wmin=Math.max(0,TL-curve-5e-10);wmax=TU+resTail+5e-10;
   }else{wmin=lo[k];wmax=hi[k]}
   let ch=kronecker(d,n);if(ch){let mid=(wmin+wmax)/2,rad=(wmax-wmin)/2;for(let i=0;i<h;i++){
     let [s,e]=mul(arr[n][i],[mid,rad]);val[i]+=2*ch*s/n;error[i]+=2*e/n+1e-13*(1+Math.abs(val[i]));}}}
   low+=lt*(k===K?.5:1);high+=ut*(k===K?.5:1);
 }
 let tail=4*hi[K]/(1-hi[M])/(split?Math.max(1,(c-1e-13)*N):1);let intervals=val.map((x,i)=>[x-error[i]-tail,x+error[i]+tail]);if(intervals.some(([a])=>a<=0))throw Error(JSON.stringify([p,d,intervals]));
 return {p,D:d,order:split?1:0,Mellin_N:N,intervals};
}
function all(){let ans=[];for(let p of [23,29,31,41,47,59,71]){let N=Math.ceil(20*Math.sqrt(p)*163/(2*Math.PI)),saved=path.join(here,'hecke_'+p+'.json'),H=fs.existsSync(saved)?JSON.parse(fs.readFileSync(saved)):eigen(p,N);let A=coeffs(H,N);
 for(let D of [-3,-4,-7,-8,-11,-19,-43,-67,-163])ans.push(bracket(p,D,A));}
 return ans;
}
if(require.main===module){const rr=all();fs.writeFileSync(path.join(here,'cm_rank.json'),JSON.stringify(rr,null,1)+'\n');console.log(rr.length,rr.flatMap(r=>r.intervals).length,Math.min(...rr.flatMap(r=>r.intervals.map(x=>x[0]))));}
