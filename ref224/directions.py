"""Exact directional six-set incidence counts for all 38 forbidden sites."""
assert __debug__
from itertools import combinations
from collections import Counter
def mul(a,b):
 v=0
 while b:
  if b&1:v^=a
  b>>=1;a<<=1
  if a>=256:a^=285
 return v
F=range(1,256)
c=[mul(mul(x,x),x) for x in range(256)]
v=[mul(mul(c[x],x),x) for x in range(256)]
K=Counter()
for a,b,d in combinations(range(2,256),3):
 e=a^b^d^1
 if d<e and c[a]^c[b]^c[d]^c[e]==1:
  K[1^v[a]^v[b]^v[d]^v[e]]+=1
assert not K[0]
summ=Counter()
for t in F:
 # As d varies over F*, so does 1/d, hence its use here preserves the sorted list.
 z=sorted((K[mul(t,v[d])] for d in F),reverse=True)
 assert 5*sum(z[:38])<2*sum(z)
 summ[sum(z),sum(z[:38])]+=1
print('PASS all 255 fifth moments at 38 deleted sites',summ)
