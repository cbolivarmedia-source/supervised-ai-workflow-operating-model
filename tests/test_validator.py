import tempfile, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"scripts"))
from validate_operating_model import validate

class ValidatorTests(unittest.TestCase):
    def test_release_passes(self): self.assertEqual(validate(), [])
    def test_detects_user_path(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); (root/"README.md").write_text("private /Users/example/file")
            self.assertTrue(any("absolute user path" in e for e in validate(root)))
    def test_detects_private_ip(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); (root/"README.md").write_text("host 192.168.1.4")
            self.assertTrue(any("private IP" in e for e in validate(root)))

if __name__=="__main__": unittest.main()
