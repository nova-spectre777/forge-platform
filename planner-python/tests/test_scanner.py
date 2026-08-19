import tempfile, unittest
from pathlib import Path
from forge_planner.scanner import scan_repository
class ScanTests(unittest.TestCase):
    def test_fallback(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); (root/'app.js').write_text('x'); (root/'package.json').write_text('{}')
            m=scan_repository(root, scanner=None)
            self.assertEqual(m.languages['JavaScript'],1)
            self.assertIn('migration:typescript-candidate',m.signals)
if __name__=='__main__': unittest.main()
