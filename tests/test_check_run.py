"""Tests for check_run.py, in a throwaway git repo."""
import subprocess
import tempfile
import unittest
from pathlib import Path

from check_run import check


class WholeRun(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.prompts = [f"prompt {n}" for n in range(100)]
        self.genres = [f"genre {n}" for n in range(30)]
        self.write("single-line-prompts.txt", self.prompts)
        self.write("genres.txt", self.genres)
        for args in (["init", "-q"], ["add", "."],
                     ["-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "start"]):
            subprocess.run(["git", *args], cwd=self.folder, check=True)

    def write(self, name, lines):
        (self.folder / name).write_text("".join(line + "\n" for line in lines))

    def whole_run(self):
        self.write("single-line-prompts.txt", self.prompts[20:] + [f"new {n}" for n in range(50)])
        self.write("cooked-prompts.txt", self.prompts[:20])
        self.write("genres.txt", self.genres[5:] + [f"new {n}" for n in range(10)])
        self.write("cooked-genres.txt", self.genres[:5])

    def test_whole_run_passes(self):
        self.whole_run()
        self.assertEqual(check(self.folder), [])

    def test_deleted_instead_of_cooked_fails(self):
        self.whole_run()
        (self.folder / "cooked-prompts.txt").unlink()
        self.assertIn("cooked-prompts.txt: has 0 lines", check(self.folder)[0])

    def test_run_cut_off_before_adding_fails(self):
        self.whole_run()
        self.write("single-line-prompts.txt", self.prompts[20:])
        self.assertEqual(len(check(self.folder)), 2)


if __name__ == "__main__":
    unittest.main()
