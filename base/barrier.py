"""Independent exhaustive scaling and packing check for the fixed GF(256) ambient-space length bound."""
from pathlib import Path
from functools import reduce
from operator import xor
import json
assert __debug__
L=[1]
for i in range(255):
 y=L[-1]<<1;L.append(y^0x11d if y>=256 else y)
assert L[-1]==1 and set(L[:255])==set(range(1,256))
log={x:i for i,x in enumerate(L[:255])}
S=json.loads(Path('packing.json').read_text())
assert len(S)==11
seen=set();checked=0
for key,sets in S.items():
 t,p=map(int,key.split(','))
 assert p in (0,1) and len(sets)==32
 for j in range(255):
  h=(L[(log[t]+5*j)%255] if t else 0,p)
  if h in seen:continue
  seen.add(h);used=set()
  for zs in sets:
   points=[L[(log[z]+j)%255] for z in zs]
   assert len(points)==6+p and len(set(points))==len(points) and used.isdisjoint(points)
   used.update(points)
   def moment(r):return reduce(xor,(L[(r*log[x])%255] for x in points),0)
   assert moment(1)==moment(3)==0 and moment(5)==h[0]
   checked+=1
assert seen=={(x,p) for x in range(256) for p in (0,1)}-{(0,0)}
assert checked==16352
print('PASS',len(seen),'nonzero syndromes, each with 32 disjoint representatives.',checked,'checked sets')
A={u*2**i%255 for u in [1,3] for i in range(8)}
B={u*2**i%255 for u in [0,1,3,5] for i in range(8)}
sums={(a+b)%255 for a in A for b in B}
assert set(range(1,31))<=sums and len(sums)==144
from verify import P,rank
m=int(json.loads(Path('algebra/224.json').read_text())['mask'],16)
assert m.bit_count()==224 and rank(P[i] for i in range(255) if not m>>i&1)==5
print('PASS 1 through 30 in D*A, 144 moments, omitted points at 224 span dimension 5.')
