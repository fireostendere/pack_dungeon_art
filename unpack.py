from pathlib import Path
import hashlib
import json
import os
import zipfile

base = Path(__file__).resolve().parent
index = json.loads((base / 'parts.json').read_text(encoding='utf-8'))
manifest = json.loads((base / 'manifest.json').read_text(encoding='utf-8'))
digest = lambda data: hashlib.sha256(data).hexdigest()
out = Path(index['archive'])
tmp = out.with_suffix('.zip.partial')
if out.exists() or tmp.exists():
    raise SystemExit(f'Remove or rename the existing {out.name} or {tmp.name} first.')
overall = hashlib.sha256()
with tmp.open('xb') as dest:
    for part in index['parts']:
        block = (base / part['path']).read_bytes()
        if len(block) != part['size'] or digest(block) != part['sha256']:
            raise SystemExit(f'Checksum mismatch: {part["path"]}')
        dest.write(block)
        overall.update(block)
if tmp.stat().st_size != index['size'] or overall.hexdigest() != index['sha256']:
    raise SystemExit('ZIP checksum mismatch')
with zipfile.ZipFile(tmp) as z:
    if len(z.namelist()) != index['count'] or set(z.namelist()) != set(manifest):
        raise SystemExit('Unexpected ZIP contents')
    for path, entry in manifest.items():
        block = z.read(path)
        if len(block) != entry['size'] or digest(block) != entry['sha256']:
            raise SystemExit(f'Corrupted entry: {path}')
os.replace(tmp, out)
print(f'Verified {index["count"]} entries in {out}')
