import unittest
import tempfile
import os
from src.file_handler import validate_file_format, check_file_empty, check_file_readable

class TestFileHandler(unittest.TestCase):

    def test_validate_file_format(self):
        self.assertTrue(validate_file_format("resume.txt"))
        self.assertFalse(validate_file_format("resume.pdf"))
        self.assertFalse(validate_file_format("resume.docx"))

    def test_check_file_empty(self):
        with tempfile.NamedTemporaryFile(delete=False) as f:
            empty_file = f.name

        with tempfile.NamedTemporaryFile(delete=False, mode='w') as f:
            f.write("content")
            non_empty_file = f.name

        try:
            self.assertTrue(check_file_empty(empty_file))
            self.assertFalse(check_file_empty(non_empty_file))
        finally:
            if os.path.exists(empty_file):
                os.remove(empty_file)
            if os.path.exists(non_empty_file):
                os.remove(non_empty_file)

    def test_check_file_readable(self):
        with tempfile.NamedTemporaryFile(delete=False, mode='w') as f:
            f.write("content")
            readable_file = f.name

        try:
            self.assertTrue(check_file_readable(readable_file))
        finally:
            if os.path.exists(readable_file):
                os.remove(readable_file)
