class Library:

    def __init__(self):
        self.books = []

    def add_books(self,add_book):
        self.books.append(add_book)

    def show_books(self):
        for book in self.books:
            book.show_details()

    def borrow_book(self, title):
        found = False


        for book in self.books:
            if book.title == title:
                book.borrow_book()
                found = True

        if found == False:
            print("book not found")

    def return_book(self, title):
        found = False

        for book in self.books:
            if book.title == title:
               book.return_book()
               found = True

        if found == False:
           print("Book not found")

    def search_book(self, title):
        found = False

        for book in self.books:
            if book.title == title:
                book.show_details()
                found = True

        if found == False:
            print("Book not found")        

                           

l1 = Library()        

