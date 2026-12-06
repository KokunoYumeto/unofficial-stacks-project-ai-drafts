function cover179(){
const S=[0,1,4,5],R=[];for(const c of [1,3,5,7])for(let a=0;a<8;a++)if(S.every(x=>S.includes((a+c*x)%8)))R.push([c,a]);
const prod=(i,j)=>R.findIndex(([c,a])=>c===R[i][0]*R[j][0]%8&&a===(R[i][1]+R[i][0]*R[j][1])%8);
const even=[0,2,4,6], sub=[], graphs=[],subsets=(a,b)=>[...a].every(x=>b.has(x));
for(let mask=1;mask<256;mask+=2){const G=R.map((g,i)=>i).filter(i=>(mask>>i)&1);if(!G.every(i=>G.every(j=>G.includes(prod(i,j)))))continue;sub.push(G);const gens=[],span=new Set([0]);for(const i of G)if(!span.has(i)){gens.push(i);for(const j of span)for(const g of gens)span.add(prod(j,g))}
for(let k=0;k<4**gens.length;k++){const B=new Map([[0,0]]);let ok=true;for(const [h,b] of B)for(const [i,g] of gens.entries()){const z=prod(h,g),bg=(2*((k>>(2*i))&3)+R[g][0]*b)%8;if(B.has(z)&&B.get(z)!==bg)ok=false;else B.set(z,bg)}if(ok)graphs.push(new Set([...B].map(([i,b])=>i*8+b)))}}
const mx=l=>l.filter(x=>!l.some(y=>y.size>x.size&&subsets(x,y)));
const phases=new Map();for(let a=0;a<4;a++)for(let b=0;b<4;b++)for(let d=0;d<4;d++){const C=[0,a,b,d],H=new Set();let exchanges=false;for(let i=0;i<R.length;i++){const [c,A]=R[i];for(const B of even)for(let D=0;D<8;D++)if(S.every((x,j)=>(C[S.indexOf((c*x+A)%8)]-C[j]+B*x-D)%4===0)){H.add(64*i+8*B+D);if(A%2)exchanges=true}}if(exchanges)phases.set([...H].join(),H)}
return{rowSubgroups:sub.length,evenGraphs:graphs.length,maximalGraphs:mx(graphs).length,distinctPhases:phases.size,maximalPhases:mx([...phases.values()]).length}
}
console.log(JSON.stringify(cover179()));
function verifySixTargets(){
const mk=(S,units)=>{const M=units.slice();for(const c of [0,2,4,6])for(let a=0;a<8;a++)if(S.every(x=>S.includes((c*x+a)%8)))for(let b=0;b<8;b++)M.push([c,a,b]);return M},prod=(r,s)=>[r[0]*s[0]%8,(r[1]+r[0]*s[1])%8,(s[2]+s[0]*r[2])%8],U=[[1,0],[1,4],[3,2],[3,6],[5,0],[5,4],[7,2],[7,6]],B=[[1,0,0],[3,0,0],[5,4,0],[7,4,0]],J0=[1,3,5,7].flatMap(c=>[0,4].map(b=>[c,(9-c)%8,b])),J1=[[1,0,0],[1,0,4],[7,2,1],[7,2,5]];
const tar=[[0,1,2,3,4,5],[0,1,2,3,4,6],[0,1,2,4,5,6],[0,1,2,4,6]];const models=[mk(tar[0],[[1,0,0],[7,5,0]]),mk(tar[0],[[1,0,0],[7,5,1]]),mk(tar[1],B),mk(tar[2],[[1,0,0],[7,6,1]]),...["00000000","00004444","04040404","04044040"].map(z=>mk(tar[2],U.map((r,i)=>[...r,Number(z[i])]))),mk(tar[3],J0),mk(tar[3],J1)];
let pairs=0,cornerB=0;for(const [j,M] of models.entries()){const ix=new Set(M.map(r=>r.join()));for(const r of M)for(const s of M){const p=prod(r,s);if(!ix.has(p.join()))throw Error("closure");pairs++;if(j===2){if((p[1]*p[2]-r[0]*s[1]*s[2]-s[0]*r[1]*r[2]-r[1]*s[2])%8)throw Error("corner");cornerB++}}}
const E=[64,65,20,12,13,10,11,8,10],D=[369,369,762,170,169,111,111,44,130],ind=[0,1,3,4,5,6,7,8,9];return{orders:models.map(x=>x.length),closurePairs:pairs,cornerB,thirdRanks:ind.map((j,i)=>{const sz=j>=8?5:6;return sz*E[i]+(models[j].length-sz)*D[i]})}
}
console.log(JSON.stringify(verifySixTargets()));
