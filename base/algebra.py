from pathlib import Path
from functools import reduce
from operator import xor
from random import Random
import json
def dot(x,y):return (x&y).bit_count()%2
def lin(c,b):return reduce(xor,(v for i,v in enumerate(b) if c>>i&1),0)
def elim(rows):
 d={}
 for x in rows:
  while x:
   i=x.bit_length()-1
   if i not in d:d[i]=x;break
   x^=d[i]
 return d
def null(rows,n):
 d=elim(rows);b=[]
 for j in range(n):
  if j in d:continue
  x=1<<j
  for i in sorted(d):x|=dot(d[i],x)<<i
  b.append(x)
 return b
def rank(r):return len(elim(r))
def prod(a,b):return [sum(dot(x,y)<<i for i,y in enumerate(b)) for x in a]
def mul(a,b):return [lin(x,b) for x in a]
rng=Random(301226)
E=[1]
for j in range(254):
 x=E[-1]<<1;E.append(x^285 if x&256 else x)
assert len(set(E))==255
def ev(b):return [sum(((E[b*i%255]>>j)&1)<<i for i in range(255)) for j in range(8)]
full=2**255-1
D=ev(-1)+ev(-3)
V=[full]+ev(-5)
A=D+V
Y=sum(1<<(i-1) for i in [10,58,93,95,117,118,136,155])
assert not any(dot(y,Y) for y in A)
eq=[d&a for d in D for a in A]
basis=null(eq,255)
free=null(eq+[1<<i for i in range(255) if Y>>i&1],255)
def gram(m):return prod([v&m for v in V],V)
def coupling(g):
 r=len(g)
 # solve linear conditions on T
 conditions=[(g[j]<<(r*i))^(g[i]<<(r*j)) for i in range(r) for j in range(i)]
 B=null(conditions,r*r)
 for k in range(500):
  t=lin(rng.getrandbits(len(B)),B)
  rows=[(t>>(i*r))&((1<<r)-1) for i in range(r)]
  if rank(rows)==r and rank(x^(1<<i) for i,x in enumerate(rows))==r:return rows
 raise ValueError(rank(g))
out=Path(__file__).resolve().parent/'algebra'
out.mkdir(exist_ok=True)
def build(m,V=V,tag=''):
 n=m.bit_count();g=prod([v&m for v in V],V);T=coupling(g)
 assert not any((x&y&m).bit_count()%2 for x in D for y in D+V)
 H=[(x,0) for x in D]+[(0,x) for x in D]+list(zip(V,mul(T,V)))
 assert all(dot(x&m,b)==dot(z&m,a) for x,z in H for a,b in H)
 assert m&Y==Y and not any(dot(a,Y) for a in D+V)
 packed=[(x&m)|((z&m)<<255) for x,z in H]
 assert rank(packed+[Y])==len(H)+1
 sites=[i for i in range(255) if m>>i&1]
 def word(x):return ''.join(str(x>>i&1) for i in sites)
 d=out/tag;d.mkdir(exist_ok=True)
 (d/f'H{n}.txt').write_bytes(''.join(word(x)+'|'+word(z)+'\n' for x,z in H).encode())
 (d/f'{n}.logical').write_bytes((' '.join('X'+str(sites.index(i)) for i in sites if Y>>i&1)+'\n').encode())
 (d/f'{n}.json').write_text(json.dumps(dict(n=n,k=n-len(H),mask=hex(m),T=T,G=g,rankG=rank(g),V=[hex(v) for v in V])))
 print(n,n-len(H),'G rank',rank(g),flush=True)
if __name__=='__main__':
 print('dim',len(basis),len(free))
 seen={}
 for t in range(200000):
  m=full^lin(rng.getrandbits(len(free)),free)
  n=m.bit_count()
  if n in seen or n<140:continue
  g=gram(m);r=rank(g)
  if r in [1,8]:continue
  build(m);seen[n]=m
 print(sorted(seen))
