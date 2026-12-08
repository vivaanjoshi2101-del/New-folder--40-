class Book:
    def __init__(self, name, author, year):
        self.name = name
        self.author = author
        self.year = year

def borrow(book, borrower):
    print(f"{borrower} has borrowed '{book.name}' by {book.author} ({book.year}).")

def return_book(book, borrower):
    print(f"{borrower} has returned '{book.name}' by {book.author} ({book.year}).")

book1 = Book("1984", "George Orwell", 1949)
book2 = Book("To Kill a Mockingbird", "Harper Lee", 1960)
book3 = Book("The Great Gatsby", "F. Scott Fitzgerald", 1925)

print("Available books:")
print(f"1. {book1.name} by {book1.author} ({book1.year})")
print(f"2. {book2.name} by {book2.author} ({book2.year})")
print(f"3. {book3.name} by {book3.author} ({book3.year})")

input_book_name = input("Enter the name of the book you want to borrow: ")
if input_book_name == book1.name:
    borrower_name = input("Enter your name: ")
    borrow(book1, borrower_name)
elif input_book_name == book2.name:
    borrower_name = input("Enter your name: ")
    borrow(book2, borrower_name)
elif input_book_name == book3.name:
    borrower_name = input("Enter your name: ")
    borrow(book3, borrower_name)
else:
    print("Book not found.")

input_return_book_name = input("Enter the name of the book you want to return: ")
if input_return_book_name == book1.name:
    borrower_name = input("Enter your name: ")
    return_book(book1, borrower_name)
elif input_return_book_name == book2.name:
    borrower_name = input("Enter your name: ")
    return_book(book2, borrower_name)
elif input_return_book_name == book3.name:
    borrower_name = input("Enter your name: ")
    return_book(book3, borrower_name)
else:
    print("Book not found.")