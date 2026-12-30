import hashlib,sys,os,subprocess as sp,tempfile
from pathlib import Path
assert __debug__
os.chdir(Path(__file__).resolve().parent)
if __debug__:
 for l in Path("SHA256SUMS").read_text().splitlines():
  h,n=l.split('  ',1);assert hashlib.sha256(Path(n).read_bytes()).hexdigest()==h,n
 print("PASS manifest",flush=True)
quick='--quick' in sys.argv
def run(f,*a):
 p=Path(f);sp.run([sys.executable,'-B',p.name,*a],cwd=p.parent,check=True)
for n in [146,256]:
 for f in [f'H{n}.txt',f'{n}.logical',f'{n}.json']:
  assert (Path('strong')/f).read_text().split()==(Path('gaps/drop')/f).read_text().split()
assert set(range(1,31)) <= {u*2**i+v*2**j for u in (1,3) for v in (0,1,3,5) for i in range(8) for j in range(8)}
assert len(list(Path('strong').glob('H*.txt')))==40
assert len(list(Path('gaps/r42').glob('H*.txt')))==7
for f in ('negative.py','gaps/pfaffian.py','gaps/strict.py','latecheck/verify.py','binary.py','compare.py','ref224/directions.py','ref224/gap.py'):run(f)
run('base/replay.py',*(['--quick'] if quick else []))
if quick: print('QUICK PASS. Twelve exhaustive lower bounds omitted.');sys.exit()
with tempfile.TemporaryDirectory() as tmp:
 exe=Path(tmp)/'test.exe'
 sp.run(['rustc','--edition=2021','-O','base/half.rs','-o',str(exe)],check=True)
 for d,n in [('latecheck',256),('strong',146),('strong',224),('strong',256),('gaps/r42',232)]:
  sp.run([str(exe),d,str(n)],check=True)
print('COMBINED FULL PASS')
