# Cyberstorm007 | github.com/Cyberstorm007
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from sourcebadge import audit


class Audit(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def test_shebang(self):
        (self.root/"a.py").write_text("#!/usr/bin/python\n# Demo\n")
        self.assertEqual(audit(self.root, "Demo")["missing"], [])

    def test_literal(self):
        (self.root/"x.js").write_text('console.log("// Demo")')
        self.assertEqual(audit(self.root, "Demo")["missing"], ["x.js"])

    def test_vendor(self):
        (self.root/"vendor").mkdir()
        (self.root/"vendor/a.py").touch()
        self.assertEqual(audit(self.root, "Demo")["checked"], 0)

    def test_html(self):
        (self.root/"a.html").write_text("<!doctype html>\n<!-- Demo -->")
        self.assertFalse(audit(self.root, "Demo")["missing"])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            audit(self.root, "")


class AdditionalCoverage(unittest.TestCase):
    def test_exclude(self):
        with TemporaryDirectory() as d:
            (Path(d)/"third_party").mkdir()
            (Path(d)/"third_party/tool.py").touch()
            (Path(d)/"mine.py").touch()
            self.assertEqual(audit(d, "Demo", ["third_party/*"])["missing"], ["mine.py"])

    def test_case(self):
        with TemporaryDirectory() as d:
            (Path(d)/"Mine.py").touch()
            self.assertEqual(audit(d, "Demo", ["mine.py"])["checked"], 1)
