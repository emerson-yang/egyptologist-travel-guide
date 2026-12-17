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
        self.data = make(self.d, 'zh-Hans')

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
            self.data = make(self.d, 'zh-Hans')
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

    def test_timing_intervals(self):
        stamps = ['23:59:58.000', '23:59:59.250', '23:59:59.250', '00:00:03.500']
        rows = [dict(utc=('2026-01-02T' if i == 3 else '2026-01-01T') + t + '+00:00',
                     event='mark', tool_seconds=None if i < 3 else 0.125)
                for i, t in enumerate(stamps)]
        log = self.d / 'time.jsonl'
        log.write_text(''.join(json.dumps(row)+'\n' for row in rows), encoding='utf-8')
        self.invoke('field.py', '--log', log, 'summary')
        out = log.with_suffix('.csv')
        with out.open(encoding='utf-8-sig') as f:
            result = list(csv.DictReader(f))
        intervals = [float(r['interval_s']) for r in result]
        self.assertEqual(intervals, [0, 1.25, 0, 4.25])
        self.assertEqual(sum(intervals), float(result[-1]['elapsed_s']))
        self.assertEqual(result[-1]['tool_s'], '0.125')
        before = out.read_bytes()
        for bad in ['{', json.dumps(rows[0])]:
            with log.open('a') as f:
                f.write(bad + '\n')
            with self.assertRaises(subprocess.CalledProcessError):
                self.invoke('field.py', '--log', log, 'summary')
            self.assertEqual(out.read_bytes(), before)
            log.write_text(json.dumps(rows[-1])+'\n', encoding='utf-8')

    def test_review_requires_evidence(self):
        self.render()
        (self.d / 'review.json').write_text(
            json.dumps({'A': ['圆形'], 'B': ['三角形']}), encoding='utf-8')
        with self.assertRaises(subprocess.CalledProcessError) as err:
            self.invoke('render_photo_report.py', 'data.json', 'sample.png',
                        'out.html', '--review', 'review.json')
        self.assertIn(b'A: missing evidence', err.exception.stderr)
        self.assertIn(b'B: missing evidence', err.exception.stderr)

    def test_review(self):
        self.data['regions'][0]['evidence'] = '尊号末尾未读定'
        self.data['regions'][1]['evidence'] = '右侧原图'
        existing = self.render()
        review = self.d / 'review.json'
        for required in [{'A': ['尊号'], 'B': ['三角形'], 'C': ['末行']},
                         {'A': ['尊号'], 'B': ['尊号']},
                         {'A': ['三角形'], 'B': ['三角形']}, {'A': ['尊号'], 'B': ['']},
                         {'A': [], 'B': ['三角形']}]:
            review.write_text(json.dumps(required), encoding='utf-8')
            with self.assertRaises(subprocess.CalledProcessError):
                self.invoke('render_photo_report.py', 'data.json', 'sample.png',
                            'out.html', '--review', review)
            self.assertEqual((self.d / 'out.html').read_text(encoding='utf-8'), existing)
        review.write_text(json.dumps({'A': ['尊号'], 'B': ['三角形']}), encoding='utf-8')
        self.invoke('render_photo_report.py', 'data.json', 'sample.png',
                    'out.html', '--review', review)
