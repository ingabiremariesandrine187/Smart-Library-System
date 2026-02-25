"""
Utilities module for the Smart Library System.
Contains decorators and closures for access control and logging.
"""

from datetime import datetime
import functools


def track_access(func):
    """
    Decorator that logs method access with timestamp.
    
    This demonstrates decorator usage:
    - Wraps a function to add logging functionality
    - Records method name, arguments, and timestamp
    
    Args:
        func: The function to decorate
        
    Returns:
        wrapper: The decorated function
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # Get current timestamp
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Get the method name
        method_name = func.__name__
        
        # Get the object (self) if it exists
        obj = args[0] if args else None
        
        # Log the access
        print(f"[{timestamp}] Accessing: {method_name}")
        if obj and hasattr(obj, 'title'):
            print(f"[{timestamp}] Book: {obj.title}")
        
        # Execute the original function
        result = func(*args, **kwargs)
        
       
        print(f"[{timestamp}] Result: {result}")
        
        return result
    return wrapper


def permission_check(required_role):
    """
    Closure that creates a permission checking decorator.
    
    This demonstrates closures:
    - The inner function 'decorator' remembers 'required_role'
    - Even after permission_check returns, the role is remembered
    
    Args:
        required_role (str): The role required to access the method
        
    Returns:
        decorator: A decorator function that checks permissions
    """
    
    def decorator(func):
        """
        Inner decorator that checks user role.
        
        Args:
            func: The function to decorate
            
        Returns:
            wrapper: The permission-checking wrapper
        """
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            
            user_role = kwargs.get('user_role', None)
            
            if user_role != required_role:
                print(f"❌ Permission denied: {required_role} role required")
                return False
            
          
            kwargs.pop('user_role', None)
            
            
            return func(*args, **kwargs)
        return wrapper
    return decorator


def borrow_item(item, user):
    """
    Duck typing demonstration.
    
    This function works with ANY object that has a 'title' attribute.
    If it walks like a duck and quacks like a duck (has .title), it's a duck!
    
    Args:
        item: Any object with a .title attribute
        user (str): Person borrowing
        
    Returns:
        bool: True if borrowed successfully
    """
    print(f"\n🦆 Duck Typing in action: Trying to borrow '{item.title}'")
    
    
    if hasattr(item, 'borrow') and callable(getattr(item, 'borrow')):
        return item.borrow(user)
    else:
        print(f"   This item doesn't have a borrow method, but it has a title!")
        print(f"   So it quacks like a library item! 🦆")
        return True