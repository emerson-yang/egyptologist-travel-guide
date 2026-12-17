"""Resolve optional host preferences against capabilities reported for this session."""
import argparse
import json
from pathlib import Path
from language_pack import locale_key

CAPABILITIES = ('vision', 'web', 'progress', 'files', 'renderer', 'attachment', 'browser', 'speech')
OPTIONS = {
    'delivery': ('auto', 'inline', 'file', 'attachment'),
    'progress': ('auto', 'single'),
    'research': ('auto', 'offline'),
    'narration': ('auto', 'script'),
}


def resolve(profile, available, language=None):
    if not isinstance(profile, dict) or set(profile) - set(OPTIONS) - {'language'}:
        raise ValueError('Unexpected host profile field')
    for field, allowed in OPTIONS.items():
        if profile.get(field, 'auto') not in allowed:
            raise ValueError('Invalid preference for ' + field)
    if set(available) - set(CAPABILITIES):
        raise ValueError('Unknown capability')
    lang = profile.get('language', 'auto')
    if lang != 'auto':
        locale_key(lang)
    if language:
        locale_key(language)
        lang = language
    delivery = profile.get('delivery', 'auto')
    if delivery == 'inline' or not {'files', 'renderer'}.issubset(available):
        delivery = 'inline'
    elif delivery != 'file' and 'attachment' in available:
        delivery = 'attachment'
    else:
        delivery = 'file'
    return dict(language=lang, delivery=delivery, vision='vision' in available,
                progress='progress' in available and profile.get('progress') != 'single',
                research='online' if 'web' in available and profile.get('research') != 'offline' else 'offline',
                narration='local' if 'speech' in available and profile.get('narration') != 'script' else 'script',
                browser_check='browser' in available and delivery != 'inline')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--profile', type=Path)
    parser.add_argument('--available', nargs='*', choices=CAPABILITIES, default=[])
    parser.add_argument('--language', help='Language explicitly requested for this task')
    args = parser.parse_args()
    try:
        data = json.loads(args.profile.read_text(encoding='utf-8')) if args.profile else {}
        print(json.dumps(resolve(data, set(args.available), args.language), indent=2))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
