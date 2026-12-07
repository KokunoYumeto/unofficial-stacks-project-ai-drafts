\\ Cross-check the two rational points and the three-adic local norm limitation.
\\ Run gp -fq pari-crosscheck.gp with PARI/GP 2.19.1 or later.
default(parisizemax,512000000);
D=23256; b=16*D^2; E=ellinit([0,0,0,0,b]); P=[4*D,4*D*305]; T=[0,4*D];
points=[[-608,91808],[46816/9,10436320/27]];
for(i=1,2,Q=elladd(E,ellmul(E,points[i],3),P); if(!ispower((Q[2]+4*D)/(8*D*153),3,&u)||!ispower((Q[2]-4*D)/(8*D*152),3,&v),error("bad cubes")); print("point ",points[i]," evaluations ",[u,v]));
rank_result=ellrank(E,2); if(rank_result[1]!=2||rank_result[2]!=2,error("rank bounds do not coincide")); print("rank bounds ",[rank_result[1],rank_result[2]]);
f(s)=x^9-96*b*x^6+48*b^2*x^3+64*b^3-9*s*x^2*(x^3+4*b)^2;
if(-subst(f(-608),x,-3)/3^9!=-2106974885296764679602538271,error("fixed local K0 norm"));
g=x^9-99*x^7-1254*x^6+12294*x^5+35028*x^4-282987*x^3-1023498*x^2-1398681*x-1728132;
if(!nfisisom(f(612),g),error("K1 presentation mismatch")); print("division algebra identified");
values=vector(17,j,lift(Mod(polresultant(g,1+x^j),9)));if(values!=vector(17,j,1),error("unit norm mismatch"));print("principal-unit norms modulo nine ",values);
nf=nfinit(g);pr=idealprimedec(nf,3);if(#pr!=1||pr[1][3]!=9||pr[1][4]!=1,error("local field mismatch"));
chi(z)={my(v=valuation(z,3),u=lift(Mod(z/3^v,9)));[v%3,if(u==1||u==8,0,if(u==2||u==7,1,2))]};
gens=idealstar(nf,9,2,3).gen;for(i=1,#gens,if(chi(nfeltnorm(nf,gens[i]))[2]!=0,error("nontrivial norm residue")));print("independent local norm calculation ",#gens," generators of (O_K/9)^* modulo cubes");
quit;
