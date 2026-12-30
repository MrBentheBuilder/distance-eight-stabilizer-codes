from pathlib import Path
import json
def rank(rows):
    rows=list(rows)
    piv=0
    for j in range(max(y.bit_length() for y in rows)):
        i=next((i for i in range(piv,len(rows)) if rows[i]>>j&1),None)
        if i==None:continue
        rows[i],rows[piv]=rows[piv],rows[i]
        for k in range(piv+1,len(rows)):
            if rows[k]>>j&1:rows[k]^=rows[piv]
        piv+=1
    return piv
def mul(x,y):
    out=0
    for j in range(8):
        if (y>>j)&1:out^=x<<j
    for j in range(14,7,-1):
        if out>>j&1:out^=285<<(j-8)
    return out
def coord(U,i):
    return sum((u>>i&1)<<j for j,u in enumerate(U))
def dot(x,y):return (x&y).bit_count()&1
def rows(A,B):return [sum(dot(x,y)<<i for i,y in enumerate(B)) for x in A]

import csv,re
if not __debug__:raise RuntimeError("Enable assertions")
def syn(x,R):return sum(dot(y,x)<<i for i,y in enumerate(R))
def lin(t,V):
 z=0
 for i,x in enumerate(V):
  if t>>i&1:z^=x
 return z
def power(x,i):
 y=1
 for _ in range(i):y=mul(x,y)
 return y
P=[1]
for i in range(255):P.append(mul(P[-1],142))
assert P[-1]==1 and set(P[:-1])==set(range(1,256))
def ev(sites,j):
 a=[power(x,j) for x in sites]
 return [sum((x>>i&1)<<b for b,x in enumerate(a)) for i in range(8)]
def read(f,n):
 L=f.read_text().splitlines()
 assert all(re.fullmatch(fr'[01]{{{n}}}\|[01]{{{n}}}',l) for l in L)
 return [int(l.replace('|','')[::-1],2) for l in L]
def direct(f,n):
 H=read(f,n);r=len(H);assert rank(H)==r
 mask=(1<<n)-1
 def sw(x):return (x>>n)+((x&mask)<<n)
 assert all(syn(sw(x),H)==0 for x in H)
 wf=f.with_suffix('.logical') if f.parent.name=='armB' else f.with_name(f'{n}.logical')
 W=wf.read_text().split();assert len(W)==8
 w=0;seen=set()
 for a in W:
  i=int(a[1:]);assert 0<=i<n and i not in seen and a[0] in 'XYZ';seen.add(i)
  w|=((a[0]!='Z')<<i)|((a[0]!='X')<<(i+n))
 assert not syn(sw(w),H) and rank(H+[w])==r+1
 return H
def algebra(f,n):
 H=direct(f,n);r=len(H);low=r==40
 d=15 if low and n%2 else 16
 j=json.loads(f.with_name(f'{n}.json').read_text())
 m=int(j['mask'],16);assert m.bit_count()==n and 0<m<1<<255
 sites=[P[i] for i in range(255) if (m>>i)&1]
 assert len(set(sites))==n and 0 not in sites
 D=H[:d];assert H[d:2*d]==[x<<n for x in D] and all(0<x<1<<n for x in D)
 V=[v%2**n for v in H[2*d:]]
 T=j['T'];s=len(V);R=D+V
 assert (j['n'],j['k'])==(n,n-r) and len(T)==s and all(0<x<1<<s for x in T)
 assert rank(T)==rank([t^(1<<i) for i,t in enumerate(T)])==s
 assert H[2*d:]==[x|(lin(t,V)<<n) for x,t in zip(V,T)]
 assert rank(R)==d+s and not any(syn(x,R) for x in D)
 assert j['G']==[syn(x,V) for x in V] and j['rankG']==rank(j['G'])
 assert rank(D+ev(sites,1)+ev(sites,2)+ev(sites,3)+ev(sites,4))==d
 assert rank(R+[x for i in range(7) for x in ev(sites,i)])==d+s
 cert=f.with_name(f'{n}.syndromes')
 if r==41 or low:
  found=set()
  for line in cert.read_text().splitlines():
   h,w=line.split();h=int(h);w=int(w,16)
   assert 0<w<1<<n and w.bit_count()<=7 and syn(w,R)==h<<d and h not in found
   found.add(h)
  assert found==set(range(1,1<<s))-({512} if low and n%2 else set())
  if low and n%2:
   g=[0,4,9,16,126,144,159] if n==135 else [4,9,24,126,160,237,246]
   a=sum(1<<sites.index(P[i]) for i in g)
   assert syn(a,R[:-1])==1<<d
   assert [syn(x,R[:-1]) for x in R[:-1]]==[0]*d+[1<<d]+[0]*8
  return len(found)
 return 0
def main():
 core=[*range(140,216),224]
 allh={};total=0
 for folder,ns in [('algebra',core),('target143/local',[135,136,143,144,160]),('algebra/trans',[216]),('algebra/r42',[223])]:
  for n in ns:
   f=Path(folder)/f'H{n}.txt'
   total+=algebra(f,n)
   k=n-len(read(f,n));allh[n]=max(k,allh.get(n,0))
   if folder=='algebra':assert k==n-41
   print('PASS algebraic',folder,n,k)
 assert total==77*511+2809
 print('PASS fixed space support witnesses',total)
 for folder,ns in [('target143',[143]),('target147',[147]),('armB',[214,216,218,219,220,223,229,231,232])]:
  for n in ns:
   f=Path(folder)/f'H{n}.txt'
   r=len(direct(f,n));assert r==(45 if folder=='armB' else 41)
   allh[n]=max(n-r,allh.get(n,0))
   print('PASS rank, commutation and logical witness only',folder,n,n-r)
 with open('explicit.csv') as fp:
  rows=list(csv.DictReader(fp))
  assert allh=={int(x['n']):int(x['explicit_k'])for x in rows}
 print("PASS earlier certificate set",len(allh),"lengths")
if __name__=='__main__':main()
