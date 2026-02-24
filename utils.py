from datetime import datetime
from functools import wraps


def track_access(func):
    """Decorator that logs the method's name, arguments, and timestamp"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Method name: {func.__name__}")
        print(f"Arguments: {args}, {kwargs}")
        print(f"At: {datetime.now()}")
        return func(*args, **kwargs)
    return wrapper


def permission_check(required_role):
    """Decorator factory that restricts access based on a user's role"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            user_role = kwargs.get('user_role')
            if user_role == required_role:
                return func(*args, **kwargs)
            else:
                return f"Access denied: {required_role} role required"
        return wrapper
    return decorator