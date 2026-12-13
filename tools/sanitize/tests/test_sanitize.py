import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sanitize


class SanitizeTests(unittest.TestCase):
    def test_replacements_and_forbidden(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            src = root / 'input.txt'
            dst = root / 'out.txt'
            src.write_text('1' * 18 + ' private' + '@example.org', encoding='utf-8')
            with patch.object(sanitize, 'ROOT', root), patch.object(sanitize.check_public, 'ROOT', root), patch.object(sys, 'argv', ['sanitize', '--src', str(src), '--dest', str(dst)]), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(sanitize.main(), 0)
            self.assertEqual(dst.read_text(encoding='utf-8'), '<DISCORD_ID> <EMAIL>')
            self.assertTrue(sanitize.forbidden(root / 'auth.json'))
            self.assertTrue(sanitize.forbidden(root / 'logs' / 'output.txt'))
            self.assertFalse(sanitize.forbidden(root / 'output.txt'))

    def test_redacted_query_passes_gate(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            src, dst = root / 'input.txt', root / 'out.txt'
            src.write_text('https://example.com/mcp?' + 'tok' + 'en=' + 'a1' * 8, encoding='utf-8')
            with patch.object(sanitize, 'ROOT', root), patch.object(sanitize.check_public, 'ROOT', root), patch.object(sys, 'argv', ['sanitize', '--src', str(src), '--dest', str(dst)]), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(sanitize.main(), 0)
            self.assertTrue(dst.read_text(encoding='utf-8').endswith('=<REDACTED>'))

    def test_dry_run(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            src, dst = root / 'input.txt', root / 'output.txt'
            src.write_text('plain', encoding='utf-8')
            with patch.object(sanitize, 'ROOT', root), patch.object(sys, 'argv', ['sanitize', '--src', str(src), '--dest', str(dst), '--dry-run']), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(sanitize.main(), 0)
            self.assertFalse(dst.exists())


if __name__ == '__main__':
    unittest.main()
