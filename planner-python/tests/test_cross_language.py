import json, os, subprocess, unittest
from pathlib import Path
from forge_planner.scanner import scan_repository

class CrossLanguageTests(unittest.TestCase):
    def test_cpp_scanner_contract_when_configured(self):
        scanner=os.getenv('FORGE_SCANNER')
        if not scanner: self.skipTest('FORGE_SCANNER not configured')
        root=Path(__file__).resolve().parents[2]
        raw=subprocess.check_output([scanner,str(root)], text=True)
        data=json.loads(raw)
        manifest=scan_repository(root,scanner)
        self.assertEqual(manifest.files,data['files'])
        self.assertGreater(manifest.languages.get('C++',0),0)
        self.assertGreater(manifest.languages.get('Go',0),0)
        self.assertGreater(manifest.languages.get('TypeScript',0),0)
        self.assertGreater(manifest.languages.get('Python',0),0)

if __name__=='__main__': unittest.main()
