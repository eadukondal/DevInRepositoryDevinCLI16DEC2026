import subprocess
import sys
import unittest

from greeting import greet


class TestGreet(unittest.TestCase):
    def test_basic_name(self):
        self.assertEqual(greet("World"), "Hello, World!")

    def test_person_name(self):
        self.assertEqual(greet("Alice"), "Hello, Alice!")

    def test_empty_string(self):
        self.assertEqual(greet(""), "Hello, !")

    def test_name_with_spaces(self):
        self.assertEqual(greet("John Doe"), "Hello, John Doe!")

    def test_unicode_name(self):
        self.assertEqual(greet("José"), "Hello, José!")

    def test_main_block_output(self):
        result = subprocess.run(
            [sys.executable, "greeting.py"],
            capture_output=True,
            text=True,
            cwd="/home/ubuntu",
        )
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout.strip(), "Hello, World!")


if __name__ == "__main__":
    unittest.main()
