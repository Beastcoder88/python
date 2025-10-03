class library:
    def __init__(self):
        self.noOfBooks = 0
        self.books = []

    def addBook(self,book):
        self.books.append(book)
        self.noOfBooks = len(self.books)

    def showInfo(self):
        print(f"the library has {self.noOfBooks} and the books are")
        for book in self.books:
            print(book)

l1 = library()
l1.addBook("harry potter")
l1.addBook("rich DAD and poor DAD")
l1.addBook("jeevan ki khoj")
l1.showInfo()
