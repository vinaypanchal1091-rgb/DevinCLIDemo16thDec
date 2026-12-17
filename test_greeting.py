"""Tests for the greeting module."""

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from greeting import build_greeting, main


class TestGreeting(unittest.TestCase):
    """Tests for build_greeting() and main()."""

    def _run_main(self, argv):
        buf = io.StringIO()
        with redirect_stdout(buf):
            main(argv)
        return buf.getvalue()

    def test_build_greeting(self):
        self.assertEqual(build_greeting("Vinay"), "Hello, Vinay!")

    def test_name_from_argument(self):
        self.assertEqual(self._run_main(["Vinay"]), "Hello, Vinay!\n")

    def test_multi_word_name(self):
        self.assertEqual(
            self._run_main(["Vinay", "Panchal"]), "Hello, Vinay Panchal!\n"
        )

    def test_name_from_prompt(self):
        with patch("builtins.input", return_value="Asha"):
            self.assertEqual(self._run_main([]), "Hello, Asha!\n")

    def test_blank_name_defaults_to_world(self):
        with patch("builtins.input", return_value="  "):
            self.assertEqual(self._run_main([]), "Hello, World!\n")


if __name__ == "__main__":
    unittest.main()
