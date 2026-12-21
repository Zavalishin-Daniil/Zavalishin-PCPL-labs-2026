import unittest

from main import Book, BookLibrary, Library, query_1, query_2, query_3


class QueryTests(unittest.TestCase):
    def setUp(self):
        self.libraries = [
            Library(10, "Академическая"),
            Library(20, "Центральная"),
            Library(30, "архив"),
        ]
        self.books = [
            Book(1, "Ловец снов", 301, 10),
            Book(2, "ОСТРОВ", 120, 20),
            Book(3, "Овраг", 200, 10),
        ]

    def test_title_suffix(self):
        self.assertEqual(query_1(self.books, self.libraries), [
            ("Ловец снов", "Академическая"),
            ("ОСТРОВ", "Центральная"),
        ])

    def test_average_pages(self):
        self.assertEqual(query_2(self.books, self.libraries), [
            ("Центральная", 120.0),
            ("Академическая", 250.5),
        ])

    def test_library_links(self):
        links = [
            BookLibrary(1, 10), BookLibrary(2, 20),
            BookLibrary(1, 30), BookLibrary(2, 10),
        ]
        self.assertEqual(query_3(self.books, self.libraries, links), [
            ("Академическая", ["Ловец снов", "ОСТРОВ"]),
            ("архив", ["Ловец снов"]),
        ])


if __name__ == "__main__":
    unittest.main()
