"""REST API perpustakaan dengan Python WSGI."""

import json
from http import HTTPStatus
from wsgiref.simple_server import make_server

from library import Book, BookNotFound, Library, LoanConflict, ShortLoanBook


class BadRequest(Exception):
    pass


library = Library([
    Book(1, "Dasar Pemrograman"),
    Book(2, "Struktur Data"),
    ShortLoanBook(3, "Panduan Praktikum API"),
])


def read_borrower(environ):
    if environ.get("CONTENT_TYPE", "").split(";", 1)[0].strip().lower() != "application/json":
        raise BadRequest("Gunakan Content-Type application/json.")
    try:
        size = int(environ.get("CONTENT_LENGTH") or "0")
        if not 1 <= size <= 8192:
            raise BadRequest("Ukuran body harus antara 1 dan 8192 byte.")
        payload = json.loads(environ["wsgi.input"].read(size).decode("utf-8"))
    except (ValueError, RecursionError) as error:
        raise BadRequest("Body harus berisi JSON yang valid.") from error
    borrower = payload.get("borrower") if isinstance(payload, dict) else None
    if not isinstance(borrower, str) or not 1 <= len(borrower.strip()) <= 80:
        raise BadRequest("Nama peminjam harus berupa teks sepanjang 1 sampai 80 karakter.")
    return borrower.strip()


def route(environ):
    method = environ["REQUEST_METHOD"]
    path = environ["PATH_INFO"]
    if path == "/books":
        if method == "GET":
            return 200, {"books": library.list_books(), "counts": library.counts()}, []
        return 405, {"error": "Metode tidak didukung."}, [("Allow", "GET")]

    parts = path.split("/")
    if len(parts) not in (3, 4) or parts[1] != "books":
        return 404, {"error": "Rute tidak ditemukan."}, []
    book_id = parts[2]
    if not book_id.isascii() or not book_id.isdecimal() or len(book_id) > 9:
        raise BadRequest("ID buku harus berupa angka dengan maksimal 9 digit.")

    action = parts[3] if len(parts) == 4 else None
    allowed = {None: "GET", "borrow": "POST", "return": "POST"}
    if action not in allowed:
        return 404, {"error": "Rute tidak ditemukan."}, []
    if method != allowed[action]:
        return 405, {"error": "Metode tidak didukung."}, [("Allow", allowed[action])]

    book = library.get_book(int(book_id))
    if action == "borrow":
        book.borrow(read_borrower(environ))
    elif action == "return":
        book.return_book()
    return 200, {"book": book.as_dict()}, []


def application(environ, start_response):
    headers = []
    try:
        status, payload, headers = route(environ)
    except BadRequest as error:
        status, payload = 400, {"error": str(error)}
    except BookNotFound as error:
        status, payload = 404, {"error": str(error)}
    except LoanConflict as error:
        status, payload = 409, {"error": str(error)}
    except Exception:
        import traceback
        traceback.print_exc(file=environ["wsgi.errors"])
        status, payload = 500, {"error": "Terjadi kesalahan pada server."}

    body = json.dumps(payload).encode("utf-8")
    headers.extend([
        ("Content-Type", "application/json; charset=utf-8"),
        ("Content-Length", str(len(body))),
    ])
    start_response(f"{status} {HTTPStatus(status).phrase}", headers)
    return [body]


if __name__ == "__main__":
    with make_server("0.0.0.0", 8000, application) as server:
        print("API perpustakaan aktif di http://localhost:8000", flush=True)
        server.serve_forever()
