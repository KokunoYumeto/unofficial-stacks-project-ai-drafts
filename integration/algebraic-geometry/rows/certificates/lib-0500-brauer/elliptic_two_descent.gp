\\ Run gp -q elliptic_two_descent.gp with PARI/GP 2.19.1.
curves = [[0,-1,1,-10,-20],[0,0,1,-1,0],[0,1,1,-2,0]];
expected_disc = [-11^5,37,389];
expected_torsion = [5,1,1];
verify(i) = {
  my(E=ellinit(curves[i]),r=ellrank(E), covers=ell2cover(E));
  if(E.disc!=expected_disc[i],error("discriminant",i));
  if(elltors(E)[1]!=expected_torsion[i],error("torsion",i));
  if(r[1]!=i-1 || r[2]!=i-1 || r[3]!=0,error("rank bounds",i));
  if(#covers!=i-1,error("cover count",i));
  for(j=1,#covers,if(!issquare(subst(covers[j][1],variable(covers[j][1]),0)),error("constant term of cover is not a square",i,j)));
  print([E.disc,r[1],r[2],r[3],#covers,elltors(E)[1]]);
}
for(i=1,#curves,verify(i));
