from pathlib import Path
import hashlib
import json
import zipfile


root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / 'DEPENDENCIES.lock.json').read_text())
checked = 0
for item in manifest['files']:
    path = root / item['path']
    data = path.read_bytes()
    if len(data) != item['bytes'] or hashlib.sha256(data).hexdigest() != item['sha256']:
        raise ValueError(f"Resource integrity mismatch: {item['path']}")
    checked += 1
plugin = root / 'plugins/filmcraft'
metadata = json.loads((plugin / 'plugin.json').read_text())
assert metadata['name'] == 'filmcraft' and metadata['version'] == '0.1.1'
market = json.loads((root / '.agents/plugins/marketplace.json').read_text())
assert (root / market['plugins'][0]['source']['path']).resolve() == plugin.resolve()
for name in ('filmcraft-video', 'filmcraft-audio', 'filmcraft-review'):
    assert (plugin / 'skills' / name / 'SKILL.md').is_file(), name
for name in ('motionharness', 'video-shotcraft'):
    assert (root / 'external-skills' / name / 'SKILL.md').is_file(), name
with zipfile.ZipFile(root / 'plugin-packages/filmcraft-0.1.1.zip') as bundle:
    assert bundle.testzip() is None
    for info in bundle.infolist():
        if not info.is_dir():
            assert (root / 'plugins' / info.filename).read_bytes() == bundle.read(info), info.filename
print(json.dumps({'status': 'passed', 'payload_files': checked, 'plugin_version': metadata['version'], 'scope': 'Resource hashes, packaged plugin parity, marketplace target and skill entry points; no rendering or creative review.'}, ensure_ascii=False))
