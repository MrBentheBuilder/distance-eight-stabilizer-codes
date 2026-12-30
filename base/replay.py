import sys,subprocess as sp,hashlib,os,tempfile
from pathlib import Path
if not __debug__:raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parent
os.chdir(root)
for line in Path('SHA256SUMS').read_text().splitlines():
 h,k=line.split('  ',1)
 assert hashlib.sha256(Path(k).read_bytes()).hexdigest()==h,k
print('PASS archive checksums',flush=True)
for f in ('verify.py','barrier.py','negative.py','target143/structure.py','target143/lengths.py','target143/fixed.py'):
 p=Path(f)
 sp.run([sys.executable,'-B',p.name],cwd=p.parent,check=True)
if '--quick' in sys.argv:
 print('QUICK PASS. The eleven randomized lower-bound enumerations were skipped.')
 sys.exit()
with tempfile.TemporaryDirectory() as tmp:
 exe=Path(tmp)/'cert.exe'
 sp.run(['rustc','--edition=2021','-O','half.rs','-o',str(exe)],check=True)
 for dr,ns in [('target143',[143]),('target147',[147]),('armB',[214,216,218,219,220,223,229,231,232])]:
  sp.run([str(exe),dr,*map(str,ns)],check=True)
print('FULL PASS')
