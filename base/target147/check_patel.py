from pathlib import Path
import re,subprocess,concurrent.futures
def rank(rows):
 b={}
 for w in rows:
  while w:
   k=w&-w
   if k in b:w^=b[k]
   else:b[k]=w;break
 return len(b)
def trial(a):
 n,k,h,v=a
 assert len(v)==n and sum(c!='I' for c in v)==8 and set(v)<=set('IXYZ')
 assert all(re.fullmatch(fr'[01]{{{n}}}\|[01]{{{n}}}',x) for x in h)
 H=[int(x.replace('|',''),2) for x in h]
 x=int(''.join('1' if c in 'XY' else '0' for c in v),2)
 z=int(''.join('1' if c in 'ZY' else '0' for c in v),2)
 A=H+[(x<<n)|z]
 assert rank(A)==n-k+1
 assert not any((((u>>n)&w)^((w>>n)&u)).bit_count()%2 for u in H for w in A)
 ours=Path(f'../../H{n}.txt') if n not in [143,147] else Path(f'../algebra/H{n}.txt')
 ours=[int(x.replace('|',''),2) for x in ours.read_text().splitlines()]
 assert rank(ours+H)>n-k
 p=f'patel{n}'
 Path('p'+p+'.txt').write_text('\n'.join(h)+'\n')
 print(n,k,'rank, witness, commutation, distinct fixed basis spans PASS',flush=True)
 o=subprocess.check_output(['.\\sweep.exe',p],stderr=subprocess.DEVNULL)
 assert Path('w'+p+'.bin').stat().st_size==0
 print('PASS',o.decode().strip(),flush=True)
items=Path('patel.txt').read_text().splitlines();tasks=[]
while items:
 n,k,d=map(int,re.findall(r'\d+',items.pop(0)))
 h,items=items[:n-k],items[n-k:]
 v=items.pop(0)[10:]
 if d==8 and n>=143:tasks.append((n,k,h,v))
assert len(tasks)==9
with concurrent.futures.ThreadPoolExecutor(1) as pool:list(pool.map(trial,tasks))

