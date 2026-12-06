from collections import deque
from itertools import permutations
A=(1,1,0,1); B=(1,0,-1,1)
e=(1,0,0,1)
def product(g,h):
 (u,v,z),(a,b,c,d),s=g; (x,y,t),(l,m,n,o),r=h
 X,Y=(a*x+b*y)%3,(c*x+d*y)%3
 return ((u+X)%3,(v+Y)%3,(z+t+2*(u*Y-v*X))%3),((a*l+b*n)%3,(a*m+b*o)%3,(c*l+d*n)%3,(c*m+d*o)%3),tuple(s[j] for j in r)
identity=((0,0,0),e,(0,1,2,3))
def sigma(i,vector,mat):
 p=list(range(4));p[i],p[i+1]=p[i+1],p[i]
 return vector,tuple(x%3 for x in mat),tuple(p)
a,b,c=(sigma(0,(0,0,0),A),sigma(1,(0,0,0),B),sigma(2,(1,0,2),A))
assert product(a,c)==product(c,a)
assert product(product(a,b),a)==product(product(b,a),b)
assert product(product(c,b),c)==product(product(b,c),b)
seen={identity};todo=deque([identity])
while todo:
 g=todo.popleft()
 for h in (a,b,c):
  t=product(g,h)
  if t not in seen:seen.add(t);todo.append(t)
print(len(seen),len({(v[:2],m,s) for v,m,s in seen}),len({(v,m) for v,m,s in seen}),len({(v[:2],m) for v,m,s in seen}))
