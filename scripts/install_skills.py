#!/usr/bin/env python3
"""Install repository skills once, shared by local agent applications."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys


REPOSITORY = Path(__file__).resolve().parent.parent
IGNORED = {".git", "__pycache__", "node_modules", ".DS_Store", "Thumbs.db"}


def skills(root):
    if not root.is_dir():
        return {}
    return {p.name: p for p in sorted(root.iterdir())
            if not p.name.startswith(".") and p.is_dir() and (p / "SKILL.md").is_file()}


def fingerprint(root):
    result = {}
    for directory, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in IGNORED)
        for name in sorted(files):
            if name in IGNORED or name.endswith(".pyc"):
                continue
            path = Path(directory) / name
            data = path.read_bytes()
            # Git's Windows newline conversion is not a content conflict.
            if b"\0" not in data:
                data = data.replace(b"\r\n", b"\n")
            result[path.relative_to(root).as_posix()] = hashlib.sha256(data).hexdigest()
    return result


def exists(path):
    return os.path.lexists(path)


def link_directory(source, destination):
    destination.parent.mkdir(parents=True, exist_ok=True)
    if os.name == "nt":
        # Junctions work without Developer Mode or administrator privileges.
        script = "New-Item -ItemType Junction -Path $env:SKILL_LINK -Target $env:SKILL_SOURCE | Out-Null"
        env = dict(os.environ, SKILL_LINK=str(destination), SKILL_SOURCE=str(source))
        subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", script],
                       env=env, check=True, capture_output=True, text=True)
    else:
        destination.symlink_to(source, target_is_directory=True)


def same_location(left, right):
    return left.exists() and right.exists() and left.resolve() == right.resolve()


class Installer:
    def __init__(self, home, repository, target, prefer_repository=False):
        self.home = home.resolve()
        self.repository = repository.resolve()
        self.shared = self.home / ".agents/skills"
        self.codex = self.home / ".codex/skills"
        self.antigravity = self.home / ".gemini/config/skills"
        self.legacy = [self.home / p for p in (
            ".gemini/antigravity-cli/skills", ".gemini/antigravity/skills",
            ".gemini/antigravity/global_skills", ".gemini/skills")]
        self.adapters = [self.antigravity]
        for agent in ("claude", "cursor"):
            if target in (agent, "all"):
                self.adapters.append(self.home / f".{agent}/skills")
        self.prefer_repository = prefer_repository
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
        self.backup = self.home / ".agents/skill-backups" / stamp
        self.moves = []

    def archive(self, path):
        if not exists(path):
            return
        # Validate lexical paths before moving: links themselves are archived,
        # never their targets. Only explicitly selected paths under home qualify.
        relative = path.absolute().relative_to(self.home)
        if not relative.parts or ".." in relative.parts:
            raise ValueError(f"Unsafe archive path: {path}")
        path.parent.resolve().relative_to(self.home)
        destination = self.backup / relative
        destination.parent.resolve().relative_to(self.home)
        destination.parent.mkdir(parents=True, exist_ok=True)
        path.rename(destination)
        self.moves.append({"from": str(path), "backup": str(destination)})
        self.write_journal()

    def write_journal(self):
        self.backup.mkdir(parents=True, exist_ok=True)
        (self.backup / "moves.json").write_text(json.dumps(self.moves, indent=2) + "\n", encoding="utf-8")

    def plan(self):
        repository_skills = skills(self.repository / "skills")
        if not repository_skills:
            raise ValueError("Repository has no installable skills")
        roots = [self.shared, self.codex, *self.adapters, *self.legacy]
        candidates = {}
        for root in roots:
            for name, path in skills(root).items():
                candidates.setdefault(name, []).append(path)
        for name, path in repository_skills.items():
            candidates.setdefault(name, []).append(path)
        chosen, conflicts = {}, []
        for name, paths in sorted(candidates.items()):
            unique = {str(p.resolve()): p for p in paths}
            signatures = [fingerprint(p) for p in unique.values()]
            differs = any(s != signatures[0] for s in signatures[1:])
            if differs:
                resolved = self.prefer_repository and name in repository_skills
                conflicts.append({"skill": name, "paths": [str(p) for p in unique.values()],
                                  "resolution": "repository" if resolved else "unresolved"})
            chosen[name] = repository_skills.get(name, paths[0])
        return chosen, conflicts

    def apply(self, chosen, conflicts):
        if any(c["resolution"] == "unresolved" for c in conflicts):
            raise ValueError("Unresolved skill conflicts; no files were changed")
        self.shared.mkdir(parents=True, exist_ok=True)
        for name, source in chosen.items():
            destination = self.shared / name
            # Preserve local-only skills as real folders before archiving sources.
            if source.parent != self.repository / "skills":
                resolved_source = source.resolve()
                if exists(destination) and destination.resolve() != destination.absolute():
                    self.archive(destination)
                    shutil.copytree(resolved_source, destination)
                if not exists(destination):
                    shutil.copytree(source, destination)
                continue
            if same_location(source, destination):
                continue
            self.archive(destination)
            link_directory(source, destination)
        # Codex discovers ~/.agents/skills natively. Remove legacy duplicates
        # from discovery, while leaving its managed .system directory untouched.
        if not same_location(self.codex, self.shared):
            for path in skills(self.codex).values():
                self.archive(path)
        for root in self.legacy:
            if exists(root):
                self.archive(root)
        for root in self.adapters:
            if same_location(root, self.shared):
                continue
            self.archive(root)
            link_directory(self.shared, root)
        if self.moves:
            (self.backup / "conflicts.json").write_text(json.dumps(conflicts, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", choices=["shared", "all", "codex", "antigravity", "claude", "cursor"], default="shared")
    parser.add_argument("--scope", choices=["global", "project"], default="global")
    parser.add_argument("--project-dir", type=Path)
    parser.add_argument("--home", type=Path, default=Path.home(), help=argparse.SUPPRESS)
    parser.add_argument("--repository", type=Path, default=REPOSITORY, help=argparse.SUPPRESS)
    parser.add_argument("--prefer-repository", action="store_true", help="Resolve conflicting installed versions using the repo; archive previous versions")
    parser.add_argument("--dry-run", action="store_true", help="Report installation and conflicts without changing files")
    args = parser.parse_args()
    if args.scope == "project":
        if args.project_dir is None:
            parser.error("--project-dir is required with --scope project")
        project = args.project_dir.resolve()
        installer = Installer(project, args.repository, args.target, args.prefer_repository)
        folder = {"claude": ".claude/skills", "cursor": ".cursor/skills"}.get(args.target, ".agents/skills")
        destination = project / folder
        source = args.repository.resolve() / "skills"
        if not skills(source):
            parser.error("Repository has no installable skills")
        if exists(destination) and not same_location(source, destination) and not args.prefer_repository:
            parser.error("Project destination already exists; use --prefer-repository to archive it before linking")
        print(f"Project skills: {destination} -> {source}")
        if not args.dry_run and not same_location(source, destination):
            installer.archive(destination)
            link_directory(source, destination)
        return 0
    installer = Installer(args.home, args.repository, args.target, args.prefer_repository)
    chosen, conflicts = installer.plan()
    report = {"skills": len(chosen), "shared": str(installer.shared),
              "adapters": [str(p) for p in installer.adapters], "conflicts": conflicts}
    print(json.dumps(report, indent=2), flush=True)
    if any(c["resolution"] == "unresolved" for c in conflicts):
        print("Conflicts require a choice; use --prefer-repository to keep repo versions and archive existing ones.", file=sys.stderr)
        return 2
    if not args.dry_run:
        installer.apply(chosen, conflicts)
        print(f"Installed {len(chosen)} shared skills in {installer.shared}")
        if installer.moves:
            print(f"Backups and migration journal: {installer.backup}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print(f"Installation failed: {error}", file=sys.stderr)
        sys.exit(1)
