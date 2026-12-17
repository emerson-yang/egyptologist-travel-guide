"""Install an optional, checksum-verified English reference."""
import argparse
import hashlib
import os
from language_pack import MANIFEST, verified_install


def install(topic, repo=None, source=None):
    digest = MANIFEST['topics'][topic]

    def verify(raw):
        if hashlib.sha256(raw.replace(b'\r\n', b'\n')).hexdigest() != digest:
            raise ValueError('Unexpected topic file. Check the release version.')

    return verified_install('topics', topic + '.md', repo, source, verify)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('topic', choices=MANIFEST['topics'])
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--file')
    group.add_argument('--repo')
    args = parser.parse_args()
    try:
        print(install(args.topic, args.repo or os.getenv('EGYPTOLOGY_REPO'), args.file))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
