import unittest
from functions.get_files_info import get_files_info

class TestGetFilesInfo(unittest.TestCase):
    def test_get_curr_directory_info(self):
        result = get_files_info("calculator", ".")
        splitted = result.splitlines()
        strs_to_check = ["- main.py: file_size=", " bytes, is_dir=False", "- tests.py: file_size=", "- pkg: file_size=", " bytes, is_dir=True"]

        self.assertTrue(len(splitted) == 3)
        for str in strs_to_check:
            self.assertTrue(str in result)
    
    def test_get_pkg_directory_info(self):
        result = get_files_info("calculator", "pkg")
        strs_to_check = ["- calculator.py: file_size=", " bytes, is_dir=False", "- render.py: file_size="]
        splitted = result.splitlines()

        self.assertTrue(len(splitted) == 2)
        for str in strs_to_check:
            self.assertTrue(str in result)
    
    def test_get_invalid_directory(self):
        result = get_files_info("calculator", "/bin")

        self.assertEqual('Error: Cannot list "/bin" as it is outside the permitted working directory', result)
    
    def test_get_invalid_parent_directory(self):
        result = get_files_info("calculator", "../")

        self.assertEqual('Error: Cannot list "../" as it is outside the permitted working directory', result)

if __name__ == "__main__":
    unittest.main()
    # print(get_files_info("calculator", "."))
    # print(get_files_info("calculator", "pkg"))
    # print(get_files_info("calculator", "/bin"))
    # print(get_files_info("calculator", "../"))