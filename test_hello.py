"""Tests for the hello module."""

import io
import unittest
from contextlib import redirect_stdout

from hello import say_hello


class TestHello(unittest.TestCase):
    """Tests for say_hello()."""

    def test_prints_hello(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            say_hello()
        self.assertEqual(buf.getvalue(), "Hello\n")


if __name__ == "__main__":
    unittest.main()
