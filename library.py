"""Model dan aturan bisnis perpustakaan."""


class LibraryError(Exception):
    """Kesalahan yang dapat ditampilkan kepada pengguna."""


class BookNotFound(LibraryError):
    pass


class LoanConflict(LibraryError):
    pass


class Book:
    loan_days = 7

    def __init__(self, book_id, title):
        self.book_id = book_id
        self.title = title
        self.__borrower = None

    def borrow(self, borrower):
        if self.__borrower is not None:
            raise LoanConflict("Buku sedang dipinjam.")
        self.__borrower = borrower

    def return_book(self):
        if self.__borrower is None:
            raise LoanConflict("Buku belum dipinjam.")
        self.__borrower = None

    def as_dict(self):
        return {
            "id": self.book_id,
            "title": self.title,
            "available": self.__borrower is None,
            "borrower": self.__borrower,
            "loan_days": self.loan_days,
        }


class ShortLoanBook(Book):
    loan_days = 3


class Library:
    def __init__(self, books):
        self._books = {book.book_id: book for book in books}

    def list_books(self):
        return [book.as_dict() for book in self._books.values()]

    def get_book(self, book_id):
        try:
            return self._books[book_id]
        except KeyError as error:
            raise BookNotFound("Buku tidak ditemukan.") from error

    def counts(self):
        books = self.list_books()
        available = sum(book["available"] for book in books)
        return {"total": len(books), "available": available, "borrowed": len(books) - available}
