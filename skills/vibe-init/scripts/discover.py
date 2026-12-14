"""Resolve vibe-init setup scope without modifying any repository."""
import argparse
import json
import os
from pathlib import Path
import subprocess


SKIP = {"node_modules", "vendor", "dist", "build", "bin", "obj", "target", "coverage"}


def git_root(path):
    result = subprocess.run(
        ["git", "--no-optional-locks", "-C", str(path), "rev-parse", "--show-toplevel"],
        capture_output=True, text=True, check=False,
        env={**os.environ, "LC_ALL": "C"},
    )
    if result.returncode == 0:
        return Path(result.stdout.rstrip("\n")).resolve()
    if "not a git repository" not in result.stderr.lower():
        raise ValueError(result.stderr.strip() or "Git discovery failed")
    return None


def is_toolkit(path):
    return all((path / "skills" / name / "SKILL.md").is_file()
               for name in ("vibe-init", "diagram-design"))


def discover(path, workspace=False):
    path = path.resolve(strict=True)
    if not path.is_dir():
        raise ValueError("Open a directory")
    root = git_root(path)
    skipped = []
    if root:
        if workspace or is_toolkit(root):
            raise ValueError("Open the project or an untracked parent of sibling repositories")
        roots = [root]
    else:
        roots = []
        for child in sorted(path.iterdir()):
            if child.name.startswith(".") or child.name in SKIP or child.is_symlink():
                continue
            marker = child / ".git"
            if not child.is_dir() or not marker.exists() or is_toolkit(child):
                continue
            try:
                if git_root(child) == child:
                    roots.append(child)
                else:
                    skipped.append(child.name)
            except (ValueError, OSError):
                skipped.append(child.name)
    mode = "none"
    output = None
    if roots:
        mode = "workspace" if workspace or len(roots) > 1 else "single"
        output = path if mode == "workspace" else roots[0]
    return {"mode": mode, "output": str(output) if output else None,
            "roots": list(map(str, roots)), "skipped": skipped}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--workspace", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(discover(args.directory, args.workspace), indent=2))
    except (ValueError, OSError) as exc:
        parser.exit(2, f"{exc}\n")
