class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.is_borrowed = False
    
    def read(self):
        if not self.is_borrowed:
            return f"Reading {self.title} by {self.author}... 📖"
        else:
            return "This book is borrowed right now! 😞"
    
    def borrow(self):
        if not self.is_borrowed:
            self.is_borrowed = True
            return f"You borrowed {self.title}! ✅"
        else:
            return "Someone already borrowed this book! ❌"
    
    def return_book(self):
        self.is_borrowed = False
        return f"Thanks for returning {self.title}! 📚"
    
    def book_info(self):
        status = "Available" if not self.is_borrowed else "Borrowed"
        return f"'{self.title}' by {self.author} | {self.pages} pages | Status: {status}"

class Ebook(Book):
    def __init__(self, title, author, pages, file_size):
        super().__init__(title, author, pages)
        self.file_size = file_size
    
    def download(self):
        return f"Downloading {self.title}... Size: {self.file_size}MB ⬇️"
    
    def read_online(self):
        return f"Reading {self.title} online... 🌐"

class Textbook(Book):
    def __init__(self, title, author, pages, subject):
        super().__init__(title, author, pages)
        self.subject = subject
    
    def study(self):
        return f"Studying {self.subject} from {self.title}... ✏️"
    
    def book_info(self):
        base_info = super().book_info()
        return f"{base_info} | Subject: {self.subject}"

print("=== BOOK LIBRARY SYSTEM ===")
print("=" * 30)

book1 = Book("The Great Adventure", "John Smith", 200)
ebook1 = Ebook("Python Basics", "Jane Doe", 150, 5)
textbook1 = Textbook("Math World", "Dr. Math", 300, "Mathematics")

print(book1.book_info())
print(book1.borrow())
print(book1.read())
print()

print(ebook1.book_info())
print(ebook1.download())
print(ebook1.read_online())
print()

print(textbook1.book_info())
print(textbook1.study())
print(textbook1.borrow())
print(textbook1.return_book())
