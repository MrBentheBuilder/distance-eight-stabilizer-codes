from rigidity import *
# Q1 restrictions. If any linear form vanishes on the support, scale it
# to the low bit via multiplication by a field unit.
C0=B+[1<<i for i in range(256) if i&1]
assert all(not any(gram(m)) for m in kernel(C0,256))
print('A nonzero quartic has full linear span')
def spanmul(B,c):
 return reduce(lambda t,u:t^u,(v for i,v in enumerate(B) if c>>i&1),0)

for K in [113550,221672,186982]:
 f=spanmul(h,K)
 assert rank(gram(f))==12
 v=sum(((f>>x)^(f>>(x^1)))%2<<x for x in range(256))
 def diff(k):return sum(((v>>x)^(v>>(x^k)))%2<<x for x in range(256))
 R=[diff(1<<j) for j in range(8)]
 b0=[];B0=Q[:9].copy()
 for j,row in enumerate(R):
  if rank(B0+[row])>len(B0):b0.append(1<<j);B0.append(row)
 print(b0)
 D6=[sum(((x>>j)&1)<<x for x in range(64)) for j in range(6)]
 F=sum((v>>spanmul(b0,i)&1)<<i for i in range(64))
 H=D6+[x&y for x,y in combinations(D6,2)]
 nmin=64
 for j in range(1<<len(H)):
  if j:F^=H[(j&-j).bit_length()-1]
  nmin=min(nmin,F.bit_count(),64-F.bit_count())
 print('nmin',nmin)


 assert nmin==18 and len(b0)==6
Z=[x&y for x,y in combinations(P,2)];J=[]
for y in Z:
 z=sum(((y&m).bit_count()%2)<<i for i,m in enumerate(h))
 if rank([s for t,s in J]+[z])>len(J):J.append((y,z))
def hash1(m):return sum(((m&y).bit_count()%2)<<i for i,(y,z) in enumerate(J))
keys=set();reps=[];cur=[0]*28;u=0
for j in range(1,1<<len(b)):
 k=(j&-j).bit_length()-1
 cur=[x^y for x,y in zip(cur,b[k])]
 u^=h[k]
 if rank(cur)!=20 or hash1(u) in keys:continue
 reps.append(u);cnt=len(keys)
 for t in range(255):
  f=sum(1<<E[(i+t)%255] for i in range(255) if u>>E[i]&1)
  keys.add(hash1(f))

assert len(keys)==7735


assert len(reps)==51
def spectrum(f):
 t=[f]
 for j in range(8):
  z=1<<j;mask=((1<<256)-1)//((1<<z)+1)
  t.extend([((y&mask)<<z)|((y>>z)&mask) for y in t])
 index=[0]+[1<<k for k in range(8)]
 def r(x):
  c=x&1
  return sum((((x>>i)&1)^c)<<j for j,i in enumerate(index[1:]))
 u=[r(x) for x in t]
 R=Counter()
 for i in range(1,256):
  vec=[u[0]^u[i]^u[1<<j]^u[i^(1<<j)] for j in range(8)]
  ct=Counter();ct.update([0])
  W=0
  for j in range(1,256):
   rj=rank([v^w for v,w in zip(vec,[u[j]^u[i^j]^u[j^(1<<k)]^u[i^j^(1<<k)] for k in range(8)])])
   ct[rj]+=1
   W+=128-(128>>(rj//2))
  a=next(k for k in range(0,129,4) if 2*k*(256-k)>=W)
  R[(a,tuple(sorted(ct.items())))]+=1
 return R

lb=[]
for f in reps:
 p=spectrum(f)
 lb.append(sum(a[0]*b for a,b in p.items()))
assert min(lb)==16908 and min(lb)>2*38*(256-38)
print('PASS rank-20 classes',len(keys),'orbits',len(reps),'minimum derivative lower sum',min(lb))
