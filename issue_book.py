from utils import *
from show_book import show_books

def issue_books():
    show_books()
    name=input("Enter the name of the book: ")
    if name in books:
        print("Books issued")
        books.remove(name)
        issued_books.append(name)
    else:
        print("book not available")