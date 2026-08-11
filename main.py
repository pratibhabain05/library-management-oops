print("Library Management System")

from book import Book
from user import User
from library import Library


# Create objects
b1 = Book("Python Programming", "Pratibha", 5)
b2 = Book("Till the last Breath", "Durjoy Dutta", 7)

u1 = User("pratibha", 9390)

l1 = Library()


# Add books to library
l1.add_books(b1)
l1.add_books(b2)


# Show user details
u1.show()

# Show all books
l1.show_books()

# Borrow a book
l1.borrow_book("Till the last Breath")

# Show books after borrowing
l1.show_books()

# Return a book
l1.return_book("Till the last Breath")

# Show books after returning
l1.show_books()

# Search a book
l1.search_book("Python Programming")



