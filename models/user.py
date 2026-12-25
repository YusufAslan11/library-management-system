#task 2 user_class
class User:
    def __init__(self, name, password):
        self.name = name
        self.password = password
        self.borrowed_books = []

    def borrow_book(self, book):
        # Check if the book is available
        if book.is_borrowed:
            print("This book is already borrowed.")
        else:
            book.borrow(self)
            self.borrowed_books.append(book)
            print(f"{book.title} borrowed successfully.")

    def return_book(self, book):
        # Check if the user has borrowed this book
        if book in self.borrowed_books:
            book.return_book()
            self.borrowed_books.remove(book)
            print(f"{book.title} returned successfully.")
        else:
            print("You have not borrowed this book.")

    def list_borrowed_books(self):
        # Show all books borrowed by the user
        if not self.borrowed_books:
            print("You have no borrowed books.")
        else:
            for book in self.borrowed_books:
                book.show_info()

    def to_dict(self):
        # Prepare user information for the JSON file
        return {
            "name": self.name,
            "password": self.password,
            "borrowed_books": [
                book.title for book in self.borrowed_books
            ]
        }