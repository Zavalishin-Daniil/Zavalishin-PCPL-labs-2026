import unittest

from main import (
    Book, BookLibrary, Library, books, libraries, books_libraries,
    query_1, query_2, query_3,
)


class QueryTests(unittest.TestCase):
    def test_suffix_and_one_to_many(self):
        self.assertEqual(query_1(books, libraries), [
            ('Ловец снов', 'Академическая библиотека'),
            ('Остров', 'Академическая библиотека'),
            ('Пять вечеров', 'Абонементная библиотека'),
        ])

    def test_average_and_order(self):
        self.assertEqual(query_2(books, libraries), [
            ('Абонементная библиотека', 160.0),
            ('Центральная библиотека', 368.0),
            ('Академическая библиотека', 480.0),
        ])

    def test_many_to_many(self):
        self.assertEqual(query_3(books, libraries, books_libraries), [
            ('Академическая библиотека', [
                'Ловец снов', 'Остров', 'Мастер и Маргарита',
            ]),
            ('Абонементная библиотека', ['Пять вечеров', 'Ловец снов']),
        ])

    def test_empty_library_and_id_join(self):
        libs = [Library(1, 'Архив'), Library(2, 'Архив')]
        items = [Book(1, 'СНОВ', 101, 1), Book(2, 'Роман', 200, 1)]
        self.assertEqual(query_1(items, libs), [('СНОВ', 'Архив')])
        self.assertEqual(query_2(items, libs), [('Архив', 150.5)])
        self.assertEqual(query_3(items, libs, [BookLibrary(1, 2)]), [
            ('Архив', []), ('Архив', ['СНОВ']),
        ])
        self.assertEqual(query_2([], libs), [])


if __name__ == '__main__':
    unittest.main()
