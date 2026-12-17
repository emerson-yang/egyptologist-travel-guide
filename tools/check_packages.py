"""Check the release archives, without installing anything on the host."""
from pathlib import Path
from zipfile import ZipFile
from release import ROOT, NAME, VERSION
import re
import sys
import tempfile
import subprocess
import json
import yaml


def check(dest):
    expected = {f'{label}-{VERSION}.zip' for label in
                (NAME, NAME + '-github', 'benchmark', 'demo', 'language-packs', 'topic-packs')}
    actual = {f.name for f in dest.glob(f'*-{VERSION}.zip')}
    if actual != expected:
        raise ValueError(f'Unexpected or missing release files: {actual ^ expected}')
    archive = dest / f'{NAME}-{VERSION}.zip'
    with ZipFile(archive) as z, tempfile.TemporaryDirectory() as tmp:
        for item in z.namelist():
            if not item.startswith(NAME + '/') or '..' in item.split('/') or item.lower().endswith(('.jpg','.heic','.png','.jsonl')):
                raise ValueError(item)
        z.extractall(tmp)
        folder = Path(tmp) / NAME
        raw = (folder / 'SKILL.md').read_text(encoding='utf-8')
        _, header, body = raw.split('---', 2)
        fields = yaml.safe_load(header)
        assert fields['name'] == NAME and body.strip() and 0 < len(fields['description']) <= 1024
        assert VERSION in raw
        for ref in re.findall(r'\]\(([^)]+)\)', body):
            if '://' not in ref:
                assert (folder / ref.split('#')[0]).is_file(), ref
        for kind in ['locales','topics']:
            assert (folder / 'assets' / kind).is_dir()
        assert raw == (ROOT / 'skills' / NAME / 'SKILL.md').read_text(encoding='utf-8')
        profile = subprocess.check_output([sys.executable, folder/'scripts/host_profile.py',
            '--profile', folder/'references/host-profile.example.json', '--available', 'vision'], cwd=tmp)
        assert json.loads(profile)['delivery'] == 'inline'
        demo = ROOT / 'dist/demo/en'
        subprocess.run([sys.executable, folder/'scripts/render_photo_report.py', demo/'data.json',
                        demo/'sample.png', Path(tmp)/'test.html'], cwd=tmp, check=True,
                       stdout=subprocess.DEVNULL)
        print('Verified', archive.name)

if __name__ == '__main__':
    check(Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'dist/release')
