import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch


spec = importlib.util.spec_from_file_location("install_skills", Path(__file__).parents[1] / "scripts/install_skills.py")
installer_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer_module)
Installer = installer_module.Installer


class SharedInstallationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.home = self.root / "home"
        self.repo = self.root / "repo"

    def skill(self, root, name, content="shared instructions"):
        path = root / name
        path.mkdir(parents=True, exist_ok=True)
        (path / "SKILL.md").write_text(f"---\nname: {name}\ndescription: Test skill\n---\n{content}\n", encoding="utf-8")
        return path

    def test_shared_install_retains_local_skills_and_system_then_is_idempotent(self):
        repo_skill = self.skill(self.repo / "skills", "example")
        old = self.skill(self.home / ".codex/skills", "example")
        local = self.skill(self.home / ".gemini/config/skills", "personal")
        system = self.skill(self.home / ".codex/skills/.system", "skill-creator")
        installer = Installer(self.home, self.repo, "all")
        chosen, conflicts = installer.plan()
        self.assertEqual(conflicts, [])
        installer.apply(chosen, conflicts)
        shared = self.home / ".agents/skills"
        self.assertEqual(set(installer_module.skills(shared)), {"example", "personal"})
        self.assertTrue(system.is_dir())
        self.assertFalse(old.exists())
        self.assertTrue((installer.backup / ".codex/skills/example/SKILL.md").is_file())
        for adapter in installer.adapters:
            self.assertEqual(adapter.resolve(), shared.resolve())
        (repo_skill / "SKILL.md").write_text("updated", encoding="utf-8")
        self.assertEqual((shared / "example/SKILL.md").read_text(), "updated")
        again = Installer(self.home, self.repo, "all")
        chosen, conflicts = again.plan()
        again.apply(chosen, conflicts)
        self.assertEqual(again.moves, [])

    def test_conflict_stops_without_changes_then_preserves_old_version(self):
        self.skill(self.repo / "skills", "example", "repository")
        old = self.skill(self.home / ".codex/skills", "example", "local edit")
        installer = Installer(self.home, self.repo, "shared")
        chosen, conflicts = installer.plan()
        self.assertEqual(conflicts[0]["resolution"], "unresolved")
        with self.assertRaises(ValueError):
            installer.apply(chosen, conflicts)
        self.assertIn("local edit", (old / "SKILL.md").read_text())
        self.assertFalse(installer.shared.exists())
        approved = Installer(self.home, self.repo, "shared", prefer_repository=True)
        chosen, conflicts = approved.plan()
        approved.apply(chosen, conflicts)
        self.assertIn("repository", (approved.shared / "example/SKILL.md").read_text())
        self.assertIn("local edit", (approved.backup / ".codex/skills/example/SKILL.md").read_text())

    def test_local_only_conflict_cannot_be_overridden_by_repository_preference(self):
        self.skill(self.repo / "skills", "example")
        self.skill(self.home / ".codex/skills", "personal", "one")
        self.skill(self.home / ".gemini/config/skills", "personal", "two")
        installer = Installer(self.home, self.repo, "shared", prefer_repository=True)
        chosen, conflicts = installer.plan()
        with self.assertRaises(ValueError):
            installer.apply(chosen, conflicts)
        self.assertFalse(installer.shared.exists())

    def test_newlines_do_not_create_conflicts_but_support_files_do(self):
        repo = self.skill(self.repo / "skills", "example")
        local = self.skill(self.home / ".codex/skills", "example")
        prompt = local / "SKILL.md"
        prompt.write_bytes(prompt.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))
        installer = Installer(self.home, self.repo, "shared")
        self.assertEqual(installer.plan()[1], [])
        (local / "helper.py").write_text("custom", encoding="utf-8")
        self.assertEqual(installer.plan()[1][0]["skill"], "example")

    def test_project_install_does_not_modify_global_skills(self):
        source = self.skill(self.repo / "skills", "example")
        project = self.root / "project"
        with patch("sys.argv", ["install_skills.py", "--scope", "project",
                                "--project-dir", str(project), "--repository", str(self.repo),
                                "--home", str(self.home)]):
            self.assertEqual(installer_module.main(), 0)
        self.assertEqual((project / ".agents/skills/example").resolve(), source.resolve())
        self.assertFalse(self.home.exists())

    def test_imported_local_link_survives_archiving_original_directory(self):
        self.skill(self.repo / "skills", "example")
        local = self.skill(self.home / ".codex/skills", "personal")
        shared = self.home / ".agents/skills"
        installer_module.link_directory(local, shared / "personal")
        installer = Installer(self.home, self.repo, "shared")
        chosen, conflicts = installer.plan()
        installer.apply(chosen, conflicts)
        self.assertTrue((shared / "personal/SKILL.md").is_file())
        self.assertFalse(local.exists())


if __name__ == "__main__":
    unittest.main()
