class Book:
    def __init__(self, title, author, _copies):
        self.title = title
        self.author = author
        self._copies = _copies

    def borrow_book(self):
        if self._copies >= 1:
            self._copies -= 1
            return self._copies
        else:
            print("No copies availabe")

    def return_book(self):
        self._copies += 1
        return self._copies


class Library():
    book = []

    def __init__(self, book):
        self.book = book

    def add_book(self, abook):
        self.book.append(abook)
        return self.book

    def list_books(self):
        for b in self.book:
            print(f'Title: {b.title}, Author: {b.author}, Copies: {b._copies}')


class DigitalBook(Book):
    def __init__(self, title, author, _copies, file_size):
        super().__init__(title, author, _copies)
        self.file_size = file_size

    def borrow_book(self):
        print("Digital books cannot be borrowed")


book1 = Book("Python", "John", 2)
digitalbook1 = DigitalBook("36 Laws", "Petter", 3, 5)

kitabe = [book1, digitalbook1]

my_library = Library(kitabe)

print("Borrowing the book...")
borrow1 = book1.borrow_book()
print(f'Number of copies remain: {borrow1}')


print("Borrowing the book...")
borrow2 = digitalbook1.borrow_book()

print("List of books:")
my_library.list_books()
