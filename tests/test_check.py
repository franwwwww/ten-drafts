"""Run: python3 -m unittest discover tests"""
import os
import sys
import unittest

ROOT = os.path.join(os.path.dirname(__file__), "..", "skills", "ten-drafts")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import check  # noqa: E402


def draft(i, blocks, extra="", h1="<h1>Real words</h1>"):
    return '<article data-draft="%s" data-name="N%s">%s%s%s</article>' % (
        i, i, h1, extra, "".join('<section data-block="%s"><br>x</section>' % b for b in blocks))


A, B = draft(1, ["hero", "proof", "price"]), draft(2, ["map", "times", "booking"])


class Drafts(unittest.TestCase):
    def test_good_board(self):
        self.assertEqual(check.check_drafts("<style>#ad0 b{color:#222;background:rgb(200,200,202)}</style>" + A + B, 2), [])

    def test_template_passes(self):
        with open(os.path.join(ROOT, "assets", "board.html"), encoding="utf-8") as f:
            self.assertEqual(check.check_drafts(f.read(), 2), [])

    def test_color_is_found(self):
        for css in ("a{color:#c00}", "a{background:hsl(210 80% 50%)}", "a{border:1px solid tomato}",
                    "a{color:oklch(0.6 0.2 30)}", "a{color:rgb(10,20,200)}"):
            with self.subTest(css):
                self.assertTrue(check.check_drafts("<style>%s</style>" % css + A + B, 2))
        self.assertTrue(check.check_drafts('<p style="color:#0a84ff">x</p>' + A + B, 2))
        self.assertTrue(check.check_drafts('<svg><path fill="red"/></svg>' + A + B, 2))

    def test_grays_pass(self):
        for css in ("a{color:hsl(0 0% 40%)}", "a{color:dimgray}", "a{color:oklch(0.6 0 0)}", "a{white-space:pre}"):
            with self.subTest(css):
                self.assertEqual(check.check_drafts("<style>%s</style>" % css + A + B, 2), [])

    def test_same_structure(self):
        out = check.check_drafts(A + draft(2, ["hero", "proof", "price"]), 2)
        self.assertIn("nearly the same structure", " ".join(out))

    def test_other_problems(self):
        text = " ".join(check.check_drafts(draft(1, ["a"], "Lorem ipsum") + draft(1, [], "<img src=x>", ""), 3))
        for part in ("2 drafts found", "lorem ipsum", "appears twice", "0 h1", "no data-block", "uses a picture"):
            self.assertIn(part, text)


class Contrast(unittest.TestCase):
    def test_known_values(self):
        self.assertAlmostEqual(check.contrast("#000", "#fff"), 21, places=2)
        self.assertAlmostEqual(check.contrast("#777777", "#ffffff"), 4.48, places=2)
        self.assertEqual(check.contrast("#123456", "#fedcba"), check.contrast("#fedcba", "#123456"))


if __name__ == "__main__":
    unittest.main()
