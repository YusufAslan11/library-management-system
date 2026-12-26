import os

DATA_FILE = "library.json"


def add_default_books(library):
    library.add_book(Book("Sapiens", "Yuval Noah Harari", 2011))
    library.add_book(Novel("1984", "George Orwell", 1949, "Dystopian"))
    library.add_book(Novel("Crime and Punishment", "Fyodor Dostoevsky", 1866, "Classic"))
    library.add_book(Magazine("National Geographic", "Various", 2023, 5))


def choose_book(books):
    """Shows a numbered list and returns the selected book (or None)."""
    for i, book in enumerate(books, start=1):
        print(f"{i} - {book.title} ({book.author})")

    choice = input("Book number (0 to cancel): ").strip()
    if choice == "0":
        return None
    if not choice.isdigit() or int(choice) > len(books):
        print("Invalid number!")
        return None
    return books[int(choice) - 1]


def create_account(library):
    name = input("New username: ").strip()
    password = input("New password: ").strip()

    if not name or not password:
        print("Username and password cannot be empty!")
        return None
    if any(user.name == name for user in library.users):
        print("This username is already taken!")
        return None

    user = User(name, password)
    library.add_user(user)
    library.save(DATA_FILE)
    print("Account created!")
    return user


def login_screen(library):
    """Returns the logged-in user, or None if the user wants to exit."""
    while True:
        print(f"\n=== {library.name} ===")
        print("1 - Log in")
        print("2 - Create account")
        print("3 - Exit")
        choice = input("Your choice: ").strip()

        if choice == "1":
            name = input("Username: ").strip()
            password = input("Password: ").strip()
            user = library.login(name, password)
            if user:
                return user
            print("Wrong username or password!")
        elif choice == "2":
            user = create_account(library)
            if user:
                return user
        elif choice == "3":
            return None
        else:
            print("Invalid choice!")


def user_menu(library, user):
    print(f"\nWelcome, {user.name}!")

    while True:
        print("\n--- MENU ---")
        print("1 - List all books")
        print("2 - Borrow a book")
        print("3 - Return a book")
        print("4 - Show my borrowed books")
        print("5 - Save and exit")
        choice = input("Your choice: ").strip()

        if choice == "1":
            library.show_all_books()

        elif choice == "2":
            available = [book for book in library.books if not book.is_borrowed]
            if not available:
                print("No books available right now.")
                continue
            book = choose_book(available)
            if book:
                user.borrow_book(book)
                print(f"You borrowed '{book.title}'.")

        elif choice == "3":
            if not user.borrowed_books:
                print("You have no borrowed books.")
                continue
            book = choose_book(user.borrowed_books)
            if book:
                user.return_book(book)
                print(f"You returned '{book.title}'.")

        elif choice == "4":
            user.list_borrowed_books()

        elif choice == "5":
            break

        else:
            print("Invalid choice!")


def main():
    library = Library("City Library")

    if os.path.exists(DATA_FILE):
        library.load(DATA_FILE)
    else:
        add_default_books(library)

    user = login_screen(library)
    if user:
        user_menu(library, user)

    library.save(DATA_FILE)
    print("Data saved. Goodbye!")


if __name__ == "__main__":
    main()