import unittest
from config import MAX_CHARS
from functions.write_file import write_file


class TestWriteFile(unittest.TestCase):
    pass
if __name__ == "__main__":
    # unittest.main()
    print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
    print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
    print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))