"""Extra finite controls on the general family. No search routines required."""
from verify import rank,syn
assert __debug__
def primitive(m):
 for p in range((1<<m)+1,2<<m,2):
  E=[];x=1
  while True:
   E.append(x);x*=2
   if x>=1<<m:x^=p
   if x==1 or len(E)==(1<<m)-1:break
  if len(E)==(1<<m)-1 and x==1:return E,p
 raise RuntimeError()
def run(m):
 E,p=primitive(m);_,q=primitive(m+1)
 N=(1<<m)-1;I=[i for i,x in enumerate(E) if x>=32];n=len(I)
 assert n==2**m-32 and len(set(E))==N
 def rows(j):return [sum(((E[(i*j)%N]>>k)&1)<<l for l,i in enumerate(I)) for k in range(m)]
 D=rows(1)+rows(3);V=[2**n-1]+rows(5)
 T=[1<<j for j in range(1,m+1)]+[q^(1<<(m+1))]
 assert rank(T)==rank(t^(1<<i) for i,t in enumerate(T))==m+1
 H=D+[x<<n for x in D]+[x|(sum0(t,V)<<n) for x,t in zip(V,T)]
 assert rank(H)==5*m+1 and not any(syn((h>>n)|((h%(2**n))<<n),H) for h in H)
 Y=sum(1<<l for l,i in enumerate(I) if 32<=E[i]<40)
 assert Y.bit_count()==8 and syn(Y<<n,H)==0 and rank(H+[Y])==len(H)+1
 assert rank(D+rows(2)+rows(4))==2*m
 assert rank(D+V+rows(0)+rows(6))==3*m+1
 print('PASS',m,hex(p),hex(q),n,n-len(H),len(H))
def sum0(t,V):
 a=0
 for i,x in enumerate(V):
  if t>>i&1:a^=x
 return a
if __name__=='__main__':
 assert set(range(1,31))<={u*2**i+v*2**j for i in range(8) for j in range(8) for u in [1,3] for v in [0,1,3,5]}
 for m in range(8,14):run(m)
