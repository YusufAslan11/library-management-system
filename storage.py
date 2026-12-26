import json
import os

from models.book import Book, Novel, Magazine
from models.user import User


def save_library(library, file_path):
    
    data = {
        "books": [book.to_dict() for book in library.books],
        "users": [user.to_dict() for user in library.users],
    }

    folder = os.path.dirname(file_path)
    if folder:
        os.makedirs(folder, exist_ok=True)

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


def load_library(library, file_path):

    if not os.path.exists(file_path):
        library.books = []
        library.users = []
        return

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
    except json.JSONDecodeError as error:
        raise ValueError(f"The library file contains invalid JSON: {error}") from error

    if not isinstance(data, dict):
        raise ValueError("The library JSON must contain an object.")

    books_data = data.get("books", [])
    users_data = data.get("users", [])
    if not isinstance(books_data, list) or not isinstance(users_data, list):
        raise ValueError("'books' and 'users' must both be lists.")

    users = []
    users_by_name = {}
    for user_data in users_data:
        user = User(user_data["name"], user_data["password"])
        users.append(user)
        users_by_name[user.name] = user

    books = []
    for book_data in books_data:
        book_type = book_data.get("type", "Book")
        title = book_data["title"]
        author = book_data["author"]
        year = book_data["publication_year"]
        is_borrowed = book_data.get("is_borrowed", False)
        borrower_name = book_data.get("borrowed_by")

        if book_type == "Novel":
            book = Novel(title, author, year, book_data["genre"], is_borrowed)
        elif book_type == "Magazine":
            book = Magazine(title, author, year, book_data["issue"], is_borrowed)
        elif book_type == "Book":
            book = Book(title, author, year, is_borrowed)
        else:
            raise ValueError(f"Unknown book type: {book_type}")

        if borrower_name is not None:
            borrower = users_by_name.get(borrower_name)
            if borrower is None:
                raise ValueError(
                    f"User '{borrower_name}' was not found for borrowed book '{title}'."
                )
            book.borrowed_by = borrower
            borrower.borrowed_books.append(book)
        else:
            book.borrowed_by = None

        books.append(book)

    library.users = users
    library.books = books

