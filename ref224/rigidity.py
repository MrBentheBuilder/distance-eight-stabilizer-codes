assert __debug__
from itertools import combinations
from collections import Counter
def kernel(B,n):
 R={}
 for v in B:
  while v:
   a=v.bit_length()-1
   if a in R:v^=R[a]
   else:R[a]=v;break
 for j in range(n):
  if j not in R:
   v=1<<j
   for i in sorted(R):
    v |= ((R[i]&v).bit_count()%2)<<i
   yield v
def rank(Y):
 T={}
 for v in Y:
  while v:
   a=v.bit_length()
   if a not in T:T[a]=v;break
   v^=T[a]
 return len(T)
E=[1]
for i in range(254):
 z=E[-1]*2
 E.append(z if z<256 else z^285)
def rows(e):
 return [sum((E[(j*e)%255]>>i&1)<<E[j*1] for j in range(255)) for i in range(8)]
L=rows(1)
D=L+rows(3)
A=D+rows(5)+[(1<<256)-1]
P=[x&y for x,y in combinations(L,2)]
B=[x&y for x in D for y in A]+[(1<<256)-1]
M=list(kernel(B,256))
assert len(M)==111 and len(set(E))==255
Q=[(1<<256)-1]+L+P
from functools import reduce
from operator import and_
def orth(m,R):return not any((m&x).bit_count()%2 for x in R)
mon=[reduce(and_,c) for c in combinations(L,3)]
assert rank(Q+mon)==93
assert all(orth(m,Q+mon) for m in M)
def gram(m):
 return [sum(((x&y&m).bit_count()%2)<<i for i,x in enumerate(P)) for y in P]
basis={};b=[];h=[]
for m in M:
 v=sum(z<<(28*i) for i,z in enumerate(gram(m)))
 while v:
  a=v.bit_length()
  if a in basis:v^=basis[a]
  else:basis[a]=v;b.append(gram(m));h.append(m);break
assert len(b)==18
# Only a quotient basis is needed. D times every quadratic lies in degree <=4.
# Verify for every vector of M that products D*Q vanish for the kernel of gram.
extra=[x&y for x in D for y in Q]
assert rank(B+[x&y for x,y in combinations(P,2)]+extra)==rank(B+[x&y for x,y in combinations(P,2)])==163
C=Counter();cur=[0]*28;u=0
for j in range(1,1<<len(b)):
 k=(j&-j).bit_length()-1
 cur=[x^y for x,y in zip(cur,b[k])]
 u^=h[k]
 r=rank(cur)
 C[r]+=1
 if r<20:
  assert r==12 and orth(u,extra)
  print('rank-12 instance in quotient',j^(j>>1),'verified D in radical')
assert C=={26:109140,24:81940,28:44200,22:19125,20:7735,12:3}
print('PASS',C)
assert (512-32)*10<32*31*30//6
