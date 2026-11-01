"""Рубежный контроль №1. Вариант Д 13: Книга - Библиотека."""
from operator import itemgetter


class Book:
    """Книга: ID, название, число страниц, ID основной библиотеки."""

    def __init__(self, id, title, pages, library_id):
        self.id = id
        self.title = title
        self.pages = pages
        self.library_id = library_id


class Library:
    """Библиотека: ID и название."""

    def __init__(self, id, name):
        self.id = id
        self.name = name


class BookLibrary:
    """Связь книги и библиотеки для отношения многие-ко-многим."""

    def __init__(self, book_id, library_id):
        self.book_id = book_id
        self.library_id = library_id


libraries = [
    Library(1, 'Академическая библиотека'),
    Library(2, 'Центральная библиотека'),
    Library(3, 'Абонементная библиотека'),
]

books = [
    Book(1, 'Ловец снов', 640, 1),
    Book(2, 'Остров', 320, 1),
    Book(3, 'Мастер и Маргарита', 480, 2),
    Book(4, 'Белый Клык', 256, 2),
    Book(5, 'Пять вечеров', 160, 3),
]

books_libraries = [
    BookLibrary(1, 1),
    BookLibrary(2, 1),
    BookLibrary(3, 2),
    BookLibrary(4, 2),
    BookLibrary(5, 3),
    BookLibrary(1, 3),
    BookLibrary(3, 1),
]


def query_1(books, libraries):
    """Д1. Книги на 'ов' и их библиотеки (один-ко-многим)."""
    return [
        (book.title, library.name)
        for book in books
        for library in libraries
        if book.library_id == library.id
        and book.title.casefold().endswith('ов')
    ]


def query_2(books, libraries):
    """Д2. Библиотеки по среднему числу страниц, по возрастанию."""
    result = []
    for library in libraries:
        pages = [
            book.pages for book in books
            if book.library_id == library.id
        ]
        # Для пустой библиотеки среднее не определено.
        if pages:
            result.append((library.name, sum(pages) / len(pages)))
    return sorted(result, key=itemgetter(1))


def query_3(books, libraries, links):
    """Д3. Библиотеки на 'А' и их книги (многие-ко-многим)."""
    return [
        (library.name, [
            book.title
            for link in links
            for book in books
            if link.library_id == library.id
            and link.book_id == book.id
        ])
        for library in libraries
        if library.name.casefold().startswith('а')
    ]


def main():
    print('Рубежный контроль №1. Вариант Д 13')
    print('\nД1. Книги с названием на «ов» и их библиотеки:')
    for title, library in query_1(books, libraries):
        print(f'{title} - {library}')

    print('\nД2. Среднее число страниц (по возрастанию):')
    for library, average in query_2(books, libraries):
        print(f'{library}: {average:.2f}')

    print('\nД3. Библиотеки на «А» и их книги:')
    for library, titles in query_3(books, libraries, books_libraries):
        print(f'{library}: {", ".join(titles) or "нет книг"}')


if __name__ == '__main__':
    main()
