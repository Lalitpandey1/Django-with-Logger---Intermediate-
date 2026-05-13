import time
import uuid
import logging

logger = logging.getLogger(__name__)


class RequestLoggingMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        start_time = time.time()

        request_id = str(uuid.uuid4())
        request.request_id = request_id

        logger.info(
            f"[ID: {request_id}] Request Started | Method: {request.method} | Path: {request.path}"
        )

        try:
            response = self.get_response(request)

        except Exception:
            duration = time.time() - start_time
            logger.exception(
                f"[ID: {request_id}] Request Failed | Time: {duration:.3f}s"
            )
            raise

        duration = time.time() - start_time

        logger.info(
            f"[ID: {request_id}] Request Completed | Status: {response.status_code} | Time: {duration:.3f}s"
        )

        return response
