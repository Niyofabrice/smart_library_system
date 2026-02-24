from core import Book, Library

# for Duck typing test
class Magazine:
    def __init__(self, title):
        self.title = title


def main():
    kigali_library = Library("Kigali Library")
    book1 = Book("The Princess and the Frog", "E. D. Baker", 348)
    book2 = Book("Python Advanced", "Guido", 500)
    mag = Magazine("Tech Weekly")

    # Access control
    print("=== Access Control ===")
    print("Adding without Admin role:")
    # Should fail
    kigali_library.add_book(book1)
    print("\nAdding with Admin role:")
    kigali_library.add_book(book1, user_role="Admin")
    kigali_library.add_book(book2, user_role="Admin")

    # Iteration
    print("\n=== Iteration ===")
    for item in kigali_library:
        print(f"Library contains: {item}")

    # Logging after borrowing or returning an item(book)
    print("\n=== Logging ===")
    kigali_library.borrow_item(book1)
    kigali_library.return_item(book1)

    # Duck typing
    print("\n=== Duck Typing ===")
    kigali_library.borrow_item(book1)
    kigali_library.borrow_item(mag)


if __name__ == "__main__":
    main()
