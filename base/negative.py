from verify import *
from tempfile import TemporaryDirectory
from shutil import copyfile
def tests():
 count=0
 for loc in ['algebra','target143/local','algebra/trans','algebra/r42']:
  group=list(Path(loc).glob('H*.txt')) if loc in ('algebra','target143/local') else [Path(loc)/('H216.txt' if loc.endswith('trans') else 'H223.txt')]
  for f in group:
   n=int(f.stem[1:]);low=loc=='target143/local'
   with TemporaryDirectory() as td:
    td=Path(td);q=td/f.name
    for src in [f]+list(f.parent.glob(str(n)+'.*')):copyfile(src,td/src.name)
    algebra(q,n)
    def reject(file,replacement):
     old=file.read_bytes()
     try:
      file.write_bytes(replacement.encode())
      try:algebra(q,n)
      except AssertionError:return 1
      raise ValueError(f'accepted mutant {f} {file.suffix}')
     finally:file.write_bytes(old)
    rows=q.read_text().splitlines()
    count+=reject(q,'\n'.join([rows[1]]+rows[1:]))
    count+=reject(q,'\n'.join([str(1-int(rows[0][0]))+rows[0][1:]]+rows[1:]))
    count+=reject(td/f'{n}.logical','X0 '*8)
    meta=td/f'{n}.json'
    a=json.loads(meta.read_text());a['T'][0]=0;count+=reject(meta,json.dumps(a))
    a=json.loads(meta.read_text());a['mask']=hex(int(a['mask'],16)^1);count+=reject(meta,json.dumps(a))
    if low or loc=='algebra':
     z=td/f'{n}.syndromes';count+=reject(z,'\n'.join(z.read_text().splitlines()[1:]))
 print('PASS algebraic mutations rejected',count)
if __name__=='__main__':tests()
