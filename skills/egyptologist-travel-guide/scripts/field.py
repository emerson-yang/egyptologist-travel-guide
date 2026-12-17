"""Local image preparation and optional task timing. No network calls."""
import argparse
import csv
import json
import time
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path


def record(log, event, duration=None):
    if log:
        log.parent.mkdir(parents=True, exist_ok=True)
        row = dict(utc=datetime.now(timezone.utc).isoformat(), event=event,
                   tool_seconds=duration)
        with log.open('a', encoding='utf-8') as out:
            print(json.dumps(row, ensure_ascii=False), file=out)


def summary(log):
    """Compute deltas in log order. Preserve the previous export on failure."""
    start = prev = None
    rows = []
    with log.open(encoding='utf-8') as f:
        for number, line in enumerate(f, 1):
            row = json.loads(line)
            now = datetime.fromisoformat(row['utc'].replace('Z', '+00:00'))
            if prev is not None and now < prev:
                raise ValueError(f'Clock moved backwards at event {number}. Check log order.')
            start = start or now
            event = row['event']
            if event.lstrip().startswith(('=', '+', '-', '@')):
                event = "'" + event
            interval = 0.0 if prev is None else (now - prev).total_seconds()
            rows.append([row['utc'], event, round(interval, 3),
                         round((now-start).total_seconds(), 3), row['tool_seconds']])
            prev = now
    if not rows:
        raise ValueError('Empty event log')
    out = tempfile.NamedTemporaryFile(dir=log.parent, mode='w', encoding='utf-8-sig',
                                      newline='', delete=False)
    temp = Path(out.name)
    try:
        with out:
            writer = csv.writer(out)
            writer.writerow(['UTC', 'event', 'interval_s', 'elapsed_s', 'tool_s'])
            writer.writerows(rows)
        temp.replace(log.with_suffix('.csv'))
    finally:
        temp.unlink(missing_ok=True)


def upright(path):
    from PIL import Image, ImageOps, UnidentifiedImageError
    try:
        im = Image.open(path)
    except UnidentifiedImageError:
        try:
            from pillow_heif import register_heif_opener
        except ImportError:
            decoder = shutil.which('heif-convert')
            if not decoder or path.suffix.lower() not in ('.heic', '.heif'):
                raise SystemExit('Cannot decode. For HEIC install requirements-heic.txt or supply JPEG/PNG.')
            with tempfile.TemporaryDirectory() as tmp:
                converted = Path(tmp) / 'decoded.png'
                subprocess.run([decoder, str(path.resolve()), str(converted)],
                               check=True, stdout=subprocess.DEVNULL, timeout=90)
                if not converted.exists():
                    raise SystemExit('Select a single still image and export as JPEG/PNG.')
                return upright(converted)
        register_heif_opener()
        im = Image.open(path)
    with im:
        result = ImageOps.exif_transpose(im).convert('RGB')
        result.info.clear()
        return result


def prepare(args):
    from PIL import Image
    image = upright(args.image)
    w, h = image.size
    args.directory.mkdir(parents=True, exist_ok=True)
    def save(img, name):
        path = args.directory / (name + '.jpg')
        with path.open('xb') as out:
            img.save(out, 'JPEG', quality=95, subsampling=0)
        with Image.open(path) as check:
            check.load()
            print(path, check.size)
    if not args.crop_only:
        save(image, 'upright')
        preview = image.copy()
        preview.thumbnail((1280, 1280))
        save(preview, 'preview')
    for i, box in enumerate(args.crop, 1):
        x, y, r, b = box
        if not 0 <= x < r <= w or not 0 <= y < b <= h:
            raise ValueError('Crop outside upright image')
        save(image.crop(box), 'crop-%02d' % i)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--log', type=Path)
    sub = parser.add_subparsers(dest='action', required=True)
    prep = sub.add_parser('prepare')
    prep.add_argument('image', type=Path)
    prep.add_argument('directory', type=Path)
    prep.add_argument('--crop', nargs=4, action='append', type=int, default=[])
    prep.add_argument('--crop-only', action='store_true')
    sub.add_parser('mark').add_argument('event')
    sub.add_parser('summary')
    a = parser.parse_args()
    if a.log and a.log.suffix != '.jsonl':
        parser.error('Use a dedicated .jsonl log')
    if a.action == 'prepare':
        record(a.log, 'prepare-start')
        t = time.perf_counter()
        try:
            prepare(a)
        except (Exception, SystemExit):
            record(a.log, 'prepare-failed', time.perf_counter()-t)
            raise
        record(a.log, 'prepared', time.perf_counter()-t)
    elif not a.log:
        parser.error('Supply --log before mark or summary')
    elif a.action == 'mark':
        record(a.log, a.event)
    else:
        summary(a.log)
