from functools import wraps

from app.settings import logger


def log_request(func):
    """
    Decorator that logs requests handled by DRF views.

    Captures request details (user, path, method, content_type) and logs
    them before running the view method.

    Usage:
        @log_request
        def list(self, request, *args, **kwargs):
            return super().list(request, *args, **kwargs)
    """

    @wraps(func)
    def wrapper(self, request, *args, **kwargs):
        logger_data = {
            'user': request.user.email if request.user.is_authenticated else 'anonymous',
            'path': request.path,
            'method': request.method,
            'content_type': request.content_type,
        }
        logger.info(logger_data)

        try:
            return func(self, request, *args, **kwargs)
        except Exception as e:
            logger.error(logger_data, exc_info=True)
            raise e

    return wrapper
