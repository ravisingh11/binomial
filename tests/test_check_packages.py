"""Regression tests use temporary fictional bundles, never target code execution."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from check_packages import check_package


class PackageChecks(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.name = "binomial-example"
        self.base = self.root / "skills" / self.name
        (self.base / "references").mkdir(parents=True)
        (self.base / "agents").mkdir()
        (self.root / "LICENSE").write_text("Fictional test license\n")
        (self.base / "LICENSE").write_text("Fictional test license\n")
        (self.base / "SKILL.md").write_text(
            "---\nname: binomial-example\ndescription: Review supplied evidence.\n---\n"
            "[Example](references/worked-examples.md)\n"
        )
        (self.base / "references/worked-examples.md").write_text("Fictional example.\n")
        (self.base / "agents/openai.yaml").write_text("interface:\n  display_name: Example\n")

    def test_valid_bundle_is_unchanged(self):
        before = {p: p.read_bytes() for p in self.base.rglob("*") if p.is_file()}
        self.assertEqual(check_package(self.root, self.name), [])
        self.assertEqual(before, {p: p.read_bytes() for p in self.base.rglob("*") if p.is_file()})

    def test_missing_bundle_and_required_reference_are_reported(self):
        self.assertTrue(check_package(self.root, "absent"))
        (self.base / "references/worked-examples.md").unlink()
        errors = check_package(self.root, self.name)
        self.assertTrue(any("missing regular file" in e for e in errors))
        self.assertTrue(any("missing reference" in e for e in errors))

    def test_escape_is_rejected_even_when_destination_exists(self):
        (self.base / "references/worked-examples.md").write_text("[Outside](../../../LICENSE)\n")
        self.assertTrue(any("escapes bundle" in e for e in check_package(self.root, self.name)))

    def test_symlink_directory_and_bundle_are_rejected(self):
        (self.base / "linked").symlink_to(self.root, target_is_directory=True)
        self.assertTrue(any("symlink" in e for e in check_package(self.root, self.name)))
        (self.root / "skills/alias").symlink_to(self.base, target_is_directory=True)
        self.assertEqual(check_package(self.root, "alias"), ["bundle must be a regular directory"])

    def test_wrong_frontmatter_name_and_blank_description_are_rejected(self):
        (self.base / "SKILL.md").write_text("---\nname: other\ndescription: \n---\n")
        errors = check_package(self.root, self.name)
        self.assertTrue(any("name does not match" in e for e in errors))
        self.assertTrue(any("description" in e for e in errors))

    def test_license_mismatch_and_nonportable_path_are_reported(self):
        (self.base / "LICENSE").write_text("Different license\n")
        (self.base / "references/worked-examples.md").write_text("/Users/example/private\n")
        errors = check_package(self.root, self.name)
        self.assertTrue(any("LICENSE differs" in e for e in errors))
        self.assertTrue(any("nonportable" in e for e in errors))

    def test_invalid_utf8_is_reported_without_crashing(self):
        (self.base / "references/worked-examples.md").write_bytes(b"\xff")
        self.assertTrue(any("UTF-8" in e for e in check_package(self.root, self.name)))

    def test_file_uri_is_rejected_and_external_reference_is_not_fetched(self):
        (self.base / "references/worked-examples.md").write_text(
            "[Source](https://example.invalid/not-fetched)\n[Private](file:///private/data)\n"
        )
        errors = check_package(self.root, self.name)
        self.assertEqual(len(errors), 1)
        self.assertIn("unsupported reference", errors[0])


if __name__ == "__main__":
    unittest.main()
