class Book:
    def __init__(
        self, title, author, publication_year, is_borrowed=False, borrowed_by=None
    ):

        self.title = title
        self.author = author
        self.publication_year = publication_year
        self.is_borrowed = is_borrowed
        self.borrowed_by = borrowed_by

        # Constructor Yapısı

    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "publication_year": self.publication_year,
            "is_borrowed": self.is_borrowed,
            "borrowed_by": self.borrowed_by,
        }

    def show_info(self):
        if self.is_borrowed and self.borrowed_by:
            durum = f"Borrowed({self.borrowed_by.name})"  # Buradaki name User class dan gelecek
        else:
            durum = "Müsait"
        print(f"{durum} {self.title}({self.author} {self.publication_year})")

    def borrow(self, user):
        if self.is_borrowed == True:
            print("Kitap şu an ödünç verilmiş")
        else:
            self.is_borrowed = True
            self.borrowed_by = user

    def return_book(self):
        if self.is_borrowed == False:
            print("Kitap şu an kütüphanede")
        else:
            self.is_borrowed = False
            self.borrowed_by = None
