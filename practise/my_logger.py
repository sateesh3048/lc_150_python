import logging
import time
from functools import wraps

logger = logging.getLogger(__name__)


def log_execution(level=logging.INFO, log_args=False):
    """
    Production grade logging decorator
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):

            start_time = time.perf_counter()

            try:

                result = func(*args, **kwargs)
                elapsed = (time.perf_counter() - start_time) * 1000

                if log_args:
                    logger.log(
                        level,
                        "Executed %s in %.2f ms | args=%s | kwargs=%s",
                        func.__qualname__,
                        elapsed,
                        args,
                        kwargs
                    )
                else:
                    logger.log(
                        level,
                        "Executed %s in %.2f ms",
                        func.__qualname__,
                        elapsed
                    )
                return result
            except Exception as exc:
                elapsed = (time.perf_counter() - start_time) * 1000
                logger.exception("Failed %s at %.2f ms", func.__qualname__, elapsed)
                raise
        return wrapper
    return decorator
