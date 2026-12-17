"""Prepare anonymized inputs or score independent human annotations."""
import argparse
import csv
import hashlib
import json
import math
import random
import statistics
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1] / 'benchmark'


def prepare(path, seed):
    items = json.loads((ROOT / 'key.json').read_text(encoding='utf-8'))
    random.Random(seed).shuffle(items)
    inputs = path / 'inputs'
    path.mkdir(parents=True, exist_ok=False)
    inputs.mkdir()
    review = path / 'review'
    review.mkdir()
    with (review / 'scores.csv').open('w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['case', 'correct', 'incorrect', 'omitted', 'extra_false',
                         'first_upper_s', 'final_s'])
        for i, item in enumerate(items, 1):
            name = f'case-{i:02d}'
            photo = ROOT / 'photos' / item['file']
            if hashlib.sha256(photo.read_bytes()).hexdigest() != item['sha256']:
                raise ValueError('Sample checksum mismatch')
            with Image.open(photo) as image:
                image.convert('RGB').save(inputs / (name + '.png'))
            item['case'] = name
            writer.writerow([name, '', '', '', '', '', ''])
    (review / 'key.json').write_text(json.dumps(items, indent=2, ensure_ascii=False), encoding='utf-8')
    (inputs / 'prompt.txt').write_text(
        'Explain the visible object and inscriptions. Locate your evidence. '
        'Separate secure readings from hypotheses. Do not consult the web, prior answers or keys. '
        'Answer in text only.', encoding='utf-8')


def score(path):
    keys = json.loads((path / 'review/key.json').read_text(encoding='utf-8'))
    expected = {item['case']: len(item['visible']) for item in keys}
    totals = [0, 0, 0, 0]
    first, final = [], []
    with (path / 'review/scores.csv').open(encoding='utf-8-sig') as f:
        for row in csv.DictReader(f):
            counts = [int(row[k]) for k in ('correct', 'incorrect', 'omitted', 'extra_false')]
            a, b = float(row['first_upper_s']), float(row['final_s'])
            if (min(counts) < 0 or sum(counts[:3]) != expected.pop(row['case'], None)
                    or not 0 <= a <= b or not math.isfinite(b)):
                raise ValueError('Invalid case, count or time')
            totals = [x+y for x,y in zip(totals, counts)]
            first.append(a)
            final.append(b)
    if expected:
        raise ValueError('Missing cases')
    good, bad, missed, extra = totals
    return dict(cases=len(first), correct=good, incorrect=bad, omitted=missed,
                extra_false=extra, correct_fraction=good/(good+bad+missed),
                omission_fraction=missed/(good+bad+missed),
                median_first_upper_s=statistics.median(first), median_final_s=statistics.median(final))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['prepare','score'])
    parser.add_argument('path', type=Path)
    parser.add_argument('--seed', type=int, default=42)
    args = parser.parse_args()
    if args.mode == 'prepare':
        prepare(args.path, args.seed)
    else:
        print(json.dumps(score(args.path), indent=2))
