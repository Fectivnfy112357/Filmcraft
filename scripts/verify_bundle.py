from pathlib import Path
import hashlib
import json
import zipfile


root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / 'DEPENDENCIES.lock.json').read_text())
for item in manifest['files']:
    path = root / item['path']
    data = path.read_bytes()
    if len(data) != item['bytes'] or hashlib.sha256(data).hexdigest() != item['sha256']:
        raise ValueError(f"Resource integrity mismatch: {item['path']}")
plugin = root / 'plugins/filmcraft'
metadata = json.loads((plugin / 'plugin.json').read_text())
compatibility = json.loads((plugin / '.codex-plugin/plugin.json').read_text())
version = manifest['filmcraft_version']
for entry in (metadata, compatibility):
    assert entry['name'] == 'filmcraft' and entry['version'] == version
market = json.loads((root / '.agents/plugins/marketplace.json').read_text())
assert (root / market['plugins'][0]['source']['path']).resolve() == plugin.resolve()
skill_names = {path.parent.name for path in (plugin / 'skills').glob('*/SKILL.md')}
assert skill_names == {
    'filmcraft-video', 'filmcraft-product-film', 'filmcraft-audio', 'filmcraft-review',
    'motionharness', 'video-shotcraft',
}, skill_names
archive_path = root / 'plugin-packages' / f'filmcraft-{version}.zip'
assert hashlib.sha256(archive_path.read_bytes()).hexdigest() == manifest['archive_sha256']
with zipfile.ZipFile(archive_path) as bundle:
    assert bundle.testzip() is None
    paths = [info.filename for info in bundle.infolist() if not info.is_dir()]
    source_paths = [path.relative_to(plugin).as_posix() for path in plugin.rglob('*') if path.is_file()]
    assert sorted(paths) == sorted(source_paths), set(paths).symmetric_difference(source_paths)
    for path in paths:
        assert (plugin / path).read_bytes() == bundle.read(path), path
print(json.dumps({
    'status': 'passed',
    'plugin_version': version,
    'plugin_files': len(source_paths),
    'locked_files': len(manifest['files']),
    'skills': sorted(skill_names),
}, ensure_ascii=False))
