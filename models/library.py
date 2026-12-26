# Task 3 - Library class
from storage import save_library, load_library
class Library:
    def __init__(self,name):
        self.name = name
        self.books=[]
        self.users=[]
    def add_book(self,book):
        self.books.append(book)
    def add_user(self,user):
        self.users.append(user)
    def show_all_books(self):
        if not self.books:
            print("No books in the library.")
        else:
            for book in self.books:
                book.show_info()
    def login(self, name, password):
        for user in self.users:
            if user.name == name and user.password == password:
                return user
            return None
    def load(self, file):
        load_library(self, file)

    # Save library data
    def save(self, file):
        from storage import save_library
        save_library(self, file)

    # Load library data
    def load(self, file):
        from storage import load_library
        load_library(self, file)
        