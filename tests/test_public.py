import csv
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from PIL import Image
from tools.demo import SKILL, make

class Reports(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.d = Path(tmp.name)
        self.data = make(self.d)

    def invoke(self, script, *args):
        return subprocess.run([sys.executable, SKILL / 'scripts' / script, *args],
                              cwd=self.d, check=True, capture_output=True)

    def render(self):
        (self.d / 'data.json').write_text(json.dumps(self.data), encoding='utf-8')
        self.invoke('render_photo_report.py', 'data.json', 'sample.png', 'out.html')
        return (self.d / 'out.html').read_text(encoding='utf-8')

    def test_render(self):
        self.data['regions'][0]['text'] = '<script>oops</script> TITLE'
        html = self.render()
        self.assertIn(self.data['limits'], html)
        self.assertIn('&lt;script&gt;oops&lt;/script&gt; TITLE', html)
        self.assertEqual(html.count('data:image/jpeg;base64,'), 3)
        self.assertNotIn('莎草纸', html)

    def test_preserve(self):
        original = self.render()
        for bad in [dict(id='A'), dict(id='next'), dict(box=[0, 0, 999, 480]),
                    dict(sources=[dict(url='javascript:alert(1)', title='test')])]:
            self.data = make(self.d)
            self.data['regions'][1].update(bad)
            with self.assertRaises(subprocess.CalledProcessError):
                self.render()
            self.assertEqual((self.d / 'out.html').read_text(encoding='utf-8'), original)

    def test_exif_and_log(self):
        exif = Image.Exif()
        exif[274] = 6
        exif[270] = 'private'
        Image.new('RGB', (20, 40)).save(self.d / 'in.jpg', exif=exif)
        self.invoke('field.py', '--log', 'log.jsonl', 'prepare', 'in.jpg', 'view',
                    '--crop', '0', '0', '30', '20')
        with Image.open(self.d / 'view/upright.jpg') as im:
            self.assertEqual(im.size, (40, 20))
            self.assertFalse(im.getexif())
        self.invoke('field.py', '--log', 'log.jsonl', 'summary')
        with (self.d / 'log.csv').open(encoding='utf-8-sig') as f:
            self.assertEqual(list(csv.reader(f))[-1][1], 'prepared')

    def test_links(self):
        for path in SKILL.rglob('*.md'):
            for link in re.findall(r'\]\(([^)]+)\)', path.read_text(encoding='utf-8')):
                if '://' not in link:
                    self.assertTrue((path.parent / link.split('#')[0]).exists(), link)
