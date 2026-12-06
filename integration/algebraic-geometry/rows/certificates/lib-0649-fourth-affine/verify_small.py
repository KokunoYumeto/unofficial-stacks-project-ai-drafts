def verify_fourth_affine_square():
 from itertools import product
 actors=[g for g in product(range(8),repeat=3) if g[0]%2==0 or g[2]==(g[0]*g[1]+4*(g[0] in (5,7)))%8]
 def mul(r,s):
  c,A,B=r;d,C,D=s
  return c*d%8,(A+c*C)%8,(D+d*B)%8
 def step(r,s,hs):
  c,A,B=r;d,C,D=s;hr=H[r]
  return tuple(tuple((hs[(B+c*j)%8][i]-hs[B][i]+hr[j][(C+d*i)%8]-hr[j][C]-2*A*D*j*i)%16 for i in range(8))for j in range(8))
 ident=(1,0,0);zero=((0,)*8,)*8
 packed=('6860e8e','7830783','7470f4f','d090d09','bcb03c3','0800080','8080000')
 one=((0,)*8,)+tuple((0,)+tuple(int(v,16) for v in row)for row in packed)
 gen=(((1,1,1),one),((3,0,0),zero),((5,0,4),zero),((2,0,0),zero))
 H={ident:zero}
 for c,A,B in actors:
  if c==0:H[c,A,B]=tuple(tuple((-2*A*B*j*i)%16 for i in range(8))for j in range(8))
 queue=[ident]
 for r in queue:
  for s,hs in gen:
   t=mul(r,s)
   if t not in H:H[t]=step(r,s,hs);queue.append(t)
 assert len(H)==288 and len(queue)==224 and all(H[s]==hs for s,hs in gen)
 for r,s in product(actors,repeat=2):assert H[mul(r,s)]==step(r,s,H[s])
 return len(actors)**2*64
assert verify_fourth_affine_square()==5308416

