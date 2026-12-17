"""Select report UI strings or explicitly install a verified JSON language pack."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile
from urllib.request import build_opener, HTTPRedirectHandler

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
BASE = json.loads((ASSETS / 'ui.json').read_text(encoding='utf-8'))
MANIFEST = json.loads((ASSETS / 'locale-manifest.json').read_text(encoding='utf-8'))
PACKS = MANIFEST['sha256']
LIMIT = 65536


def locale_key(tag):
    if not isinstance(tag, str) or not re.fullmatch(r'[A-Za-z]{2,3}(?:-[A-Za-z0-9]{1,8})*', tag):
        raise ValueError('Expected a language tag such as en, pt-BR or zh-Hant')
    code, *parts = tag.lower().split('-')
    if code == 'zh':
        traditional = 'hant' in parts or ('hans' not in parts and {'tw', 'hk', 'mo'}.intersection(parts))
        return 'zh-Hant' if traditional else 'zh-Hans'
    return code


def verify(code, raw):
    raw = raw.replace(b'\r\n', b'\n')
    if hashlib.sha256(raw).hexdigest() != PACKS[code]:
        raise ValueError('Language pack checksum mismatch. Check release version and source.')
    labels = json.loads(raw)
    if labels.keys() != BASE['en'].keys() or not all(isinstance(s, str) and s.strip() for s in labels.values()):
        raise ValueError('Incomplete language pack')
    return labels


def labels_for(tag, custom):
    code = locale_key(tag)
    labels = BASE.get(code)
    if code in PACKS:
        path = ASSETS / 'locales' / (code + '.json')
        if path.exists():
            labels = verify(code, path.read_bytes())
    if not isinstance(custom, dict) or not custom.keys() <= BASE['en'].keys() or not all(
            isinstance(v, str) and v.strip() for v in custom.values()):
        raise ValueError('Invalid UI override')
    if labels is None and custom.keys() != BASE['en'].keys():
        print(f'No installed UI pack for {tag}. Missing labels use English.', file=sys.stderr)
    return {**(labels or BASE['en']), **custom}


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def install(tag, repo=None, source=None):
    code = locale_key(tag)
    if code not in PACKS:
        raise ValueError('Optional packs: ' + ', '.join(PACKS))
    return verified_install('locales', code + '.json', repo, source, lambda raw: verify(code, raw))


def verified_install(folder, filename, repo, source, validate):
    if source:
        with Path(source).open('rb') as f:
            raw = f.read(LIMIT + 1)
    else:
        if not repo or not re.fullmatch(r'[A-Za-z0-9-]+/[A-Za-z0-9_-][A-Za-z0-9_.-]*', repo):
            raise ValueError('Set --repo OWNER/REPO or --file PATH')
        version = MANIFEST['version']
        url = (f'https://raw.githubusercontent.com/{repo}/v{version}/skills/'
               f'egyptologist-travel-guide/assets/{folder}/{filename}')
        with build_opener(NoRedirect).open(url, timeout=12) as response:
            raw = response.read(LIMIT + 1)
    if len(raw) > LIMIT:
        raise ValueError('Resource pack too large')
    validate(raw)
    target = ASSETS / folder / filename
    target.parent.mkdir(parents=True, exist_ok=True)
    temp = tempfile.NamedTemporaryFile(dir=target.parent, delete=False)
    try:
        with temp:
            temp.write(raw)
        Path(temp.name).replace(target)
    finally:
        Path(temp.name).unlink(missing_ok=True)
    return target


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('lang')
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--file', type=Path)
    group.add_argument('--repo', help='GitHub OWNER/REPO with the matching release tag')
    args = parser.parse_args()
    try:
        print(install(args.lang, args.repo or os.getenv('EGYPTOLOGY_REPO'), args.file))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
