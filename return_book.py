from utils import issued_books,books

def return_books():
    name=input("Enter the name of the book: ")
    if name in issued_books:
        print("book returned")
        issued_books.remove(name)
        books.append(name)
    else:
        print("no books to return")