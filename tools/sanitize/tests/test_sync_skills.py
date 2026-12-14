import sys
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(TOOLS))
import sync_skills as sync


class ApplyPatchTests(unittest.TestCase):
    def test_literal_once(self):
        self.assertEqual(sync.apply_patches('a b c', [('b', 'X')], 'f'), 'a X c')

    def test_literal_wrong_count_stops(self):
        with self.assertRaises(SystemExit):
            sync.apply_patches('a b b', [('b', 'X')], 'f')
        with self.assertRaises(SystemExit):
            sync.apply_patches('a', [('b', 'X')], 'f')

    def test_literal_expected_count(self):
        self.assertEqual(sync.apply_patches('b b', [('b', 'X', 2)], 'f'), 'X X')

    def test_span(self):
        text = 'keep START drop END keep'
        self.assertEqual(sync.apply_patches(text, [('SPAN', 'START', 'END', 'mid')], 'f'), 'keep mid keep')

    def test_span_errors(self):
        with self.assertRaises(SystemExit):
            sync.apply_patches('a a END', [('SPAN', 'a', 'END', '')], 'f')
        with self.assertRaises(SystemExit):
            sync.apply_patches('START only', [('SPAN', 'START', 'END', '')], 'f')

    def test_regex_count(self):
        self.assertEqual(sync.apply_patches('a1 a2', [('RE', r'a\d', 'x', 2)], 'f'), 'x x')
        with self.assertRaises(SystemExit):
            sync.apply_patches('a1', [('RE', r'a\d', 'x', 2)], 'f')


class ClassificationTests(unittest.TestCase):
    def test_front_matter(self):
        out = sync.add_classification('---\nname: x\n---\n\n# T\n', 'SKILL.md')
        self.assertEqual(out.split('\n')[:2], ['---', sync.CLASSIFICATION])

    def test_after_h1(self):
        out = sync.add_classification('# Title\n\nBody\n', 'a.md')
        self.assertEqual(out.split('\n')[:3], ['# Title', '', sync.CLASSIFICATION])

    def test_existing_classification_stops(self):
        with self.assertRaises(SystemExit):
            sync.add_classification('---\nclassification: [X]\n---\n', 'SKILL.md')


class ConfigTests(unittest.TestCase):
    def test_hub_skill_replaces_legacy_skill(self):
        shipped = {entry[0] for entry in sync.SKILLS}
        self.assertIn('docs-hub-alignment-migration', shipped)
        self.assertNotIn('legacy-app-documentation', shipped)
        self.assertIn('legacy-app-documentation', sync.FLAGGED)

    def test_patch_keys_belong_to_shipped_skills_and_are_unique(self):
        patches = sync.load_patches()
        shipped = {entry[0] for entry in sync.SKILLS}
        for key in patches:
            self.assertIn(key.split('/', 1)[0], shipped, key)
        for key in sync.EXCLUDED_FILES:
            self.assertIn(key.split('/', 1)[0], shipped, key)

    def test_flagged_not_shipped(self):
        shipped = {entry[0] for entry in sync.SKILLS}
        self.assertFalse(shipped & set(sync.FLAGGED))

    def test_skill_files_skips_forbidden(self):
        import tempfile
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / 'demo'
            (root / '__pycache__').mkdir(parents=True)
            (root / '__pycache__' / 'x.pyc').write_bytes(b'')
            (root / 'logs').mkdir()
            (root / 'logs' / 'a.md').write_text('x')
            (root / '.env').write_text('x')
            (root / 'auth.json').write_text('x')
            (root / 'SKILL.md').write_text('x')
            (root / 'references').mkdir()
            (root / 'references' / 'r.md').write_text('x')
            self.assertEqual(sorted(sync.skill_files(root)), ['SKILL.md', 'references/r.md'])


class LibraryTests(unittest.TestCase):
    def test_library_preferred_and_merge_notes_skipped(self):
        import tempfile
        with tempfile.TemporaryDirectory() as temp:
            lib = Path(temp) / 'lib'
            skill = lib / 'cat' / 'demo'
            (skill / 'references').mkdir(parents=True)
            (skill / 'SKILL.md').write_text('x')
            (skill / 'MERGE-NOTES.md').write_text('notes')
            (skill / 'references' / 'r.md').write_text('x')
            found = sync.library_dir(lib, 'cat', 'demo')
            self.assertEqual(found, skill)
            self.assertEqual(sorted(sync.skill_files(found)), ['SKILL.md', 'references/r.md'])
            self.assertIsNone(sync.library_dir(lib, 'cat', 'other'))
            self.assertIsNone(sync.library_dir(None, 'cat', 'demo'))


if __name__ == '__main__':
    unittest.main()
