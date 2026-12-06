function verifySmallRowGroups(){
const A=[];for(const c of [1,3,5,7])for(let a=0;a<8;a++)A.push([c,a]);
const key=S=>[...S].sort((x,y)=>x-y).join(""),act=(s,x)=>(s[0]*x+s[1])%8;
const supports=n=>{const forms=new Set;for(let mask=0;mask<256;mask++){const S=Array.from({length:8},(_,i)=>i).filter(i=>mask&(1<<i));if(S.length===n)forms.add(A.map(g=>key(S.map(x=>act(g,x)))).sort()[0])}return [...forms].sort()};
const stabil=(S,z)=>A.filter(g=>S.every(x=>S.includes(act(g,x)))&&(z===null||act(g,z)===z)).map(g=>g.join(","));
const six=["012345","012346","012456"].map(v=>{const S=[...v].map(Number);return {S:v,stabilizers:S.map(z=>[z,stabil(S,z)])}});
const G=[[1,0],[3,6],[5,4],[7,2]],mul=(x,y)=>[(x[0]*y[0])%8,(x[1]+x[0]*y[1])%8],H=G.map(g=>g.join()),idx=(x,y)=>H.indexOf(mul(x,y).join());
const valid=[];for(let u=0;u<8;u++)for(let v=0;v<8;v++)for(let w=0;w<8;w++){const b=[0,u,v,w];if(G.every((g,i)=>G.every((h,j)=>b[idx(g,h)]===(b[j]+h[0]*b[i])%8)))valid.push(b)}
const norm=b=>A.map(([c,z])=>b.map((t,i)=>(c*t+(1-G[i][0])*z+64)%8).join("")).sort()[0];
const orders={};for(const s of ["012346","012456"]){const S=[...s].map(Number),ev=[];for(const c of [0,2,4,6])for(let a=0;a<8;a++)if(S.every(i=>S.includes((c*i+a)%8)))ev.push([c,a]);orders[s]=ev.length*8+2}
return {fiveOrbits:supports(5),sixOrbits:supports(6),six,exceptionalFive:stabil([0,1,2,4,6],null),fullKleinCocycles:valid.length,fullKleinNormalized:[...new Set(valid.map(norm))].sort(),orders}
}
console.log(JSON.stringify(verifySmallRowGroups(),null,2));
