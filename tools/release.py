"""Build distributable ZIPs from tracked files only. Never upload or push."""
import argparse
import hashlib
import json
import subprocess
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
NAME = 'egyptologist-travel-guide'
PREFIX = 'skills/' + NAME + '/'
VERSION = json.loads((ROOT / PREFIX / 'assets/locale-manifest.json').read_text())['version']


def bundle(path, entries):
    with ZipFile(path, 'w', compression=ZIP_DEFLATED) as z:
        for name, data in sorted(entries.items()):
            info = ZipInfo(name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, data, compress_type=ZIP_DEFLATED)
    with ZipFile(path) as z:
        if z.testzip():
            raise ValueError('Archive verification failed')


def build(dest):
    files = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT).decode().split('\0')
    tracked = {p:(ROOT / p).read_bytes() for p in files if p}
    dest.mkdir(parents=True, exist_ok=True)
    packages = {}

    def save(label, entries):
        filename = f'{label}-{VERSION}.zip'
        bundle(dest / filename, entries)
        packages[filename] = hashlib.sha256((dest / filename).read_bytes()).hexdigest()

    skill = {p[len(PREFIX):]:v for p,v in tracked.items() if p.startswith(PREFIX)}
    if ('"version": "'+VERSION+'"').encode() not in skill['SKILL.md']:
        raise ValueError('Inconsistent version')
    save(NAME+'-github', {NAME+'/'+p:v for p,v in tracked.items()})
    save(NAME, {NAME+'/'+p:v for p,v in skill.items()})
    for sub, label, readme in [('locales','language-packs','references/language-packs.md'),
                               ('topics','topic-packs','references/en/topics.md')]:
        entries = {Path(p).name:v for p,v in skill.items() if p.startswith('assets/'+sub+'/')}
        save(label, {**entries, 'LICENSE':skill['LICENSE'], 'README.md':skill[readme]})
    demo = ROOT / 'dist/demo'
    if not (demo / 'multilingual.html').is_file():
        raise ValueError('Run python tools/demo.py --all first')
    save('demo', {**{str(p.relative_to(demo).as_posix()):p.read_bytes()
                     for p in [demo/'index.html', demo/'multilingual.html',
                               *[demo/tag/'report.html' for tag in ['en','fr','es','pt','ar','zh-Hans','zh-Hant']]]},
                  'LICENSE':skill['LICENSE']})
    save('benchmark', {p:v for p,v in tracked.items() if p.startswith('benchmark/') or p in ('LICENSE','tools/benchmark.py')})
    (dest / f'SHA256-{VERSION}.txt').write_text(
        ''.join(f'{digest}  {name}\n' for name,digest in sorted(packages.items())), encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', type=Path, default=ROOT/'dist/release')
    build(parser.parse_args().out)
