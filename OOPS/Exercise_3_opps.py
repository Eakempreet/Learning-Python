class Book:
    def __init__(self, title, author, copies):   # title, author, copies = parameters
        self.title = title  # self.title, self.author, self.copies = attributes
        self.author = author
        self.copies = copies

    def borrow_book(self):
        if self.copies >= 1:
            self.copies -= 1
            return self.copies
        else:
            print("Book Not Available")

    def return_book(self):
        self.copies += 1
        return self.copies

    @classmethod
    def create_book(cls, title, author):
        return cls(title, author, 1)

    @staticmethod
    def is_valid_title(title):
        count = 0
        for i in title:
            count += 1

        if count >= 3:
            return True
        else:
            return False


book1 = Book.create_book("Python basics", "John Doe")
print(f'Book Title: {book1.title}')
print(f'Author: {book1.author}')
print(f'Copies Availabe: {book1.copies}')

print("Borrowing the book...")
book1.borrow_book()
print(f'Copies Availabe: {book1.copies}')

print("Borrowing the book...")
book1.borrow_book()
print(f'Copies Availabe: {book1.copies}')

print("Returning the book...")
book1.return_book()
print(f'Copies Availabe: {book1.copies}')


is_valid = Book.is_valid_title("Py")
print(f'Is "Py" a valid title? {is_valid}')


is_valid = Book.is_valid_title("Python Basics")
print(f'Is "Python Basics" a valid title? {is_valid}')
