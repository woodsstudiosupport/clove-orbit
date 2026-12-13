from pathlib import Path
import hashlib,sys
root=Path(__file__).resolve().parent
version,build=sys.argv[1:]
lines=[f'version={version}',f'build={int(build)}','mc=26.1.1']
for ext in ['jar','exe']:
 f=root/'downloads'/f'Clove-Orbit-{version}.{ext}'
 lines.append(ext+'='+hashlib.sha256(f.read_bytes()).hexdigest())
(root/'latest.properties').write_text('\n'.join(lines)+'\n')
