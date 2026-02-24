from datetime import datetime

from utils import track_access, permission_check


class Book:
    """Represents a book with a title, author, and number of pages"""
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.created_at = datetime.now()

    def __str__(self):
        """Return a user-friendly string representation of the book"""
        return f"{self.title} by {self.author}"

    def __len__(self):
        """Return the number of pages in the book"""
        return self.pages

    def __eq__(self, other_book):
        """Check equality based on title and author"""
        if not isinstance(other_book, Book):
            return False
        if (other_book.title == self.title) and (other_book.author == self.author):
            return True
        return False

    def __repr__(self):
        """Return a string representation for debugging"""
        return f"Book(title='{self.title}', author='{self.author}', pages='{self.pages}')"


class Library:
    """Represents a library containing a collection of books"""
    def __init__(self, name, books=None):
        if books is None:
            books = []
        self.name = name
        self._books = books

    @permission_check("Admin")
    def add_book(self, book, user_role=None):
        """Add a book to the library. Requires 'Admin' role"""
        self._books.append(book)
        print(f"Book '{book.title}' added to {self.name}")

    def __getitem__(self, book):
        """Allow iteration over books in the library"""
        return self._books[book]

    def __len__(self):
        """Return the total number of books in the library"""
        return len(self._books)

    def __repr__(self):
        """Return a string representation of the library"""
        return f"Library(name='{self.name}')"

    @track_access
    def borrow_item(self, item):
        """
        Simulate borrowing an item
        Demonstrates Duck Typing by accepting any object with a .title attribute
        """
        try:
            print(f"Borrowing item: {item.title}")
        except AttributeError:
            print("Item cannot be borrowed (no title).")

    @track_access
    def return_item(self, item):
        """Simulate returning an item"""
        print(f"{item} was returned")
