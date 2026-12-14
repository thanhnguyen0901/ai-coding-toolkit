import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "skills/vibe-init/scripts/discover.py"


class DiscoveryTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.parent = Path(temp.name).resolve()

    def repo(self, name):
        path = self.parent / name
        subprocess.run(["git", "init", "-q", str(path)], check=True)
        return path

    def run_cli(self, path, *options):
        return subprocess.run([sys.executable, str(SCRIPT), str(path), *options],
                              capture_output=True, text=True)

    def test_scope_transitions(self):
        def scope(*args):
            return json.loads(self.run_cli(*args).stdout)
        self.assertEqual(scope(self.parent)["mode"], "none")
        repo = self.repo("first repo")
        self.assertEqual(scope(self.parent)["output"], str(repo))
        self.assertEqual(scope(self.parent, "--workspace")["output"], str(self.parent))
        self.assertEqual(scope(repo)["mode"], "single")
        self.assertNotEqual(self.run_cli(repo, "--workspace").returncode, 0)
        self.repo("vendor")
        self.assertEqual(scope(self.parent)["roots"], [str(repo)])
        second = self.repo("second")
        self.assertEqual(scope(self.parent)["roots"], [str(repo), str(second)])
        self.assertEqual(scope(self.parent)["mode"], "workspace")
        self.assertFalse((self.parent / ".git").exists())

    def test_linked_worktree(self):
        repo = self.repo("api")
        subprocess.run(["git", "-C", str(repo), "-c", "user.name=Fixture",
                        "-c", "user.email=fixture@example.org", "commit",
                        "--allow-empty", "-qm", "Initial"], check=True)
        linked = self.parent / "linked"
        subprocess.run(["git", "-C", str(repo), "worktree", "add", "-q",
                        "--detach", str(linked)], check=True)
        self.assertEqual(json.loads(self.run_cli(self.parent).stdout)["roots"],
                         [str(repo), str(linked)])
