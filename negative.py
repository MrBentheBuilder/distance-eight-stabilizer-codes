"""Mutate temporary copies. Never write to the certificates."""
import binary, json, tempfile, shutil
from pathlib import Path
assert __debug__
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp)/'strong'
 root.mkdir()
 orig=Path('strong')
 f=root/'H256.txt'
 names=['H256.txt','256.logical','256.json']
 def reject(label,name,change):
  for fn in names:shutil.copyfile(orig/fn,root/fn)
  p=root/name
  v=p.read_text();assert v!=change(v);p.write_text(change(v))
  try:binary.check(f)
  except AssertionError:print('REJECT',label);return
  raise RuntimeError(label)
 reject('missing row',names[0],lambda s:s.split('\n',1)[1])
 reject('wrong width',names[0],lambda s:s[1:])
 reject('invalid alphabet',names[0],lambda s:'2'+s[1:])
 reject('single changed bit',names[0],lambda s:str(1-int(s[0]))+s[1:])
 reject('duplicate generator',names[0],lambda s:s.splitlines()[1]+'\n'+s.split('\n',1)[1])
 reject('bad coupling',names[2],lambda s:json.dumps(dict(json.loads(s),T=[0]*10)))
 reject('malformed logical',names[1],lambda s:' '.join(s.split()[1:]))
 reject('repeated logical site',names[1],lambda s:' '.join([s.split()[0]]*8))
 reject('logical outside domain',names[1],lambda s:' '.join(['X256']+s.split()[1:]))
 reject('false weight-eight logical',names[1],lambda s:'X0 X1 X2 X3 X4 X5 X6 X7')
print('PASS 10 mutation tests')
