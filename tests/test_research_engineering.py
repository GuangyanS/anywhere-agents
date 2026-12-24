"""Check both distributions and the consumer's opt-in skill discovery."""
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "packages/pypi/anywhere_agents/composer"
MANIFEST = Path("bootstrap/packs.yaml")
PACK = "research-engineering"


class ResearchEngineeringTest(unittest.TestCase):
    def test_skill_contract(self):
        self.assertEqual((ROOT / MANIFEST).read_bytes(), (PACKAGE / MANIFEST).read_bytes())
        packs = yaml.safe_load((ROOT / MANIFEST).read_text(encoding="utf-8"))["packs"]
        pack = next(p for p in packs if p["name"] == PACK)
        names = set()
        for slot in pack["active"]:
            skill, pointer = (Path(f["from"]) for f in slot["files"])
            name = skill.name
            names.add(name)
            for path in (pointer, skill / "SKILL.md", skill / "LICENSE", skill / "agents/openai.yaml"):
                self.assertEqual((ROOT / path).read_bytes(), (PACKAGE / path).read_bytes())
            meta = yaml.safe_load((ROOT / skill / "SKILL.md").read_text().split("---")[1])
            self.assertEqual(meta["name"], name)
            self.assertTrue(meta["description"])
            policy = yaml.safe_load((ROOT / skill / "agents/openai.yaml").read_text())["policy"]
            self.assertIs(policy["allow_implicit_invocation"], True)
        for readme in ("README.md", "README.zh-CN.md"):
            text = (ROOT / readme).read_text(encoding="utf-8")
            self.assertEqual(set(re.findall(r'\[`\$([\w-]+)`\]\(skills/', text)), names)
            anchors = {h.lower().replace(" ", "-") for h in re.findall(r"^#+ (.+)$", text, re.M)}
            self.assertIn('<a id="readme-top">', text)
            for link in re.findall(r'\]\(([^)]+)\)', text):
                if link.startswith("#"):
                    self.assertIn(link[1:], anchors | {"readme-top"})
                elif '://' not in link:
                    self.assertTrue((ROOT / link).exists(), link)

    @unittest.skipIf(os.name == "nt", "Codex skill links require POSIX")
    def test_opt_in(self):
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp) / "project"
            config = project / ".agent-config"
            config.mkdir(parents=True)
            (config / "repo").symlink_to(ROOT, target_is_directory=True)
            shutil.copy(ROOT / "AGENTS.md", config)
            env = {k: os.environ[k] for k in ("PATH", "DEVELOPER_DIR", "LANG") if k in os.environ}
            env["HOME"] = temp
            subprocess.run(["git", "init", "-q", str(project)], env=env, check=True)
            env["PYTHONPATH"] = str(ROOT / "packages/pypi")
            for enabled in (False, True):
                selection = ["aa-core-skills"] + ([PACK] if enabled else [])
                (project / "agent-config.yaml").write_text("packs: []\n")
                (project / "agent-config.local.yaml").write_text(yaml.safe_dump({"packs": selection}))
                subprocess.run([sys.executable, str(ROOT / "scripts/compose_packs.py"), "--root", str(project)],
                               check=True, env=env)
                verify = subprocess.run(
                    [sys.executable, "-c", "from anywhere_agents.cli import main; raise SystemExit(main())",
                     "pack", "verify"],
                    cwd=project, env=env, capture_output=True, text=True,
                )
                self.assertEqual(verify.returncode, 0, verify.stdout + verify.stderr)
                self.assertEqual(PACK in verify.stdout, enabled)
                for name in ("arena", "benchmark-checklist", "correct", "reflect", "show-me-your-work"):
                    self.assertEqual((project / ".agents/skills" / name / "SKILL.md").is_file(), enabled)
                    self.assertEqual((project / ".claude/commands" / (name + ".md")).is_file(), enabled)
                self.assertTrue((project / ".agents/skills/prun/SKILL.md").is_file())
