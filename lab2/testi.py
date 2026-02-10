import unittest
from path_validator import is_valid_windows_path

class TestWindowsPathRegex(unittest.TestCase):

    def test_valid_paths(self):
        valid_paths = [
            "C:\\Windows\\System32\\cmd.exe",
            "D:\\Folder\\Subfolder\\file.txt",
            "E:\\file",
            "Z:\\Folder123\\test.doc"
        ]
        for path in valid_paths:
            self.assertTrue(is_valid_windows_path(path), path)

    def test_invalid_paths(self):
        invalid_paths = [
            "C:Windows\\System32",
            "C:\\Folder|Name\\file.txt",
            "\\\\Server\\Share\\file.txt",
            "C:/Windows/System32",
            "C:\\"
        ]
        for path in invalid_paths:
            self.assertFalse(is_valid_windows_path(path), path)


if __name__ == "__main__":
    unittest.main()
