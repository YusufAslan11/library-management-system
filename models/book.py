class Book:
    def __init__(
        self, title, author, publication_year, is_borrowed=False, borrowed_by=None
    ):
        self.title = title
        self.author = author
        self.publication_year = publication_year
        self.is_borrowed = is_borrowed
        self.borrowed_by = borrowed_by

    def to_dict(self):
        if self.borrowed_by is not None:
            borrowed_by_name = self.borrowed_by.name
        else:
            borrowed_by_name = None

        return {
            "type": "Book",
            "title": self.title,
            "author": self.author,
            "publication_year": self.publication_year,
            "is_borrowed": self.is_borrowed,
            "borrowed_by": borrowed_by_name,
        }

    def show_info(self):
        if self.is_borrowed and self.borrowed_by:
            durum = f"Borrowed({self.borrowed_by.name})"
        else:
            durum = "Müsait"
        print(f"{durum} - {self.title} ({self.author}, {self.publication_year})")

    def borrow(self, user):
        if self.is_borrowed:
            print("Kitap şu an ödünç verilmiş")
            return False
        else:
            self.is_borrowed = True
            self.borrowed_by = user
            return True

    def return_book(self):
        if not self.is_borrowed:
            print("Kitap şu an kütüphanede")
            return False
        else:
            self.is_borrowed = False
            self.borrowed_by = None
            return True


class Novel(Book):
    def __init__(
        self, title, author, publication_year, genre, is_borrowed=False, borrowed_by=None
    ):
        super().__init__(title, author, publication_year, is_borrowed, borrowed_by)
        self.genre = genre

    def to_dict(self):
        data = super().to_dict()
        data["type"] = "Novel"
        data["genre"] = self.genre
        return data
    


class Magazine(Book):
    def __init__(
        self, title, author, publication_year, issue, is_borrowed=False, borrowed_by=None
    ):
        super().__init__(title, author, publication_year, is_borrowed, borrowed_by)
        self.issue = issue

    def to_dict(self):
        data = super().to_dict()
        data["type"] = "Magazine"
        data["issue"] = self.issue
        return data
    
