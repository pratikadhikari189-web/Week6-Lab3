# Book Class
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True


# Member Class
class Member:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []


# Library Class
class Library:
    def __init__(self):
        self.books = []
        self.members = []

    def add_book(self, book):
        self.books.append(book)

    def borrow_book(self, member, book_title):
        for book in self.books:
            if book.title == book_title and book.available:
                book.available = False
                member.borrowed_books.append(book)
                print(f"{member.name} borrowed {book.title}")
                return
        print("Book not available")

    def return_book(self, member, book_title):
        for book in member.borrowed_books:
            if book.title == book_title:
                book.available = True
                member.borrowed_books.remove(book)
                print(f"{member.name} returned {book.title}")
                return
        print("Book not found")

    def display_books(self):
        for book in self.books:
            status = "Available" if book.available else "Borrowed"
            print(f"{book.title} by {book.author} - {status}")


# Testing
lib = Library()

book1 = Book("Python Basics", "John")
book2 = Book("OOP Concepts", "Smith")

lib.add_book(book1)
lib.add_book(book2)

member1 = Member("Aayu")

lib.borrow_book(member1, "Python Basics")
lib.display_books()

lib.return_book(member1, "Python Basics")
lib.display_books()