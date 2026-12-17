import io
import json
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from tools.demo import SKILL, SAMPLES, make

sys.path.insert(0, str(SKILL / 'scripts'))
import language_pack as pack
from render_photo_report import render


class Languages(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.d = Path(tmp.name)

    def test_demo_labels_and_positions(self):
        positions = set()
        for tag in SAMPLES:
            with self.subTest(lang=tag):
                data = make(self.d, tag)
                html = render(data, self.d / 'sample.png')
                direction = 'rtl' if tag == 'ar' else 'ltr'
                self.assertIn(f'lang="{tag}" dir="{direction}"', html)
                self.assertNotRegex(html, r'UI_[A-Z]+')
                if not tag.startswith('zh'):
                    self.assertNotRegex(html, r'[\u4e00-\u9fff]')
                positions.add(tuple(re.findall(r'class="hot"[^>]+style="([^"]+)"', html)))
                self.assertIn(pack.labels_for(tag, {})['details'], html)
        self.assertEqual(len(positions), 1)
        self.assertEqual(len(positions.pop()), 2)

    def test_fallback_and_overrides(self):
        data = make(self.d)
        del data['lang']
        html = render(data, self.d / 'sample.png')
        self.assertIn('lang="en"', html)
        for tag, expected in [('pt-BR','pt'), ('fr-CA','fr'), ('ar-EG','ar'),
                              ('zh-TW','zh-Hant'), ('zh-Hans-HK','zh-Hans')]:
            self.assertEqual(pack.locale_key(tag), expected)
        data['ui'] = {'next': '<script>bad()</script>'}
        self.assertIn('&lt;script&gt;bad()', render(data, self.d / 'sample.png'))
        for bad in ['../ar', 'fr" onclick="x', '', None]:
            with self.assertRaises(ValueError):
                pack.labels_for(bad, {})

    def test_lite_install(self):
        lite = self.d / 'lite'
        shutil.copytree(SKILL, lite, ignore=shutil.ignore_patterns('locales', '__pycache__'))
        source = SKILL / 'assets/locales/fr.json'
        script = lite / 'scripts/language_pack.py'
        data = make(self.d, 'fr')
        cmd = [sys.executable, lite / 'scripts/render_photo_report.py',
               self.d / 'data.json', self.d / 'sample.png', self.d / 'report.html']
        before = subprocess.run(cmd, capture_output=True, check=True)
        self.assertIn(b'use English', before.stderr)
        subprocess.run([sys.executable, script, 'fr', '--file', source], capture_output=True, check=True)
        after = subprocess.run(cmd, capture_output=True, check=True)
        self.assertNotIn(b'use English', after.stderr)
        self.assertIn('Réinitialiser', (self.d / 'report.html').read_text(encoding='utf-8'))
        self.assertTrue((lite / 'assets/locales/fr.json').exists())
        self.assertFalse((lite / 'assets/locales/ar.json').exists())

    def test_versioned_download(self):
        version = pack.MANIFEST['version']
        self.assertIn(f'version: "{version}"', (SKILL / 'SKILL.md').read_text(encoding='utf-8'))
        raw = (SKILL / 'assets/locales/ar.json').read_bytes()
        with patch.object(pack, 'ASSETS', self.d), patch.object(pack, 'build_opener') as opener:
            request = opener.return_value.open
            request.return_value = io.BytesIO(raw)
            target = pack.install('ar-EG', 'owner/repo')
            self.assertEqual(request.call_args.args[0], 'https://raw.githubusercontent.com/'
                             f'owner/repo/v{version}/skills/egyptologist-travel-guide/assets/locales/ar.json')
            for bad in [b'{}', b'x'*(pack.LIMIT+1)]:
                request.return_value = io.BytesIO(bad)
                with self.assertRaises(ValueError):
                    pack.install('ar', 'owner/repo')
                self.assertEqual(target.read_bytes(), raw)
