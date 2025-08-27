from book import Book, Ebook, Textbook

print("WELCOME TO THE BOOK STORE!")
print("=" * 30)

novel = Book("Harry Potter", "J.K. Rowling", 400)
programming_ebook = Ebook("Learn Python", "Coding Expert", 250, 10)
math_textbook = Textbook("Algebra", "Math Professor", 500, "Math")

print("BOOK INFORMATION:")
print(novel.book_info())
print(programming_ebook.book_info())
print(math_textbook.book_info())
print()

print("TESTING BOOK ACTIONS:")
print(novel.borrow())
print(novel.read())
print(novel.return_book())
print()

print(programming_ebook.download())
print(programming_ebook.read_online())
print()

print(math_textbook.study())
print(math_textbook.borrow())
