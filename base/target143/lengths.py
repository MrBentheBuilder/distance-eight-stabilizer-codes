import sys
sys.path.insert(0,'..')
import algebra as a
import json
from pathlib import Path
assert __debug__
assert set(range(1,31)) <= {(u*2**i+v*2**j)%255 for u in (1,3) for v in (0,1,3,5) for i in range(8) for j in range(8)}
for n,c in [(135,0x9212),(136,0x1cb0001),(143,0x6201),(144,0x1610114),(159,0x1aa0032),(160,0x8b000e)]:
 m=a.full^a.lin(c,a.A)
 assert m.bit_count()==n and all(not a.dot(m,v) for v in a.eq)
 assert a.rank(v&m for v in a.A)==24
 assert a.rank(v&m for v in a.D)==(15 if n in (135,143) else 16)
 print('PASS',n,hex(c))
