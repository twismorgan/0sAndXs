import unittest

from osandxs.__main__ import next_move, won


class TestOxAndXs(unittest.TestCase):
    def test_won(self):
        self.assertTrue(won([["o", "o", "o"], ["", "", ""], ["", "", ""]]))
        self.assertTrue(won([["", "x", ""], ["", "x", ""], ["", "x", ""]]))
        self.assertTrue(won([["o", "", ""], ["", "o", ""], ["", "", "o"]]))
        self.assertFalse(won([["", "", ""], ["", "", ""], ["", "", ""]]))

    def test_next_move(self):
        self.assertEqual(
            (0, 2), next_move([["o", "o", " "], [" ", " ", " "], [" ", " ", " "]], "x")
        )
        self.assertEqual(
            (1, 2), next_move([[" ", " ", "x"], [" ", " ", " "], [" ", " ", "x"]], "o")
        )
        self.assertEqual(
            (1, 1), next_move([[" ", " ", " "], [" ", " ", " "], [" ", " ", " "]], "o")
        )
        self.assertEqual(
            (0, 0), next_move([[" ", " ", " "], [" ", "o", " "], [" ", " ", " "]], "x")
        )


if __name__ == "__main__":
    unittest.main()
