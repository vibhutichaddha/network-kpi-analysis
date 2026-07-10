import logging
import time
from functools import wraps
logging.basicConfig(level=logging.INFO,format="%(asctime)s-%(levelname)s-%(message)s")
logging.getLogger("matplotlib").setLevel(logging.WARNING)
def execution_time(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        start_time=time.time()
        result=func(*args,**kwargs)
        end_time=time.time()
        execution_duration=end_time-start_time
        print(f"{func.__name__}executed in"f"{execution_duration:.6f} seconds")
        return result
    return wrapper
def log_function(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        logging.info(f"Executing function:{func.__name__}")
        result=func(*args,**kwargs)
        logging.info(f"Function{func.__name__}completed")
        return result
    return wrapper