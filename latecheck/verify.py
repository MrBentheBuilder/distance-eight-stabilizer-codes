"""Verifies the second 256-site construction from the cyclic generator.
Use ../base/half.rs to check the minimum separately, as in README.md.
"""
assert __debug__
from pathlib import Path
here=Path(__file__).resolve().parent
f=1033
E=[1]
for i in range(1023):
 y=E[-1]*2;E.append(y if y<1024 else y^f)
g=[0,0,682,None,None,682,682,341,682,341,341,0,None,0,0,0,None,682,341,0,0]
from functools import reduce
def roots(s):
 return [j for j in range(341) if not reduce(int.__xor__,(E[(3*j*i+s*t)%1023] for i,t in enumerate(g) if t!=None))]
r=roots(1);assert len(r)==20 and len(set(E[:-1]))==1023 and E[-1]==1
R={(x+2*y)%341 for x in r for y in r}
def trace(a):return reduce(int.__xor__,[E[(a*4**i)%1023]for i in range(5)])
def rank(L):
 B={}
 for x in L:
  while x:
   p=x.bit_length()
   if p in B:x^=B[p]
   else:B[p]=x;break
 return len(B)
def Gram(m):
 return [x for x in sorted(R) if reduce(int.__xor__,(E[(3*j*x)%1023] for j in m))]
def matrix(m):
 rep=[x for x in r if x==min(x*4**i%341 for i in range(5))]
 A=[]
 for x in rep:
  for j in range(5):
   v=[trace((3*x*i+j)%1023)for i in m]
   for t in [0,341]:
    a,b=0,0
    for i,y in enumerate(v):
     z=E[(E.index(y)+t)%1023]if y else 0
     if z==1 or z==E[682]:a|=1<<i
     if z==E[341] or z==E[682]:b|=1<<i
    A.append((a,b))
 assert rank([a|(b<<len(m)) for a,b in A])==40
 assert all(((a&d)^(b&c)).bit_count()%2==0 for a,b in A for c,d in A)
 return A
M=[i for i in range(341) if trace((-3*5*i)%1023)]
A=matrix(M)

assert len(M)==256 and not Gram(M) and len(Gram(range(256)))==180
assert not R.intersection(5*(4**i+2*4**j)%341 for i in range(5) for j in range(5))
assert len(R)==181 and rank([(a&d)^(b&c)for a,b in A for c,d in A])==181
assert (here/'H256.txt').read_text().splitlines()==[format(a,'0256b')[::-1]+'|'+format(b,'0256b')[::-1]for a,b in A]
w=(here/'256.logical').read_text().split()
assert len(w)==8 and all(t[0]=='X' and 0<=int(t[1:])<256 for t in w)
y=reduce(int.__xor__,(1<<int(t[1:]) for t in w))
assert y.bit_count()==8 and rank([a|(b<<256)for a,b in A]+[y])==41
assert not any((b&y).bit_count()%2 for a,b in A)
print("PASS cyclic rank 40, orthogonality, matrix identity, puncture dimension 75 and weight-eight witness")

