import io
import unittest
from contextlib import redirect_stdout

from greet import greet


class TestGreet(unittest.TestCase):
    def _capture(self, *args):
        buf = io.StringIO()
        with redirect_stdout(buf):
            greet(*args)
        return buf.getvalue()

    def test_default_name(self):
        self.assertEqual(
            self._capture().strip(), "Hello, World! Welcome to Python."
        )

    def test_custom_name(self):
        self.assertEqual(
            self._capture("Vinay").strip(),
            "Hello, Vinay! Welcome to Python.",
        )

    def test_empty_name(self):
        self.assertEqual(
            self._capture("").strip(), "Hello, ! Welcome to Python."
        )

    def test_output_ends_with_newline(self):
        self.assertTrue(self._capture().endswith("\n"))


if __name__ == "__main__":
    unittest.main()
