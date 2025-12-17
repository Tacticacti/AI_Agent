import unittest
from config import MAX_CHARS
from functions.get_file_content import get_file_content


class TestGetFilesContent(unittest.TestCase):
    def test_truncation(self):
        content = get_file_content("calculator", "lorem.txt")
        # print(content)
        self.assertEqual(len(content), MAX_CHARS + len(f'[...File "lorem.txt" truncated at {MAX_CHARS} characters]'))
        self.assertTrue(f'[...File "lorem.txt" truncated at {MAX_CHARS} characters]' in content)
    
    def test_not_permitted_directory(self):
        content = get_file_content("calculator", "/bin/cat")
        self.assertEqual(content, 'Error: Cannot read "/bin/cat" as it is outside the permitted working directory')

    def test_file_not_found(self):
        content = get_file_content("calculator", "pkg/does_not_exist.py")
        self.assertEqual(content, 'Error: File not found or is not a regular file: "pkg/does_not_exist.py"')

if __name__ == "__main__":
    unittest.main()