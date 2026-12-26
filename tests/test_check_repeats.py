"""Tests for check_repeats.py itself, on throwaway lists."""
import tempfile
import unittest
from pathlib import Path

from check_repeats import PREFIX, check, same_genre, same_prompt


class SamePrompt(unittest.TestCase):
    def verdict(self, a, b):
        self.assertEqual(same_prompt(PREFIX + a, PREFIX + b), same_prompt(PREFIX + b, PREFIX + a))
        return same_prompt(PREFIX + a, PREFIX + b)

    def test_case_and_punctuation_do_not_hide_a_repeat(self):
        self.assertEqual(self.verdict("a pelican riding a bicycle on Mars",
                                      "a Pelican, riding a bicycle on MARS!"), "exact")

    def test_near_repeats(self):
        for a, b in [
            ("a pelican riding a bicycle on Mars", "a pelican on a bike on Mars"),
            ("a pelican riding a bicycle as a panel of the Bayeux Tapestry",
             'a pelican riding a bicycle as a Bayeux Tapestry panel captioned "HIC PELICANUS"'),
            ("a pelican riding a bicycle as the distracted-boyfriend meme: pelican looking back "
             'at a "LIGMA" sign while its bicycle glares',
             "the distracted boyfriend meme: a pelican on a bicycle turning to ogle a passing "
             "motorcycle while its bicycle glares"),
        ]:
            with self.subTest(a=a):
                self.assertEqual(self.verdict(a, b), "near")

    def test_different_ideas_pass(self):
        for a, b in [
            ("a pelican riding an electric bicycle", "a pelican riding an electric unicycle"),
            ("a bicycle riding a pelican", "a pelican that is a bicycle"),
            ("a pelican riding a cargo bike with a box full of fish",
             "a pelican riding a motorcycle with a sidecar full of fish"),
            ("two male pelicans riding a tandem bicycle on their honeymoon",
             "two male pelicans having a meet-cute after their bicycles collide in the park"),
        ]:
            with self.subTest(a=a):
                self.assertIsNone(self.verdict(a, b))


class SameGenre(unittest.TestCase):
    def test_genres(self):
        self.assertEqual(same_genre("film noir", "Film-Noir"), "exact")
        self.assertEqual(same_genre("surrealist", "surrealism"), "near")
        self.assertEqual(same_genre("dreamlike", "dream like"), "near")
        self.assertEqual(same_genre("minimalist", "maximalist"), None)


class Lists(unittest.TestCase):
    def check(self, prompts, genres="gothic\n", cooked=None, stray=None):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "single-line-prompts.txt").write_text(prompts)
            (folder / "genres.txt").write_text(genres)
            if cooked is not None:
                (folder / "cooked-prompts.txt").write_text(cooked)
            if stray is not None:
                (folder / stray).write_text("")
            return check(folder)

    def test_clean_lists_pass(self):
        self.assertEqual(self.check(PREFIX + "a pelican on Mars\n"), [])

    def test_retired_prompt_cannot_come_back(self):
        line = PREFIX + "a pelican on Mars\n"
        self.assertIn("cooked-prompts.txt:1", self.check(line, cooked=line)[0])

    def test_stray_list_fails_even_when_empty(self):
        problems = self.check(PREFIX + "a pelican on Mars\n", stray="cooked.txt")
        self.assertEqual(len(problems), 1)
        self.assertIn("STRAY FILE cooked.txt", problems[0])

    def test_two_prompts_on_one_line_fail(self):
        glued = PREFIX + "a pelican on Mars" + PREFIX + "a walrus conducting opera\n"
        self.assertIn("GLUED LINE", self.check(glued)[0])
        self.assertIn("GLUED LINE", self.check(PREFIX + "a newt\n", cooked=glued)[0])

    def test_broken_lists_fail(self):
        self.assertTrue(self.check(""))
        self.assertTrue(self.check(PREFIX + "a pelican on Mars\n\n"))
        self.assertTrue(self.check("a pelican on Mars\n"))


if __name__ == "__main__":
    unittest.main()
