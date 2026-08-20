class book:
    def __init__(self, title, author):
        self.title= title
        self.author = author
        self.available = True

    def display_info(self):
        status = "Available" if self.available else "Borrowed"
        print(f"{self.title} by {self.author} - {status}")

class Person:
    def __init__(self, name):
        self.name = name

class Member(Person):
    def __init__(self,name, member_id):
        super().__init__(name)
        self.member_id = member_id
        self.borrowed_books = []

class Library:
    def __init__(self):
        self.books = []
        self.memebers = []

    def add_book(self, book):
        self.books.append(book)
        print(f"book" {book_title "added"})
    def show_books(self) 