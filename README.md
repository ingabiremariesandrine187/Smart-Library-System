# Smart Library System 📚

A Python implementation demonstrating advanced language features including OOP, Magic Methods, Decorators, Closures, and Packaging.

## Features Demonstrated

### 1. Magic Methods (Dunder Methods)
- `__str__`: User-friendly string representation
- `__len__`: Returns number of pages
- `__eq__`: Compares books by title and author
- `__getitem__`: Makes Library iterable

### 2. Decorators
- `@track_access`: Logs method access with timestamps
- `@permission_check`: Closure-based access control

### 3. Duck Typing
- `borrow_item()` function works with any object having a `title` attribute

### 4. Method Resolution Order (MRO) Analysis

## Method Resolution Order (MRO) Explanation

### C3 Linearization Algorithm

When we create a `DigitalBook` class that inherits from both `Book` and `Software`:

```python
class DigitalBook(Book, Software):
    pass