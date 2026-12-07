import argparse
import importlib.util
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location("scaffold", Path(__file__).parents[1]/"scripts/scaffold_review.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

class ScaffoldTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)/"repo"; self.root.mkdir()
        self.args = argparse.Namespace(repo_root=str(self.root), product_name="Example", scope="synthetic", slug="review", review_date="2026-12-06", output_subdir="docs/reviews", force=False)
    def test_creates_six_files(self):
        self.assertEqual(len(list(m.write_review_pack(self.args).glob("*.md"))), 6)
    def test_existing_refused_and_preserved(self):
        p=m.write_review_pack(self.args); f=p/"00-index.md";f.write_text("keeper")
        with self.assertRaises(FileExistsError):m.write_review_pack(self.args)
        self.assertEqual(f.read_text(),"keeper")
    def test_explicit_overwrite(self):
        p=m.write_review_pack(self.args);(p/"extra.txt").write_text("keeper");self.args.force=True
        m.write_review_pack(self.args);self.assertEqual((p/"extra.txt").read_text(),"keeper")
    def test_parent_escape(self):
        self.args.output_subdir="../outside"
        with self.assertRaises(ValueError):m.write_review_pack(self.args)
        self.assertFalse((self.root.parent/"outside").exists())
    def test_absolute_path(self):
        self.args.output_subdir=str(self.root.parent/"outside")
        with self.assertRaises(ValueError):m.write_review_pack(self.args)
    def test_bad_slug(self):
        self.args.slug="../../escape"
        with self.assertRaises(ValueError):m.write_review_pack(self.args)
    def test_bad_date(self):
        self.args.review_date="../../escape"
        with self.assertRaises(ValueError):m.write_review_pack(self.args)
    def test_symlink_directory(self):
        other=self.root.parent/"outside";other.mkdir();(self.root/"docs").symlink_to(other,target_is_directory=True)
        with self.assertRaises((ValueError,OSError)):m.write_review_pack(self.args)
        self.assertEqual(list(other.iterdir()),[])
    def test_hardlink_file_force(self):
        import os
        p=m.write_review_pack(self.args);victim=self.root.parent/"victim";victim.write_text("keeper")
        f=p/"00-index.md";f.unlink();os.link(victim,f);self.args.force=True
        with self.assertRaises(ValueError):m.write_review_pack(self.args)
        self.assertEqual(victim.read_text(),"keeper")
    def test_symlink_file_force(self):
        p=m.write_review_pack(self.args);victim=self.root.parent/"victim";victim.write_text("keeper")
        f=p/"00-index.md";f.unlink();f.symlink_to(victim);self.args.force=True
        with self.assertRaises((ValueError,OSError)):m.write_review_pack(self.args)
        self.assertEqual(victim.read_text(),"keeper")

if __name__ == "__main__":unittest.main()
