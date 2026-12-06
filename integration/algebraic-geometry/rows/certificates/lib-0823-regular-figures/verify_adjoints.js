// Enumerate signed determinant lifts and their distinct adjoints; compare the all-odd-level formula.
function verifyAdjoints(){
 const rs=[];for(let N=3;N<=35;N+=2){
 const mod=n=>((n%N)+N)%N,gcd=(u,v)=>v?gcd(v,u%v):u,pp=[];let rem=N;
 for(let l=3;l<=rem;l+=2){if(rem%l)continue;let k=0;while(rem%l===0){k++;rem/=l;}pp.push([l,k]);}
 const root=Math.pow(2,pp.length),sumNorm=pp.reduce((v,[l,k])=>v*(l===3?2*3**k:l**(k-1)*(l-(l%3===1?1:-1))),1);
 const sl=pp.reduce((v,[l,k])=>v*l**(3*k-2)*(l*l-1),1);
 const signed=new Set(),lines=new Set(),planes=new Set(),flags=new Set(),vertex=new Set(),scalar=new Set();
 const vzero=[0,-1,0],vone=[0,0,1],baseLine=q=>q[0]===0&&mod(q[2]-q[1])===1;
 const mult=(g,v)=>[0,1,2].map(i=>mod(g[3*i]*v[0]+g[3*i+1]*v[1]+g[3*i+2]*v[2]));
 const anyzero=v=>v.every(a=>mod(a)===0);
 const neg2w=[1,-2,2];
 for(let a=0;a<N;a++)for(let b=0;b<N;b++)for(let c=0;c<N;c++)for(let d=0;d<N;d++){
  const determinant=mod(a*d-b*c);if(determinant!==1&&determinant!==N-1)continue;
  let g=[a*d+b*c,-a*c,b*d,-2*a*b,a*a,-b*b,2*c*d,-c*c,d*d].map(mod),key=g.join();if(signed.has(key))continue;signed.add(key);
  let v=mult(g,vzero),q=mult(g,vone),w=mult(g,neg2w),fixpoint=anyzero(v.map((u,j)=>u-vzero[j])),fixline=baseLine(v)&&baseLine(q),fixplane=anyzero(w.map((u,j)=>u-neg2w[j]));
  vertex.add(v.join());if(fixline)lines.add(key);if(fixplane)planes.add(key);if(fixline&&fixplane&&fixpoint)flags.add(key);
 }
 const chk=b=>{if(!b)throw Error('failure at '+N);};
 chk(signed.size===2*sl/root&&vertex.size*2*N===signed.size&&lines.size===2*root&&planes.size===2*sumNorm/root&&flags.size===1);
 rs.push({N,group:signed.size,vertices:vertex.size,lineStabilizer:lines.size,planeStabilizer:planes.size,edgeSupportMultiplicity:lines.size/4,faceSupportMultiplicity:planes.size/6});}
 return rs;}
if(typeof module==='object'&&module.exports)console.log(JSON.stringify(verifyAdjoints(),null,2));
