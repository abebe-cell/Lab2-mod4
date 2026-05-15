from django_ratelimit.decorators import ratelimit
from django.http import JsonResponse
import logging

logger = logging.getLogger(__name__)

@ratelimit(key='ip', rate='5/m', block=True)
def login_view(request):

    logger.warning("Login endpoint accessed")

    return JsonResponse({
        "message": "Login successful"
    })