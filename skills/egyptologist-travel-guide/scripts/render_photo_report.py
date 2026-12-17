#!/usr/bin/env python3
"""Render a local photo report from JSON; requires Pillow. See html-template.md."""
import argparse
import base64
import html
import io
import json
import re
from pathlib import Path
import tempfile
import time
import subprocess
from field import upright, record
from language_pack import labels_for, locale_key

def esc(value):
    return html.escape(str(value), quote=True)

def embed(image):
    image = image.copy().convert('RGB')
    image.thumbnail((3000, 3000))
    buf = io.BytesIO()
    image.save(buf, format='JPEG', quality=88)
    return 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode('ascii')

def links(items):
    result = []
    for item in items:
        if not item['url'].startswith(('https://', 'http://')):
            raise ValueError('Source links must be HTTP(S)')
        result.append('<p><a href="%s">%s</a></p>' % (esc(item['url']), esc(item['title'])))
    return ''.join(result)

def check_review(data, expected):
    """Catch omissions against a separately recorded list, not translation errors."""
    if not isinstance(expected, dict) or not expected:
        raise ValueError('Review must map region IDs to nonempty lists of phrases')
    regions = {region['id']: region for region in data['regions']}
    if set(expected) != set(regions):
        raise ValueError(f'Review region mismatch: {sorted(set(expected) ^ set(regions))}')
    problems = []
    for rid, terms in expected.items():
        if not isinstance(terms, list) or not terms or any(
                not isinstance(term, str) or not term.strip() for term in terms):
            raise ValueError(f'Invalid review phrases for {rid}')
        region = regions[rid]
        for key in ('text', 'status', 'evidence'):
            if not isinstance(region.get(key), str) or not region[key].strip():
                problems.append(f'{rid}: missing {key}')
        for term in terms:
            if not any(term in (region.get(k) or '') for k in ('text', 'evidence')):
                problems.append(f'{rid}: recheck {term}')
    if problems:
        raise ValueError(' / '.join(problems))


def report_bundle(data, alternates):
    def urls(item):
        return [source['url'] for source in item.get('sources', [])]

    def layout(item):
        return (urls(item), [(r['id'], r['box'], urls(r)) for r in item['regions']])

    reports, seen = [], set()
    for item in [data, *alternates]:
        tag = item.get('lang', 'en')
        code = locale_key(tag)
        if tag.lower() in seen or layout(item) != layout(data):
            raise ValueError('Languages must be distinct and region IDs, boxes and source URLs must match')
        seen.add(tag.lower())
        for obj, keys in [(item, ('title', 'summary', 'limits', 'date', 'version'))] + [
                (r, ('title', 'status', 'text')) for r in item['regions']]:
            if any(not isinstance(obj.get(k), str) or not obj[k].strip() for k in keys):
                raise ValueError('Incomplete translated report')
            if any(not src.get('title') for src in obj.get('sources', [])):
                raise ValueError('Missing source title')
        for original, translated in zip([data, *data['regions']], [item, *item['regions']]):
            for key in ('background', 'direction', 'evidence'):
                if original.get(key) and not translated.get(key):
                    raise ValueError('Missing translated ' + key)
        ui = labels_for(tag, item.get('ui', {}))
        direction = 'rtl' if code in ('ar', 'fa', 'he', 'ur', 'ps', 'dv', 'yi') else 'ltr'
        # Only export public report fields, never arbitrary private keys from the input.
        def public(obj, keys):
            fields = {k: obj[k] for k in keys.split() if k in obj}
            fields['sources'] = [{'title': src['title']} for src in obj.get('sources', [])]
            return fields
        content = public(item, 'title summary limits date version background')
        content['regions'] = [public(r, 'title status text direction evidence') for r in item['regions']]
        reports.append(dict(tag=tag, ui=ui, dir=direction, data=content))
    return reports


def render(data, image_path, alternates=()):
    reports = report_bundle(data, alternates)
    tag, ui, direction_page = (reports[0][k] for k in ('tag', 'ui', 'dir'))
    image = upright(image_path)
    width, height = image.size
    cards, hotspots, nav, ids = [], [], [], []
    for region in data['regions']:
        rid = region['id']
        if not re.fullmatch('[A-Za-z][A-Za-z0-9_-]*', rid) or rid in ids or rid in 'plus minus reset labels prev next choose viewport canvas reader language speak stop speech-status translations'.split():
            raise ValueError('Region IDs must be unique safe identifiers')
        ids.append(rid)
        x, y, x2, y2 = region['box']
        if not all(type(i) is int for i in region['box']) or not (0 <= x < x2 <= width and 0 <= y < y2 <= height):
            raise ValueError('Region box outside upright image: ' + rid)
        title, status = esc(region['title']), esc(region['status'])
        text = esc(region['text']).replace('\n', '<br>')
        direction = esc(region.get('direction', ui['direction']))
        evidence = esc(region.get('evidence', ui['evidence']))
        crop = image.crop((x, y, x2, y2))
        crop.thumbnail((1100, 1100))
        cards.append(f'<article id="{rid}"><h2><bdi>{rid}</bdi> · {title}</h2><b>{status}</b><div class="pair"><img loading="lazy" src="{embed(crop)}" alt="{esc(ui["crop"])} · {title}"><div><p>{text}</p><p class="muted">{direction}</p><details><summary>{esc(ui["details"])}</summary><p>{evidence}</p>{links(region.get("sources", []))}</details></div></div></article>')
        hotspots.append(f'<a class="hot" href="#{rid}" aria-label="{title}" style="left:{100*x/width}%;top:{100*y/height}%;width:{100*(x2-x)/width}%;height:{100*(y2-y)/height}%"><span>{rid}</span></a>')
        nav.append(f'<a href="#{rid}"><bdi>{rid}</bdi> {title} · {status}</a>')
    if not ids:
        raise ValueError('At least one region is required')
    values = {key: esc(data[key.lower()]) for key in ['TITLE', 'SUMMARY', 'LIMITS', 'DATE', 'VERSION']}
    values.update(FULL=embed(image), HOT=''.join(hotspots), NAV=''.join(nav), CARDS=''.join(cards), SOURCE='<p>'+esc(data.get('background', '')).replace('\n', '<br>')+'</p>'+links(data.get('sources', [])), IDS=json.dumps(ids))
    values.update(LANG=tag, DIR=direction_page)
    values.update({'UI_' + key.upper(): esc(value) for key, value in ui.items()})
    template = (Path(__file__).resolve().parent.parent / 'assets/photo-report.html').read_text(encoding='utf-8')
    values['READER'] = (Path(__file__).resolve().parent.parent / 'assets/reader.js').read_text(encoding='utf-8')
    values['BUNDLE'] = json.dumps(reports, ensure_ascii=False).replace('<', '\\u003c')
    # One pass: never replace tokens inside inserted image data or user text.
    return re.sub(r'\b('+'|'.join(values)+r')\b', lambda match: values[match.group()], template)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('data', type=Path)
    parser.add_argument('image', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--alternate', type=Path, action='append', default=[])
    parser.add_argument('--lang', help='Report UI language, e.g. fr or pt-BR')
    parser.add_argument('--log', type=Path)
    parser.add_argument('--review', type=Path, help='Region and phrase checklist JSON')
    parser.add_argument('--check', action='store_true', help='Check in Playwright before publishing')
    args = parser.parse_args()
    if args.output.suffix.lower() != '.html' or args.output.resolve() in (args.image.resolve(), args.data.resolve(), *(p.resolve() for p in args.alternate)):
        parser.error('Choose a separate .html output')
    if args.log and args.log.suffix != '.jsonl':
        parser.error('Choose a .jsonl log')
    start = time.perf_counter()
    data = json.loads(args.data.read_text(encoding='utf-8'))
    if args.lang:
        data['lang'] = args.lang
    if args.review:
        check_review(data, json.loads(args.review.read_text(encoding='utf-8')))
        record(args.log, 'coverage-checked', time.perf_counter()-start)
        start = time.perf_counter()
    result = render(data, args.image, [json.loads(p.read_text(encoding='utf-8')) for p in args.alternate])
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=args.output.parent, suffix='.html', delete=False) as f:
        temp = Path(f.name)
    try:
        temp.write_text(result, encoding='utf-8')
        if temp.read_text(encoding='utf-8') != result or result.count('<article id=') != len(data['regions']):
            raise ValueError('Incomplete output')
        record(args.log, 'rendered', time.perf_counter()-start)
        if args.check:
            check = time.perf_counter()
            subprocess.run(['node', str(Path(__file__).with_name('check.cjs')), str(temp)], check=True)
            record(args.log, 'checked', time.perf_counter()-check)
        temp.replace(args.output)
        record(args.log, 'published-local')
    finally:
        temp.unlink(missing_ok=True)
    print(args.output)
