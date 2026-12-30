"""Validate the five working matrices and the obstruction in the odd-length family."""
import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import algebra as a
def solve(y,rows):
 b={}
 for i,v in enumerate(rows):
  c=1<<i
  while v:
   j=v.bit_length()
   if j in b:v^=b[j][0];c^=b[j][1]
   else:b[j]=(v,c);break
 k=0
 while y:
  v,c=b[y.bit_length()]
  k^=c;y^=v
 return k
def flat(m):
 L=[a.E[-i%255] for i in range(255)]
 P={x:i for i,x in enumerate(L) if m>>i&1}
 for u in P:
  for v in P:
   if u>=v or u^v not in P:continue
   for w in P:
    B={u,v,w,u^v,u^w,v^w,u^v^w}
    if len(B)==7 and B<=P.keys():return sorted(P[x] for x in B)
 raise ValueError()
for n in (135,136,143,144,160):
 folder=Path('local')
 rec=json.loads((folder/f'{n}.json').read_text())
 m=int(rec['mask'],16);t=rec['T'];V=[int(v,16) for v in rec['V']]
 assert m&a.Y==a.Y and m.bit_count()==n
 c=solve(m^a.full,a.A)
 D=a.D.copy()
 if n%2:
  assert c<65536
  D.pop(c.bit_length()-1)
  assert a.rank([v&m for v in a.A])==24
  assert a.prod([v&m for v in a.V],a.V)==[1]+[0]*8
  F=flat(m)
  f=sum(1<<i for i in F)
  assert a.prod(a.D+a.V,[f])==[0]*16+[1]+[0]*8
  print('7-site obstruction, original indices',F)
 else:
  assert c>=65536
  orig=a.V.copy();orig.pop(c.bit_length()-17);assert orig==V
 assert all(not a.dot(v&m,z) for v in D for z in D+V)
 G=a.prod([v&m for v in V],V)
 assert G==rec['G'] and a.rank(G)==rec['rankG']
 assert a.rank([v&m for v in D+V])==len(D)+len(V)
 assert a.rank(t)==a.rank(x^(1<<j) for j,x in enumerate(t))==len(V)
 H=[(x,0) for x in D]+[(0,x) for x in D]+list(zip(V,a.mul(t,V)))
 assert all(a.dot(x&m,b)==a.dot(z&m,y) for x,z in H for y,b in H)
 sites=[i for i in range(255) if m>>i&1]
 def word(x):return ''.join(str(x>>i&1) for i in sites)
 assert (folder/f'H{n}.txt').read_text()==''.join(word(x)+'|'+word(z)+'\n' for x,z in H)
 assert (folder/f'{n}.logical').read_text().strip()==' '.join('X'+str(sites.index(i)) for i in sites if a.Y>>i&1)
 print('PASS n',n,'relation',hex(c),'D',len(D),'V',len(V),'rank G',a.rank(G))
