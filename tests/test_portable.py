import csv
import tempfile
import unittest
import sys
from pathlib import Path
from unittest.mock import patch
from tools.demo import make, SKILL
from tools import benchmark

sys.path.insert(0, str(SKILL / 'scripts'))
import language_pack
import topic_pack
from render_photo_report import render


class Portable(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.d = Path(tmp.name)

    def test_switch(self):
        en = make(self.d)
        ar = make(self.d, 'ar')
        en['private'] = 'never-export'
        ar['title'] = '</script><script>bad()</script>'
        html = render(en, self.d / 'sample.png', [ar])
        self.assertNotIn('never-export', html)
        self.assertNotIn('<script>bad()', html)
        self.assertEqual(html.count('data:image/jpeg;base64,'), 3)
        with self.assertRaises(ValueError):
            render(en, self.d / 'sample.png', [en])
        ar['regions'].reverse()
        with self.assertRaises(ValueError):
            render(en, self.d / 'sample.png', [ar])

    def test_glossary_and_topics(self):
        with (SKILL / 'references/glossary.tsv').open(encoding='utf-8') as f:
            rows = list(csv.reader(f, delimiter='\t'))
        self.assertEqual(len({r[0] for r in rows}), len(rows))
        self.assertTrue(all(len(r) == 8 and all(r) for r in rows))
        with patch.object(language_pack, 'ASSETS', self.d):
            for name in language_pack.MANIFEST['topics']:
                src = SKILL / 'assets/topics' / (name + '.md')
                self.assertEqual(src.read_bytes(), topic_pack.install(name, source=src).read_bytes())
            with self.assertRaises(ValueError):
                topic_pack.install('sites', source=SKILL / 'LICENSE')

    def test_blind_pilot(self):
        dest = self.d / 'run'
        benchmark.prepare(dest, 57)
        self.assertEqual(len(list((dest / 'inputs').glob('*.png'))), 4)
        self.assertFalse((dest / 'inputs/key.json').exists())
        with self.assertRaises(ValueError):
            benchmark.score(dest)
        file = dest / 'review/scores.csv'
        lines = file.read_text().splitlines()
        file.write_text(lines[0]+'\n'+'\n'.join(x.split(',')[0]+',1,1,1,0,3,20' for x in lines[1:]))
        self.assertEqual(benchmark.score(dest)['correct'], 4)
        self.assertEqual(benchmark.score(dest)['median_final_s'], 20)
