from datetime import  date
from functools import wraps
def logger(log_level="info"):
    def wrapper(func):
        @wraps(func)
        def log_info(*args, **kwargs):
            print(f"calling {str(func.__name__)} at {date.today()}")
            result = func(*args, **kwargs)
            print(f"Execution completed for {str(func.__name__)} at {date.today()}")
            return result
        return log_info
    return wrapper


@logger(log_level="warning")
def say_hello():
    print("Learning decorators")
say_hello()