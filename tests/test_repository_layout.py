"""Current checkout layout and reader-document contracts, not model behavior."""
from __future__ import annotations

import re
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


class RepositoryLayoutTests(unittest.TestCase):
    def test_retired_material_is_not_in_current_checkout(self):
        for relative in ("legacy", "docs/reviews"):
            with self.subTest(path=relative):
                self.assertFalse((ROOT / relative).exists(), relative)

    def test_readme_routes_to_current_reader_documents(self):
        readme = (ROOT / "README.md").read_text()
        for relative in (
            "docs/installation.md", "docs/migration.md", "MAINTAINING.md", "SOURCES.md",
        ):
            with self.subTest(path=relative):
                self.assertTrue((ROOT / relative).is_file(), relative)
                self.assertIn(f"]({relative})", readme)

    def test_local_reader_document_links_resolve_inside_repository(self):
        pages = list(ROOT.glob("*.md")) + list((ROOT / "docs").rglob("*.md"))
        for page in pages:
            # This checks inline link destinations, not remote URLs or heading anchors.
            for href in re.findall(r"\]\(([^)\s]+)\)", page.read_text()):
                parsed = urlsplit(href)
                if parsed.scheme or parsed.netloc or not parsed.path:
                    continue
                target = (page.parent / unquote(parsed.path)).resolve()
                with self.subTest(page=str(page.relative_to(ROOT)), href=href):
                    self.assertTrue(target.is_relative_to(ROOT.resolve()))
                    self.assertTrue(target.exists(), str(target))

    def test_current_skills_keep_their_license_notices(self):
        expected = {
            "LICENSE.superpowers.txt": (
                "dev-baseline", "design-workflow", "execute-work",
                "systematic-debugging", "test-driven-development",
                "code-review-workflow", "verification-before-completion",
            ),
            "LICENSE.ok-skills.txt": ("design-workflow", "systematic-debugging"),
            "LICENSE.mattpocock.txt": ("design-workflow",),
        }
        for filename, skills in expected.items():
            for skill in skills:
                path = ROOT / "skills" / skill / filename
                with self.subTest(path=str(path.relative_to(ROOT))):
                    self.assertFalse(path.is_symlink())
                    self.assertTrue(path.is_file())
                    self.assertTrue(path.read_text().strip())

    def test_python_generated_files_are_ignored(self):
        patterns = set((ROOT / ".gitignore").read_text().splitlines())
        self.assertTrue({"__pycache__/", "*.py[cod]", ".pytest_cache/"}.issubset(patterns))


if __name__ == "__main__":
    unittest.main()
