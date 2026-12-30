from pathlib import Path
import csv,json,io
assert __debug__
root=Path('base')
sources=json.loads((root/'screen.json').read_bytes())
for key,obj in json.loads(Path('extract.json').read_bytes()).items():sources[key]=obj['rows']
a=[-1]*257
for rows in sources.values():
 for n,k,d in rows:
  j=n-(d-8)
  if d>=8 and 1<=j<=256:a[j]=max(a[j],k+d-8)
for i in range(1,257):
 a[i]=max([a[i],a[i-1]]+[a[j]+a[i-j]for j in range(1,i) if min(a[j],a[i-j])>=0])
best={}
for x in csv.DictReader((root/'explicit.csv').open()):
 if x['explicit_k']:best[int(x['n'])]=int(x['explicit_k'])
for dr in ['strong','gaps/r42']:
 for f in Path(dr).glob('H*.txt'):
  n=int(f.stem[1:]);best[n]=max(best.get(n,0),n-len(f.read_bytes().splitlines()))
f=io.StringIO();w=csv.writer(f,lineterminator='\n')
w.writerow(['n','screen','explicit','including_lengthening','explicit_difference'])
for n in range(130,257):
 k=best.get(n);w.writerow([n,a[n],k,max(v for i,v in best.items() if i<=n),None if k is None else k-a[n]])
p=Path('comparisons.csv')
if p.exists():assert p.read_text()==f.getvalue()
else:raise FileNotFoundError(p)
print(len(best),'lengths, above comparison',[(n,best[n]-a[n]) for n in sorted(best) if best[n]>a[n]])
