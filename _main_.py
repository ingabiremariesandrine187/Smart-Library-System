"""
Main entry point for the Smart Library System demo.
Run this file to see all features in action.
"""

import utils.transport
import utils.session
from library_system import Book, Library, DigitalBook, borrow_item


def demonstrate_magic_methods():
    """Demonstrate __str__, __len__, __eq__ magic methods."""
    print("\n" + "="*60)
    print("📚 PART 1: Magic Methods Demonstration")
    print("="*60)
    
    # Create books
    book1 = Book("1984", "George Orwell", 328)
    book2 = Book("1984", "George Orwell", 328)  # Same book
    book3 = Book("Animal Farm", "George Orwell", 112)
    
    # __str__ demonstration
    print("\n📖 __str__() demonstration:")
    print(f"Book 1: {book1}")
    print(f"Book 2: {book2}")
    print(f"Book 3: {book3}")
    
    # __len__ demonstration
    print(f"\n📄 __len__() demonstration:")
    print(f"'{book1.title}' has {len(book1)} pages")
    print(f"'{book3.title}' has {len(book3)} pages")
    
    # __eq__ demonstration
    print(f"\n⚖️  __eq__() demonstration:")
    print(f"book1 == book2: {book1 == book2} (Same title/author)")
    print(f"book1 == book3: {book1 == book3} (Different books)")


def demonstrate_library_iteration():
    """Demonstrate Library iteration using __getitem__."""
    print("\n" + "="*60)
    print("🔄 PART 2: Library Iteration (__getitem__)")
    print("="*60)
    
    # Create library
    library = Library("City Central")
    
    # Add books
    books = [
        Book("1984", "George Orwell", 328),
        Book("Brave New World", "Aldous Huxley", 288),
        Book("Fahrenheit 451", "Ray Bradbury", 249)
    ]
    
    # Add books with Admin permission
    for book in books:
        library.add_book(book, user_role="Admin")
    
    print(f"\n📚 Library: {library}")
    
    # Iterate using __getitem__ (for loop works!)
    print("\n📖 Books in library (using iteration):")
    for i, book in enumerate(library):
        print(f"  {i+1}. {book}")
    
    # Access by index
    print(f"\n🔍 First book: {library[0]}")


def demonstrate_decorators_and_closures():
    """Demonstrate track_access decorator and permission_check closure."""
    print("\n" + "="*60)
    print("🎭 PART 3: Decorators & Closures")
    print("="*60)
    
    # Create library and books
    library = Library("Tech University")
    book = Book("Python Basics", "John Smith", 500)
    
    # Add book with Admin permission
    print("\n✅ Adding book with Admin role:")
    library.add_book(book, user_role="Admin")
    
    print("\n❌ Trying to add book with User role:")
    library.add_book(Book("Another Book", "Jane Doe", 300), user_role="User")
    
    # Borrow and return (track_access will log)
    print("\n📤 Borrowing book (track_access logs):")
    book.borrow("Alice")
    
    print("\n📥 Returning book:")
    book.return_book()


def demonstrate_duck_typing():
    """Demonstrate Duck Typing with borrow_item function."""
    print("\n" + "="*60)
    print("🦆 PART 4: Duck Typing Demonstration")
    print("="*60)
    
    # Create a proper Book object
    book = Book("The Hobbit", "J.R.R. Tolkien", 310)
    
    # Create a "duck" object (any object with a title)
    class Magazine:
        def __init__(self, title):
            self.title = title
    
    magazine = Magazine("Tech Monthly")
    
    # Try borrowing both
    print("\n📚 Borrowing a Book:")
    result = borrow_item(book, "Bob")
    print(f"   Result: {result}")
    
    print("\n📰 Borrowing a Magazine (not a Book, but has title):")
    result = borrow_item(magazine, "Bob")
    print(f"   Result: {result}")


def demonstrate_mro_concept():
    """Demonstrate Method Resolution Order with DigitalBook."""
    print("\n" + "="*60)
    print("🔍 PART 5: MRO (Method Resolution Order) Preview")
    print("="*60)
    
    # Create a digital book
    digital_book = DigitalBook(
        "Python Guide", 
        "Jane Doe", 
        400, 
        "2.0", 
        "PDF"
    )
    
    print(f"\n📱 Digital Book: {digital_book}")
    print(f"\n📊 MRO of DigitalBook:")
    for i, cls in enumerate(DigitalBook.__mro__):
        print(f"  {i+1}. {cls.__name__}")


def main():
    """Main function to run all demonstrations."""
    print("\n" + "🎉"*30)
    print("     SMART LIBRARY SYSTEM DEMO")
    print("🎉"*30)
    
    # Run all demonstrations
    demonstrate_magic_methods()
    demonstrate_library_iteration()
    demonstrate_decorators_and_closures()
    demonstrate_duck_typing()
    demonstrate_mro_concept()
    
    print("\n" + "="*60)
    print("✅ Demo Complete!")
    print("="*60)


if __name__ == "__main__":
    main()