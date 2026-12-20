import json, subprocess, sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class GameHeaderTests(unittest.TestCase):
    def test_generated_header_is_current(self):
        r=subprocess.run([sys.executable,str(ROOT/"tools/games/generate_header.py"),"--check"],cwd=ROOT,text=True,capture_output=True)
        self.assertEqual(r.returncode,0,r.stdout+r.stderr)
    def test_commercial_catalog_is_metadata_only(self):
        data=json.loads((ROOT/"catalog/games.json").read_text(encoding="utf-8"))
        self.assertTrue(data["games"])
        self.assertTrue(all(x["availability"]=="information_only" for x in data["games"]))
if __name__=="__main__": unittest.main()
