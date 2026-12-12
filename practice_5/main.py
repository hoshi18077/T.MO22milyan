class Book:
    def __init__(self, title,pages):
        self.title = title
        self.pages = pages


    def add_pages(self, amount):
        self.pages += amount
        return self.pages

a = Book("Сказки", 18)
b = Book("Рассказы", 15)
print(a.title, a.pages)
print(b.title, b.pages)
print(a.add_pages(2))
print(a.pages, b.pages)

