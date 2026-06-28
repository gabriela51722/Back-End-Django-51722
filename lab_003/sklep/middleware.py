import time
import logging

logger = logging.getLogger(__name__)


class TimingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.time()

        response = self.get_response(request)

        duration = time.time() - start_time

        logger.info(
            f"Metoda: {request.method} Ścieżka: {request.path} -> Status: {response.status_code} Czas: ({duration:.3f}s)")
        response['X-Request-Time'] = str(duration)

        return response