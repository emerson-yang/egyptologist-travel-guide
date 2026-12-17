import json
import sys
import unittest
from tools.demo import SKILL

sys.path.insert(0, str(SKILL / 'scripts'))
from host_profile import resolve, CAPABILITIES


class HostProfile(unittest.TestCase):
    def test_defaults(self):
        data = json.loads((SKILL / 'references/host-profile.example.json').read_text())
        result = resolve(data, set())
        self.assertEqual(result['delivery'], 'inline')
        self.assertFalse(result['progress'] or result['vision'] or result['browser_check'])
        self.assertEqual(result['research'], 'offline')
        self.assertEqual(result['narration'], 'script')

    def test_no_privilege_escalation(self):
        for caps, expected in [({'files'}, 'inline'), ({'renderer', 'files'}, 'file'),
                               ({'attachment'}, 'inline'), (set(CAPABILITIES), 'attachment')]:
            self.assertEqual(resolve({'delivery':'attachment'}, caps)['delivery'], expected)
        with self.assertRaises(ValueError):
            resolve({'command':'run'}, set())

    def test_local_policy(self):
        result = resolve(dict(language='ar', delivery='inline', research='offline',
                              progress='single', narration='script'), set(CAPABILITIES), 'es')
        self.assertEqual(result, dict(language='es', delivery='inline', vision=True,
                                     progress=False, research='offline', narration='script',
                                     browser_check=False))
