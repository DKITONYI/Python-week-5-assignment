
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def describe(self):
        print(f"'{self.title}' by {self.author}")


class PrintedBook(Book):
    def __init__(self, title, author, cover_type):
        super().__init__(title, author)
        self.cover_type = cover_type

    def describe(self):
        print(f"Printed Book: '{self.title}' by {self.author}, Cover Type: {self.cover_type}")

class EBook(Book):
    def __init__(self, title, author, file_size):
        super().__init__(title, author)
        self.file_size = file_size

    def describe(self):
        print(f"E-Book: '{self.title}' by {self.author}, File Size: {self.file_size}MB")

class AudioBook(Book):
    def __init__(self, title, author, duration):
        super().__init__(title, author)
        self.duration = duration

    def describe(self):
        print(f"Audio Book: '{self.title}' by {self.author}, Duration: {self.duration} hours")


books = [
    PrintedBook("1984", "George Orwell", "Hardcover"),
    EBook("Python Crash Course", "Eric Matthes", 5),
    AudioBook("Becoming", "Michelle Obama", 19)
]

for b in books:
    b.describe()
