import unittest
from dataclasses import replace

from demo import describe
from storyboard import Shot, build, timeline


class Board(unittest.TestCase):
    card = Shot("A", 24, "起风", "sky.png")

    def test_range(self):
        a, b = timeline([self.card, replace(self.card, name="B", frames=12)])
        self.assertEqual((a.start, a.stop, b.start, b.stop), (0, 24, 24, 36))

    def test_preflight(self):
        called = []
        with self.assertRaises(ValueError):
            build([self.card, self.card], called.append)
        self.assertFalse(called)

    def test_images(self):
        self.assertIn(
            "首尾帧", build([replace(self.card, end_image="end.png")], describe)[0]
        )
        for bad in (replace(self.card, frames=0), replace(self.card, start_image="")):
            with self.assertRaises(ValueError):
                timeline([bad])
