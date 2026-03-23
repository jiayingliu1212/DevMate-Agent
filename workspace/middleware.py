def log_request_middleware(func):
    def wrapper(*args, **kwargs):
        logger = logging.getLogger(__name__)
        logger.info(f'Request received: {args[0].request.method} {args[0].request.path}')
        response = func(*args, **kwargs)
        logger.info(f'Response sent: {response.status_code}')
        return response
    return wrapper