import tempfile
import unittest

import hash_tool as ht


class TestHash(unittest.TestCase):
    def test_known_value(self):
        self.assertEqual(ht.hash_stream(__import__("io").BytesIO(b"abc"), "md5"),
                         "900150983cd24fb0d6963f7d28e17f72")

    def test_file_roundtrip(self):
        with tempfile.NamedTemporaryFile(delete=False) as handle:
            handle.write(b"hello")
            path = handle.name
        try:
            with open(path, "rb") as stream:
                self.assertEqual(ht.hash_stream(stream, "sha256"),
                                 "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824")
        finally:
            __import__("os").unlink(path)


if __name__ == "__main__":
    unittest.main()
