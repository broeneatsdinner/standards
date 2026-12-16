from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
KITS = ROOT / "directory_structures"
BASELINE = KITS / "gitignore/baseline.gitignore"
PYTHON = KITS / "gitignore/python.gitignore"
NODE = KITS / "gitignore/node.gitignore"


class CheckGitignoreTests(unittest.TestCase):
	def check(self, rules, *args, exclude=b""):
		with tempfile.TemporaryDirectory() as repo:
			subprocess.run(["git", "init", "-q", repo], check=True)
			(Path(repo) / ".gitignore").write_bytes(rules)
			(Path(repo) / ".git/info/exclude").write_bytes(exclude)
			return subprocess.run(
				[ROOT / "bin/check-gitignore", *args, repo],
				capture_output=True, text=True,
			)

	def assert_passes(self, files, *args):
		result = self.check(b"".join(f.read_bytes() for f in files), *args)
		self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

	def test_baseline_and_fragments_pass(self):
		self.assert_passes([BASELINE])
		self.assert_passes([BASELINE, PYTHON], "--stack", "python")
		self.assert_passes([BASELINE, NODE], "--stack", "node")
		self.assert_passes([BASELINE, PYTHON, NODE], "--stack", "python", "--stack", "node")

	def test_starter_kits_pass_on_top_of_the_baseline(self):
		self.assert_passes([BASELINE, PYTHON, KITS / "photo-site/gitignore"], "--stack", "python")
		self.assert_passes([BASELINE, KITS / "multi-node-system/.gitignore"])

	def test_broad_icon_pattern_fails(self):
		rules = BASELINE.read_bytes().replace(b"Icon[\r]", b"Icon?")
		result = self.check(rules)
		self.assertEqual(result.returncode, 1)
		# icons/ is hidden only when git ignores case; Icons always is
		self.assertEqual(result.stdout.count("FAIL  icons/x.svg"), 1)
		self.assertEqual(result.stdout.count("FAIL  Icons is hidden"), 2)

	def test_rules_outside_the_repository_files_do_not_count(self):
		result = self.check(b"", exclude=BASELINE.read_bytes())
		self.assertEqual(result.returncode, 1)
		self.assertIn("FAIL  .DS_Store is not ignored", result.stdout)

	def test_unknown_stack_is_a_usage_error(self):
		self.assertEqual(self.check(b"", "--stack", "cobol").returncode, 2)


if __name__ == "__main__":
	unittest.main()
