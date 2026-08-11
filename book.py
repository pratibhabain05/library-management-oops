class Book:

    def __init__(self, title, author, copies):
        self.title = title
        self.author = author
        self.__copies = copies

    def show_details(self):
       
       print("Title:", self.title)

       print("Author:", self.author)

       print("Copies:", self.__copies)   

    def borrow_book(self):

       if self.__copies > 0:
        self.__copies -= 1
        print("Book borrowed successfully")
       else:
        print("Book is not available") 

    def return_book(self):
       
       self.__copies += 1
       print("Book returned successfully")   