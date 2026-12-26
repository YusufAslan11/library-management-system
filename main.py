import json
import os


# ==================== Question 1: Rectangle ====================
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


def question1():
    print("\n--- Question 1: Rectangle ---")
    rectangle = Rectangle(5, 7)
    print("Area:", rectangle.area())
    print("Perimeter:", rectangle.perimeter())


# ==================== Question 2: School ====================
class School:
    def __init__(self, name, foundation_year):
        self.name = name
        self.foundation_year = foundation_year
        self.students = []   # list of (name, class)
        self.teachers = {}   # {name: branch}

    # "class" is a reserved word in Python, so "student_class" is used
    def add_new_student(self, student_name, student_class):
        self.students.append((student_name, student_class))

    def add_new_teacher(self, teacher_name, branch):
        self.teachers[teacher_name] = branch

    def view_student_list(self):
        print(f"Students of {self.name}:")
        for name, student_class in self.students:
            print(f"- {name} (Class: {student_class})")

    def view_teacher_list(self):
        print(f"Teachers of {self.name}:")
        for name, branch in self.teachers.items():
            print(f"- {name} (Branch: {branch})")


def question2():
    print("\n--- Question 2: School ---")
    school = School("Ataturk High School", 1985)
    school.add_new_student("Ali", "10-A")
    school.add_new_student("Zeynep", "11-B")
    school.add_new_teacher("Mehmet", "Mathematics")
    school.add_new_teacher("Elif", "Physics")
    print(f"{school.name}, founded in {school.foundation_year}")
    school.view_student_list()
    school.view_teacher_list()


# ==================== Question 3: Shape ====================
class Shape:
    def __init__(self, width, height):
        self.width = width
        self.height = height


# Named "ShapeRectangle" because "Rectangle" is already used in Question 1
class ShapeRectangle(Shape):
    def calculate_area(self):
        return self.width * self.height


class Square(Shape):
    def __init__(self, side):
        super().__init__(side, side)

    def calculate_area(self):
        return self.width * self.height


def question3():
    print("\n--- Question 3: Shape ---")
    rectangle = ShapeRectangle(4, 6)
    square = Square(5)
    print(f"Rectangle {rectangle.width}x{rectangle.height}, area:", rectangle.calculate_area())
    print(f"Square {square.width}x{square.height}, area:", square.calculate_area())


# ==================== Question 4: Vehicle ====================
class Vehicle:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def show_info(self):
        print(f"Make: {self.make}, Model: {self.model}, Year: {self.year}")


class OffRoadVehicle(Vehicle):
    def __init__(self, make, model, year, four_wheel_drive):
        super().__init__(make, model, year)
        self.four_wheel_drive = four_wheel_drive

    def show_info(self):
        super().show_info()
        print("Four wheel drive:", "Yes" if self.four_wheel_drive else "No")


class SportsCar(Vehicle):
    def __init__(self, make, model, year, max_speed):
        super().__init__(make, model, year)
        self.max_speed = max_speed

    def show_info(self):
        super().show_info()
        print(f"Max speed: {self.max_speed} km/h")


def question4():
    print("\n--- Question 4: Vehicle ---")
    vehicles = [
        Vehicle("Toyota", "Corolla", 2020),
        OffRoadVehicle("Jeep", "Wrangler", 2022, True),
        SportsCar("Porsche", "911", 2023, 310),
    ]
    for vehicle in vehicles:
        vehicle.show_info()


# ==================== Question 5: Customer & Account ====================
class Customer:
    def __init__(self, name, surname, tc_identification, phone):
        self.name = name
        self.surname = surname
        self.tc_identification = tc_identification
        self.phone = phone

    def display_information(self):
        print(f"Customer: {self.name} {self.surname}")
        print(f"TR ID: {self.tc_identification}")
        print(f"Phone: {self.phone}")


class Account:
    def __init__(self, customer, account_number, balance=0):
        self.customer = customer
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Amount must be greater than 0.")
            return
        self.balance += amount
        print(f"{amount} TL deposited.")

    def money_check(self, amount):
        if amount <= 0:
            print("Amount must be greater than 0.")
        elif amount > self.balance:
            print(f"Insufficient balance! {amount} TL could not be withdrawn.")
        else:
            self.balance -= amount
            print(f"{amount} TL withdrawn.")

    def display_balance(self):
        print(f"Account {self.account_number} balance: {self.balance} TL")


def question5():
    print("\n--- Question 5: Bank Account ---")
    customer = Customer("Ayse", "Demir", "12345678901", "0555 000 00 00")
    account = Account(customer, "TR001", 1000)
    account.customer.display_information()
    account.display_balance()
    account.deposit(500)
    account.money_check(300)
    account.money_check(5000)
    account.display_balance()


# ==================== Mini Project: Library Management System ====================
DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "library.json")


class Book:
    def __init__(self, title, author, publication_year):
        self.title = title
        self.author = author
        self.publication_year = publication_year
        self.is_borrowed = False
        self.borrowed_by = None   # User object

    def show_info(self):
        status = f"Borrowed by {self.borrowed_by.name}" if self.is_borrowed else "Available"
        return f"{self.title} - {self.author} ({self.publication_year}) [{status}]"

    def borrow(self, user):
        if self.is_borrowed:
            return False
        self.is_borrowed = True
        self.borrowed_by = user
        return True

    def return_book(self):
        self.is_borrowed = False
        self.borrowed_by = None

    def to_dict(self):
        return {
            "type": type(self).__name__,
            "title": self.title,
            "author": self.author,
            "publication_year": self.publication_year,
            "is_borrowed": self.is_borrowed,
            "borrowed_by": self.borrowed_by.name if self.borrowed_by else None,
        }


class Novel(Book):
    def __init__(self, title, author, publication_year, genre):
        super().__init__(title, author, publication_year)
        self.genre = genre

    def show_info(self):
        return f"{super().show_info()} | Novel, genre: {self.genre}"

    def to_dict(self):
        data = super().to_dict()
        data["genre"] = self.genre
        return data


class Magazine(Book):
    def __init__(self, title, author, publication_year, issue):
        super().__init__(title, author, publication_year)
        self.issue = issue

    def show_info(self):
        return f"{super().show_info()} | Magazine, issue: {self.issue}"

    def to_dict(self):
        data = super().to_dict()
        data["issue"] = self.issue
        return data


class User:
    def __init__(self, name, password):
        self.name = name
        self.password = password
        self.borrowed_books = []

    def borrow_book(self, book):
        if book.borrow(self):
            self.borrowed_books.append(book)
            print(f"You borrowed '{book.title}'.")
        else:
            print(f"'{book.title}' is already borrowed.")

    def return_book(self, book):
        if book in self.borrowed_books:
            book.return_book()
            self.borrowed_books.remove(book)
            print(f"You returned '{book.title}'.")
        else:
            print("You did not borrow this book.")

    def list_borrowed_books(self):
        if not self.borrowed_books:
            print("You have no borrowed books.")
        for number, book in enumerate(self.borrowed_books, start=1):
            print(f"{number}. {book.title} - {book.author}")

    def to_dict(self):
        return {
            "name": self.name,
            "password": self.password,
            "borrowed_books": [book.title for book in self.borrowed_books],
        }


class Library:
    def __init__(self, name):
        self.name = name
        self.books = []
        self.users = []

    def add_book(self, book):
        self.books.append(book)

    def add_user(self, user):
        if any(existing.name == user.name for existing in self.users):
            return False
        self.users.append(user)
        return True

    def show_all_books(self):
        if not self.books:
            print("The library is empty.")
        for number, book in enumerate(self.books, start=1):
            print(f"{number}. {book.show_info()}")

    def login(self, name, password):
        for user in self.users:
            if user.name == name and user.password == password:
                return user
        return None

    def save(self, file):
        data = {
            "name": self.name,
            "books": [book.to_dict() for book in self.books],
            "users": [user.to_dict() for user in self.users],
        }
        with open(file, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def load(self, file):
        with open(file, "r", encoding="utf-8") as f:
            data = json.load(f)

        self.name = data["name"]
        self.users = [User(u["name"], u["password"]) for u in data["users"]]
        self.books = []
        users_by_name = {user.name: user for user in self.users}

        for b in data["books"]:
            if b["type"] == "Novel":
                book = Novel(b["title"], b["author"], b["publication_year"], b["genre"])
            elif b["type"] == "Magazine":
                book = Magazine(b["title"], b["author"], b["publication_year"], b["issue"])
            else:
                book = Book(b["title"], b["author"], b["publication_year"])
            self.books.append(book)

            # Restore the relationship between the book and its borrower
            if b["is_borrowed"]:
                user = users_by_name[b["borrowed_by"]]
                book.borrow(user)
                user.borrowed_books.append(book)


def choose_book(books):
    """Asks for a book number and returns the selected book (or None)."""
    choice = input("Book number: ").strip()
    if choice.isdecimal() and 1 <= int(choice) <= len(books):
        return books[int(choice) - 1]
    print("Invalid book number.")
    return None


def login_screen(library):
    """Returns the logged-in user, or None if the user wants to exit."""
    while True:
        print(f"\n=== {library.name} ===")
        print("1 - Login")
        print("2 - Create new account")
        print("3 - Exit")
        choice = input("Your choice: ").strip()

        if choice == "3":
            return None
        if choice not in ("1", "2"):
            print("Invalid choice.")
            continue

        name = input("Username: ").strip()
        password = input("Password: ").strip()

        if choice == "1":
            user = library.login(name, password)
            if user:
                print(f"Welcome, {user.name}!")
                return user
            print("Wrong username or password.")
        elif not name or not password:
            print("Username and password cannot be empty.")
        else:
            user = User(name, password)
            if library.add_user(user):
                print(f"Account created. Welcome, {name}!")
                return user
            print("This username is already taken.")


def user_menu(library, user):
    while True:
        print("\n1 - List all books")
        print("2 - Borrow a book")
        print("3 - Return a book")
        print("4 - Show my borrowed books")
        print("5 - Save and exit")
        choice = input("Your choice: ").strip()

        if choice == "1":
            library.show_all_books()
        elif choice == "2":
            library.show_all_books()
            book = choose_book(library.books)
            if book:
                user.borrow_book(book)
        elif choice == "3":
            user.list_borrowed_books()
            if user.borrowed_books:
                book = choose_book(user.borrowed_books)
                if book:
                    user.return_book(book)
        elif choice == "4":
            user.list_borrowed_books()
        elif choice == "5":
            break
        else:
            print("Invalid choice.")


def library_system():
    library = Library("City Library")

    if os.path.exists(DATA_FILE):
        library.load(DATA_FILE)
    else:
        # First run: add some sample books
        library.add_book(Book("Sapiens", "Yuval Noah Harari", 2011))
        library.add_book(Novel("1984", "George Orwell", 1949, "Dystopia"))
        library.add_book(Novel("Kurk Mantolu Madonna", "Sabahattin Ali", 1943, "Romance"))
        library.add_book(Magazine("National Geographic", "Various", 2024, 5))

    user = login_screen(library)
    if user:
        user_menu(library, user)

    library.save(DATA_FILE)
    print("Data saved. Goodbye!")


# ==================== Main ====================
def main():
    question1()
    question2()
    question3()
    question4()
    question5()
    library_system()


if __name__ == "__main__":
    main()
