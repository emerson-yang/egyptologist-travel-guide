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
    save(NAME+'-lite', {NAME+'/'+p:v for p,v in skill.items()
                       if not p.startswith(('assets/locales/', 'assets/topics/'))})
    for sub, label, readme in [('locales','language-packs','references/language-packs.md'),
                               ('topics','topic-packs','references/en/topics.md')]:
        entries = {Path(p).name:v for p,v in skill.items() if p.startswith('assets/'+sub+'/')}
        save(label, {**entries, 'LICENSE':skill['LICENSE'], 'README.md':skill[readme]})
    for host in ['hermes','openclaw','workbuddy']:
        files = {p:v for p,v in skill.items() if not p.startswith('agents/')}
        body = files['SKILL.md'].decode().split('\n---\n',1)[1]
        front = ['---', 'name: '+NAME]
        if host == 'hermes':
            front.extend(['description: Read Egyptian inscriptions and explain ancient sites.',
                          'license: MIT', 'metadata: {"hermes":{"tags":["egyptology","travel","history"]}}'])
        else:
            front.append(skill['SKILL.md'].decode().splitlines()[2])
        hint = {'hermes':'Use skill_view for bundled references when available. Resolve paths from this skill, not the shell working directory.',
                'openclaw':'Resolve companion paths from {baseDir}. Use the enabled file tools and return readable inline results if attachments are unavailable.',
                'workbuddy':'通过当前技能目录读取配套资料。仅在获准的工作目录创建报告。无法显示进度时先给结论再列证据。Follow the user’s language.'}[host]
        files['SKILL.md'] = ('\n'.join(front+['---','','Release '+VERSION+'. '+hint,''])+body).encode()
        save(NAME+'-'+host, {NAME+'/'+p:v for p,v in files.items()})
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
