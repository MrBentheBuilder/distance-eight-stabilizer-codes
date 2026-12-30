"""Deterministic certificate checker for the fixed-ambient rank bound."""
from pathlib import Path
assert __debug__
root=Path(__file__).resolve().parent/'local'
for n in (135,136,143,144,160):
 d=15 if n&1 else 16
 r=40-2*d
 rows=(root/f'H{n}.txt').read_text().splitlines()
 assert len(rows)==40
 R=[int(row[:n][::-1],2) for row in rows[:d]+rows[2*d:]]
 assert len(R)==d+r
 seen=set()
 for line in (root/f'{n}.syndromes').read_text().splitlines():
  h,w=line.split()
  h,w=int(h),int(w,16)
  assert 0<w<(1<<n) and w.bit_count()<=7
  assert sum(((a&w).bit_count()&1)<<j for j,a in enumerate(R))==h<<d
  assert h not in seen
  seen.add(h)
 assert seen==set(range(1,1<<r))-({512} if n&1 else set())
 print('PASS',n,len(seen),'syndrome witnesses')
