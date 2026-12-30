from pathlib import Path
import json,sys
from operator import xor
from functools import reduce
from itertools import combinations
assert __debug__
def rank(rows):
 E={}
 for x in rows:
  while x:
   p=x&-x
   if p not in E:E[p]=x;break
   x^=E[p]
 return len(E)
def times(x,y):
 a=0
 while y:
  if y&1:a^=x
  y>>=1;x*=2
  if x>=256:x^=285
 return a
def powers(x):
 y=times(x,x)
 return x|(times(x,y)<<8)|(times(x,times(y,y))<<16)
P=[1]
for i in range(255):P.append(times(P[-1],142))
assert len(set(P[:255]))==255 and P[-1]==1
C=[powers(x) for x in range(256)]
def at(R,i):return sum((r>>i&1)<<j for j,r in enumerate(R))
def check(f):
 n=int(f.stem);p=json.loads(f.read_text());T=p['T']
 lines=f.with_name(f'H{n}.txt').read_text().splitlines()
 assert all(len(x)==2*n+1 and x[n]=='|' and set(x)<=set('01|') for x in lines)
 H=[int(x.replace('|','')[::-1],2)for x in lines]
 r=len(H);k=len(T);d=(r-k)//2;M=2**n-1
 def flip(x):return x>>n|(x&M)<<n
 assert all((x&flip(y)).bit_count()%2==0 for x in H for y in H)
 w=f.with_suffix('.logical').read_text().split()
 assert len(w)==8 and all(x[0]=='X' and 0<=int(x[1:])<n for x in w)
 Y=reduce(xor,(1<<int(x[1:])for x in w))
 assert Y.bit_count()==8 and not any((Y&flip(x)).bit_count()%2 for x in H)
 assert rank(H+[Y])==r+1
 D=H[:d];V=[h&M for h in H[2*d:]]
 assert all(x<=M for x in D) and D[0]==M and H[d:2*d]==[x<<n for x in D]
 assert len(T)==k and rank(T)==rank(t^(1<<i)for i,t in enumerate(T))==k
 assert all(0<t<1<<k for t in T)
 assert H[2*d:]==[v|(reduce(xor,(x for i,x in enumerate(V) if t>>i&1))<<n)for v,t in zip(V,T)]
 sites=[at(D[1:9],i) for i in range(n)]
 assert len(set(sites))==n
 if d==15:
  assert sites==(P[:255]+[0] if n==256 else [P[j] for j in range(255)if int(p['mask'],16)>>j&1])
  U=[((v>>8)&1)|((v>>13&1)<<1)|((v>>16)<<2)for v in C]
  def chk(x):
   c=C[x]>>8&255
   return sum((((c>>j)&1)^((c>>5&1)*(58>>j&1)))<<i for i,j in enumerate([1,2,3,4,6,7]))
  assert all(at(D[9:],i)==chk(x) for i,x in enumerate(sites))
  def good(x,y):return chk(x)^chk(y)^chk(x^y)==0
 else:
  assert d==9 and sites==[i for i in range(256)if int(p['mask'],16)>>i&1]
  U=[at([int(v,16)for v in p['V']],i)for i in range(256)]
  def good(x,y):return True
 assert all(at(V,i)==U[x]for i,x in enumerate(sites))
 assert rank(D+V+[sum((C[x]>>j&1)<<i for i,x in enumerate(sites)) for j in range(24)])==d+k
 R=U.copy()
 for j in range(8):
  for i in range(256):
   if i>>j&1:R[i]^=R[i^(1<<j)]
 mask=reduce(int.__or__,(v for i,v in enumerate(R)if i.bit_count()>2),0)
 S={U[0]^U[x]^U[y]^U[x^y]for x,y in combinations(range(1,256),2)if good(x,y)}
 assert mask==0
 S|={s^mask for s in S}
 assert 0 not in S
 def image(x):return sum(((t&x).bit_count()&1)<<i for i,t in enumerate(T))
 Z=set(map(image,S));B={s^image(s)for s in S}
 assert not(S&Z or S&B or Z&B)
 print('PASS',str(f),n,n-r,d,k,len(S),flush=True)
for d in ['drop','r42']:
 for f in sorted(Path(d).glob('*.json')):check(f)
