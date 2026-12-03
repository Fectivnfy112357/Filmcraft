import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys


def discover(versions=False):
    root = Path(__file__).resolve().parents[2]
    skills = {}
    for name in ('motionharness', 'video-shotcraft'):
        path = (root / name / 'SKILL.md').resolve()
        selected = str(path) if path.is_relative_to(root) and path.is_file() and os.access(path, os.R_OK) else None
        skills[name] = {'selected': selected, 'candidates': [selected] if selected else []}
    commands = {}
    for name in ('mh', 'ffmpeg', 'ffprobe'):
        executable = shutil.which(name)
        info = {'executable': executable}
        if executable and versions:
            argument = '--version' if name == 'mh' else '-version'
            result = subprocess.run([executable, argument], capture_output=True, text=True, timeout=15)
            info['returncode'] = result.returncode
            output = (result.stdout or result.stderr).strip().splitlines()
            info['version'] = output[0] if output else None
        commands[name] = info
    return {'skill_roots': [str(root)], 'skills': skills, 'commands': commands}


def main():
    parser = argparse.ArgumentParser(description='Locate Filmcraft bundled skills and check local render commands.')
    parser.add_argument('--skill-root', action='append', help='Legacy option, ignored with bundled skills.')
    parser.add_argument('--no-default-roots', action='store_true', help='Legacy option, ignored with bundled skills.')
    parser.add_argument('--versions', action='store_true')
    parser.add_argument('--require-render', action='store_true')
    parser.add_argument('--require-shotcraft', action='store_true')
    args = parser.parse_args()
    result = discover(versions=args.versions)
    errors = []
    if args.require_render:
        if not result['skills']['motionharness']['selected']:
            errors.append('Missing bundled motionharness/SKILL.md')
        for name, info in result['commands'].items():
            if not info['executable'] or info.get('returncode', 0) != 0:
                errors.append(f'Missing or failing command: {name}')
    if args.require_shotcraft and not result['skills']['video-shotcraft']['selected']:
        errors.append('Missing bundled video-shotcraft/SKILL.md')
    result['errors'] = errors
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if errors else 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, subprocess.SubprocessError) as error:
        print(json.dumps({'error': str(error)}, ensure_ascii=False), file=sys.stderr)
        sys.exit(1)
