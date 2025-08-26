#base class : Library
class Library:
    def __init__(self,name, address,books,members):
        #Attributes (encapsulation)
        self.name =name
        self.address = address
        self.books = books
        self.members= members 

    #Methods
    #adding a book to the library
    def add_book(self, book):
        self.books.append(book)
        print(f'Book "{book}" added to the library.')
    #removing a book from the library
    def remove_book(self, book):
        if book in self.books:
            self.books.remove(book)
            print(f'Book "{book}" removed from the library.')
        else:
            print(f'Book "{book}" not found in the library.')
    #registering a new member
    def register_member(self, member):
        self.members.append(member)
        print(f'Member "{member}" registered to the library.')

    #searching for a book
    def search_book(self, book):
        if book in self.books:
            print(f'Book "{book}" is available in the library.')
        else:
            print(f'Book "{book}" is not available in the library.')

    #Inheritance layer
    class Member:
        def __init__(self, name, member_id):
            self.name = name
            self.member_id = member_id
            self.borrowed_books = []

        #Method to borrow a book
        def borrow_book(self, book, library):
            if book in library.books:
                library.books.remove(book)
                self.borrowed_books.append(book)
                print(f'Book "{book}" borrowed by member "{self.name}".')
            else:
                print(f'Book "{book}" is not available in the library.')

        #Method to return a book
        def return_book(self, book, library):
            if book in self.borrowed_books:
                self.borrowed_books.remove(book)
                library.books.append(book)
                print(f'Book "{book}" returned by member "{self.name}".')
            else:
                print(f'Member "{self.name}" does not have the book "{book}".')

        #polymorphism layer: Overriding __str__ method
        def __str__(self):
            return f'Member Name: {self.name}, Member ID: {self.member_id}, Borrowed Books: {self.borrowed_books}'
#Example usage
if __name__ == "__main__":  
    #Creating a library instance
    my_library = Library("City Library", "123 Main St", ["Book A", "Book B"], [])

    #Adding a book
    my_library.add_book("Book C")

    #Removing a book
    my_library.remove_book("Book B")

    #Registering a member
    member1 = Library.Member("Alice", 1)
    my_library.register_member(member1)

    #Searching for a book
    my_library.search_book("Book A")

    #Member borrowing a book
    member1.borrow_book("Book A", my_library)

    #Member returning a book
    member1.return_book("Book A", my_library)

    #Printing member details
    print(member1)  #This will call the overridden __str__ method   