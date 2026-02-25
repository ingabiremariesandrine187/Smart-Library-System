"""
Core module for the Smart Library System.
Contains Book and Library classes with magic methods.
"""

import datetime
from .utils import track_access, permission_check  # We'll create this next


class Book:
    """
    A class representing a book in the library.
    
    This class demonstrates several magic methods:
    - __str__: User-friendly string representation
    - __len__: Returns number of pages
    - __eq__: Compares books by title and author
    - __repr__: Developer-friendly representation
    """
    
    def __init__(self, title, author, pages):
        """
        The constructor - called when we create a new book.
        
        Args:
            title (str): The book's title
            author (str): The book's author
            pages (int): Number of pages
        """
        self.title = title
        self.author = author
        self.pages = pages
        self.is_borrowed = False
        self.borrowed_by = None
        self.borrow_date = None
    
    def __str__(self):
        """
        User-friendly string representation.
        
        Returns:
            str: "Title by Author"
        """
        return f"{self.title} by {self.author}"
    
    def __len__(self):
        """
        Returns the number of pages.
        
        Returns:
            int: Number of pages
        """
        return self.pages
    
    def __eq__(self, other):
        """
        Compare two books for equality.
        
        Books are equal if they have the same title and author.
        
        Args:
            other (Book): Another book to compare
            
        Returns:
            bool: True if books are equal, False otherwise
        """
        if not isinstance(other, Book):
            return False
        return self.title == other.title and self.author == other.author
    
    def __repr__(self):
        """
        Developer-friendly representation.
        
        Returns:
            str: String that could recreate the object
        """
        return f"Book('{self.title}', '{self.author}', {self.pages})"
    
    @track_access
    def borrow(self, user):
        """
        Borrow the book.
        
        Args:
            user (str): Name of person borrowing
            
        Returns:
            bool: True if successful, False if already borrowed
        """
        if not self.is_borrowed:
            self.is_borrowed = True
            self.borrowed_by = user
            self.borrow_date = datetime.datetime.now()
            print(f"✓ '{self.title}' borrowed by {user}")
            return True
        else:
            print(f"✗ '{self.title}' is already borrowed by {self.borrowed_by}")
            return False
    
    @track_access
    def return_book(self):
        """
        Return the book to the library.
        
        Returns:
            bool: True if successful, False if wasn't borrowed
        """
        if self.is_borrowed:
            print(f"✓ '{self.title}' returned by {self.borrowed_by}")
            self.is_borrowed = False
            self.borrowed_by = None
            self.borrow_date = None
            return True
        else:
            print(f"✗ '{self.title}' wasn't borrowed")
            return False


class Library:
    """
    A collection of books that is iterable.
    
    This class demonstrates container magic methods:
    - __getitem__: Makes the library indexable and iterable
    - __len__: Returns the number of books
    - __contains__: Allows 'book in library' checks
    
    Attributes:
        name (str): Library name
        books (list): List of Book objects
        access_log (list): Log of all access events
    """
    
    def __init__(self, name):
        """
        Initialize a new Library.
        
        Args:
            name (str): Name of the library
        """
        self.name = name
        self.books = []
        self.access_log = []
    
    def add_book(self, book):
        """
        Add a book to the library.
        
        Args:
            book (Book): The book to add
        """
        if book not in self.books:
            self.books.append(book)
            print(f"✓ Added: {book}")
        else:
            print(f"✗ Book already exists: {book}")
    
    def remove_book(self, book):
        """
        Remove a book from the library.
        
        Args:
            book (Book): The book to remove
        """
        if book in self.books:
            self.books.remove(book)
            print(f"✓ Removed: {book}")
        else:
            print(f"✗ Book not found: {book}")
    
    def find_book(self, title):
        """
        Find a book by its title.
        
        Args:
            title (str): The title to search for
            
        Returns:
            Book or None: The found book, or None if not found
        """
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None
    
    def get_available_books(self):
        """
        Get all books that are not borrowed.
        
        Returns:
            list: List of available books
        """
        return [book for book in self.books if not book.is_borrowed]
    
    def get_borrowed_books(self):
        """
        Get all books that are currently borrowed.
        
        Returns:
            list: List of borrowed books
        """
        return [book for book in self.books if book.is_borrowed]
    
    # Magic Methods
    
    def __getitem__(self, index):
        """
        Magic Method: Makes the library indexable and iterable.
        
        Allows us to do:
        - library[0] (to get first book)
        - for book in library: (iterate through books)
        
        Args:
            index (int): The index position
            
        Returns:
            Book: The book at that index
        """
        return self.books[index]
    
    def __len__(self):
        """
        Magic Method: Returns the number of books.
        
        Allows us to do len(library)
        
        Returns:
            int: Number of books
        """
        return len(self.books)
    
    def __contains__(self, book):
        """
        Magic Method: Allows 'book in library' checks.
        
        Args:
            book (Book): The book to check for
            
        Returns:
            bool: True if the book is in the library
        """
        return book in self.books
    
    def __str__(self):
        """
        String representation of the library.
        
        Returns:
            str: Library name and book count
        """
        available = len(self.get_available_books())
        borrowed = len(self.get_borrowed_books())
        return f"📚 '{self.name}' Library: {len(self)} total ({available} available, {borrowed} borrowed)"
    
    def __iter__(self):
        """
        Make the library iterable.
        
        This allows us to do: for book in library:
        
        Returns:
            iterator: Iterator over books
        """
        return iter(self.books)


# Classes for MRO Demonstration
class Software:
    """
    Hypothetical Software class for MRO demonstration.
    """
    
    def __init__(self, version):
        """
        Initialize Software.
        
        Args:
            version (str): Software version
        """
        self.version = version
    
    def get_version(self):
        """
        Get software version.
        
        Returns:
            str: Version string
        """
        return f"Version {self.version}"
    
    def __str__(self):
        """
        String representation.
        
        Returns:
            str: Software info
        """
        return f"Software v{self.version}"


class DigitalBook(Book, Software):
    """
    Digital book that inherits from both Book and Software.
    
    This class demonstrates multiple inheritance and is used
    to explain Method Resolution Order (MRO).
    """
    
    def __init__(self, title, author, pages, version, file_format):
        """
        Initialize a DigitalBook.
        
        Args:
            title (str): Book title
            author (str): Book author
            pages (int): Number of pages
            version (str): Software version
            file_format (str): File format (PDF, EPUB, etc.)
        """
        # Call parent classes
        Book.__init__(self, title, author, pages)
        Software.__init__(self, version)
        
        self.file_format = file_format
        self.download_link = None
    
    def __str__(self):
        """
        Override string representation to include digital info.
        
        Returns:
            str: Enhanced book description
        """
        return f"📱 {super().__str__()} [{self.file_format}]"
    
    def get_info(self):
        """
        Get complete digital book information.
        
        Returns:
            str: Combined book and software info
        """
        book_info = str(self)
        version_info = self.get_version()
        return f"{book_info} - {version_info}"