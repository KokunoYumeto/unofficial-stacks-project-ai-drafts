function correspondences(m,n) {
function f(k){if(k===0)return 1;let a=1,b=1;for(let j=0;j<k;j++){a*=((m-j)*(n-j));b*=j+1}return a/b}
let joinMaps=1+n*(m+1)+m;
for(let k=0;k<=Math.min(m,n);k++)joinMaps+=f(k);
function polar(mask) {let p=0;for(let i=0;i<m;i++)for(let j=0;j<n;j++){
let hits=true;for(let a=0;a<m;a++)for(let b=0;b<n;b++)if((mask&(1<<(a*n+b)))&&a!==i&&b!==j)hits=false;
if(hits)p|=1<<(i*n+j)}return p}
function isFibreClosed(size, full) {return size===0 || size===1 || size===full}
let closed=0, relations=0;
for(let mask=0;mask<2**(m*n);mask++){
 if(polar(polar(mask))===mask)closed++;
 const rows=Array(m).fill(0),cols=Array(n).fill(0);
 for(let a=0;a<m;a++)for(let b=0;b<n;b++)if(mask&(1<<(a*n+b))){rows[a]++;cols[b]++}
 if(rows.every(k=>isFibreClosed(k,n))&&cols.every(k=>isFibreClosed(k,m)))relations++;
}
if(joinMaps!==relations)throw Error('Join-map count disagrees with relation census');
return {joinMaps,relations,closed}}

console.log(correspondences(4,4));
