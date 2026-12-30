"""Optional. Use a local directory holding the twelve raw files named Johnson143, etc."""
from pathlib import Path
import sys,json,hashlib,subprocess as sp,tempfile
assert __debug__
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'base'))
from verify import direct
src=Path(sys.argv[1]).resolve()
with tempfile.TemporaryDirectory() as tmp:
 d=Path(tmp)
 for rec in json.loads((root/'johnson.json').read_bytes()):
  n=rec['n'];raw=(src/f'Johnson{n}').read_bytes()
  assert hashlib.sha256(raw).hexdigest()==rec['sha256']
  L=raw.decode().splitlines()
  assert len(L)==40 and all(len(s)==n and set(s)<=set('IXYZ') for s in L)
  f=d/f'H{n}.txt'
  f.write_text(''.join(''.join(str(int(x in 'XY'))for x in s)+'|'+''.join(str(int(x in 'ZY'))for x in s)+'\n' for s in L))
  for offset in (0,1):
   try:
    (d/f'{n}.logical').write_text(' '.join(x[0]+str(int(x[1:])-offset)for x in rec['witness'].split()))
    assert len(direct(f,n))==40
    print(n,'witness index base',offset,flush=True);break
   except AssertionError:
    if offset:raise
 if '--quick' not in sys.argv:
  exe=d/'external.exe'
  sp.run(['rustc','--edition=2021','-O',str(root/'base/half.rs'),'-o',str(exe)],check=True)
  for f in sorted(d.glob('H*.txt')):sp.run([str(exe),'.',f.stem[1:]],cwd=d,check=True)
