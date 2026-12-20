import subprocess,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class NativeStoreCatalogTests(unittest.TestCase):
    def test_generated_header_is_current(self):
        r=subprocess.run([sys.executable,str(ROOT/"tools/store/generate_native_catalog.py"),"--check"],cwd=ROOT,text=True,capture_output=True)
        self.assertEqual(r.returncode,0,r.stdout+r.stderr)
if __name__=="__main__": unittest.main()
