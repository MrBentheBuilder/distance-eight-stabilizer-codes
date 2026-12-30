"""Direct binary certificate, independent of field arithmetic and search."""
from pathlib import Path
from itertools import combinations
from collections import defaultdict
from hashlib import sha256
import json,re
assert __debug__
def rank(vs):
 p={}
 for v in vs:
  while v:
   if v&-v in p:v^=p[v&-v]
   else:p[v&-v]=v;break
 return len(p)
def syn(x,R):return sum(((x&u).bit_count()%2)<<i for i,u in enumerate(R))
def check(f):
 d,s=(15,10) if f.parent.name=='strong' else (9,24)
 r=2*d+s; low=(1<<d)-1
 n=int(f.stem[1:]);mask=(1<<n)-1
 L=f.read_text().splitlines()
 assert len(L)==r and all(re.fullmatch(fr'[01]{{{n}}}\|[01]{{{n}}}',l) for l in L)
 H=[int(l.replace('|','')[::-1],2) for l in L]
 assert rank(H)==r
 def dual(v):return (v>>n)|((v&mask)<<n)
 assert all(syn(dual(x),H)==0 for x in H)
 D=H[:d];V=[a&mask for a in H[2*d:]]
 assert D[0]==mask and all(x<=mask for x in D)
 assert H[d:2*d]==[x<<n for x in D] and rank(D+V)==d+s
 T=json.loads((f.parent/('256.json' if d==15 else f'{n}.json')).read_text())['T']
 assert len(T)==s and all(0<=v<(1<<s) for v in T)
 assert all(syn(syn(x,T),T)==x^syn(x,T) for x in (1<<i for i in range(s)))
 col=[syn(1<<i,D+V) for i in range(n)]
 for i,c in enumerate(col):assert syn(c>>d,T)==syn(1<<i,[h>>n for h in H[2*d:]])
 assert len(set(c&low for c in col))==n
 assert len({x^y for x,y in combinations(col,2)})==n*(n-1)//2
 assert len({x^y^z for x,y,z in combinations(col,3)})==n*(n-1)*(n-2)//6
 buckets=defaultdict(list)
 for a,b in combinations(col,2):buckets[(a^b)&low].append((a^b)>>d)
 W={a^b for g in buckets.values() for a,b in combinations(g,2)}
 assert 0 not in W and not W.intersection(syn(x,T) for x in W)
 words=f.with_name(str(n)+'.logical').read_text().split()
 assert len(words)==8 and len(set(int(a[1:]) for a in words))==8
 assert all(a.startswith('X') and 0<=int(a[1:])<n for a in words)
 w=sum(1<<int(a[1:]) for a in words)
 assert not syn(dual(w),H) and rank(H+[w])==r+1
 if d==15:
  R=f.parent
  m=int((R/f'{n}.mask').read_text(),16) if n not in (146,256) else (int(json.loads((R/'146.json').read_text())['mask'],16) if n==146 else mask)
  assert m.bit_count()==n and 0<m<2**256
  U=(R/'H256.txt').read_text().splitlines()
  sites=[i for i in range(256) if m>>i&1]
  assert ['|'.join(''.join(z[i] for i in sites) for z in l.split('|')) for l in U]==L
  if n==256:
   assert len(W)==111
   assert rank([((a&b>>n)^(b&a>>n))&mask for a,b in combinations(H,2)])==154
 return n,r,len(W)
if __name__=='__main__':
 for f in sorted([*Path('strong').glob('H*.txt'),*Path('gaps/r42').glob('H*.txt')]):
  n,r,w=check(f);print('PASS',n,n-r,w,sha256(f.read_bytes()).hexdigest(),flush=True)
