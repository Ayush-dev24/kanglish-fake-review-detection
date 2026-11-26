"""Verify the contents of an extracted release with the standard library."""
import hashlib
import json
import sys
from pathlib import Path

root=Path(__file__).resolve().parent
manifest=json.loads((root/'RELEASE_MANIFEST.json').read_text(encoding='utf8'))
failures=[]
for relative, expected in manifest['files'].items():
    path=(root/relative).resolve()
    if not path.is_relative_to(root) or not path.is_file():
        failures.append(relative)
        continue
    with path.open('rb') as f:
        if hashlib.file_digest(f,'sha256').hexdigest()!=expected['sha256'] or path.stat().st_size!=expected['bytes']:
            failures.append(relative)
if failures:
    sys.exit('Missing or changed files: '+', '.join(failures))
print(f"Verified {len(manifest['files'])} release files for {manifest['model_version']}.")

