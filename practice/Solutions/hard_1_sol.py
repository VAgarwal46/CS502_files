class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_checked_out = False
        self.checked_out_by = None
    
    def __str__(self):
        status = "Checked out" if self.is_checked_out else "Available"
        return f"'{self.title}' by {self.author} ({status})"


class Library:
    def __init__(self):
        self.books = {}  # isbn -> Book object
        self.members = {}  # member_id -> list of checked out ISBNs
    
    def add_book(self, book):
        """Add a book to the library"""
        self.books[book.isbn] = book
    
    def register_member(self, member_id):
        """Register a new library member"""
        if member_id not in self.members:
            self.members[member_id] = []
    
    def checkout_book(self, isbn, member_id):
        """Check out a book to a member"""
        if member_id not in self.members:
            return f"member {member_id} not found"
        if isbn not in self.books:
            return f"Book with ISBN {isbn} not found."
        
        book = self.books[isbn]
        
        if book.is_checked_out:
            return f"Book is already checked out by {book.checked_out_by}."
        
        # BUG: Doesn't check if member has too many books (limit should be 3)
        if len(self.members[member_id]) >= 3:
            return f"max limit of checkouts for member {member_id} reached"
        book.is_checked_out = True
        book.checked_out_by = member_id
        self.members[member_id].append(isbn)
        
        return f"Book '{book.title}' checked out successfully."
    
    def return_book(self, isbn, member_id):
        """Return a book to the library"""
        if isbn not in self.books:
            return f"Book with ISBN {isbn} not found."
        
        book = self.books[isbn]
        
        # BUG: Doesn't verify the person returning is who checked it out
        if isbn not in self.members[member_id]:
            return f"The member {member_id} does not have the book {isbn} checked out"
        if not book.is_checked_out:
            return "Book was not checked out."
        
        book.is_checked_out = False
        book.checked_out_by = None
        
        self.members[member_id].remove(isbn)
        
        return f"Book '{book.title}' returned successfully."
    
    def get_member_books(self, member_id):
        """Get list of books checked out by a member"""
        if member_id not in self.members:
            return []
        
        member_books = []
        for isbn in self.members[member_id]:
            if isbn in self.books:
                member_books.append(self.books[isbn])
        
        return member_books
    
    def find_books_by_author(self, author):
        """Find all books by a specific author"""
        matching_books = []
        for book in self.books.values():
            if book.author.lower() == author.lower():
                matching_books.append(book)
        return matching_books


def test():
    # Create library
    library = Library()
    
    # Add books
    book1 = Book("Python Crash Course", "Eric Matthes", "001")
    book2 = Book("Clean Code", "Robert Martin", "002")
    book3 = Book("The Pragmatic Programmer", "Hunt & Thomas", "003")
    book4 = Book("Python Tricks", "Dan Bader", "004")
    
    library.add_book(book1)
    library.add_book(book2)
    library.add_book(book3)
    library.add_book(book4)
    
    # Register members
    library.register_member("M001")
    library.register_member("M002")
    
    print("=== Test 1: Basic Checkout ===")
    print(library.checkout_book("001", "M001"))
    print(library.checkout_book("002", "M001"))
    print()
    
    print("=== Test 2: Checkout Already Checked Out Book ===")
    print(library.checkout_book("001", "M002"))
    print()
    
    print("=== Test 3: Unregistered Member ===")
    print(library.checkout_book("003", "M999")) 
    print()
    
    print("=== Test 4: Return Book ===")
    print(library.return_book("001", "M001"))
    books = library.get_member_books("M001")
    print(f"M001 still has {len(books)} book(s) checked out")
    print(f"Expected: 1 book")
    print()
    
    print("=== Test 5: Wrong Person Returning ===")
    print(library.checkout_book("001", "M001"))
    print(library.return_book("001", "M002")) 
    print()
    
    print("=== Test 6: Search by Author ===")
    results = library.find_books_by_author("eric matthes")
    print(f"Books by 'eric matthes': {len(results)} found")
    print(f"Expected: 1 book")
    print()
    
    print("=== Test 7: Member Book Limit ===")
    library.checkout_book("002", "M002")
    library.checkout_book("003", "M002")
    library.checkout_book("004", "M002")
    books = library.get_member_books("M002")
    print(f"M002 has {len(books)} books (limit should be 3)")

test()