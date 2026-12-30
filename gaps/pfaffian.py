from itertools import combinations
from collections import Counter
assert __debug__
pairs=list(combinations(range(4),2))
assert pairs==[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
Z={a for a in range(1,64) if sum((a>>j&1)*(a>>(5-j)&1) for j in range(3))%2==0}
P=Counter(sum((((x>>i&1)*(y>>j&1))^((x>>j&1)*(y>>i&1)))<<k for k,(i,j) in enumerate(pairs)) for x,y in combinations(range(1,16),2))
assert Z==set(P) and len(Z)==35 and set(P.values())=={3}
D={0}|{1<<i for i in range(8)}
A=D|{j*2**k%255 for j in (3,5)for k in range(8)}
assert {x for x in range(255) if x.bit_count()<=3} <= {(a+b)%255 for a in D for b in A}
print("PASS 35 nonzero Pfaffian zeros and all 93 cubic exponents.")
