from functools import wraps
import logging
logger = logging.getLogger(__name__)

@wraps(func)
def my_transaction():
    def wrapper(*args,**kwargs):
        logger.info("Transaction started")
        result = func(*args, **kwargs)
        logger.info("Transaction completed!")
        return result


