"""The checkout and packaged router must expose the same offline guides."""
import unittest
from pathlib import Path


class ResearchGuidesTest(unittest.TestCase):
    def test_router_references(self):
        root = Path(__file__).resolve().parents[1]
        refs = Path("skills/my-router/references")
        source = root / refs
        package = root / "packages/pypi/anywhere_agents/composer" / refs
        routes = (source / "routing-table.md").read_text(encoding="utf-8")
        self.assertEqual(routes, (package / "routing-table.md").read_text(encoding="utf-8"))
        for guide in ("writing-guide", "figure-guide"):
            for name in ("README.md", "README_CN.md", "LICENSE"):
                path = Path("research") / guide / name
                with self.subTest(path=path):
                    if name != "LICENSE":
                        self.assertIn(f"]({path.as_posix()})", routes)
                    data = (source / path).read_bytes()
                    self.assertTrue(data)
                    self.assertEqual(data, (package / path).read_bytes())
