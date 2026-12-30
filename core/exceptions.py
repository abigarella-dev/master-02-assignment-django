from django.db import OperationalError
from rest_framework import status
from rest_framework.exceptions import APIException
from rest_framework.response import Response
from rest_framework.views import exception_handler

class Conflict(APIException):
    status_code = status.HTTP_409_CONFLICT
    default_detail = "Resource already exists"

def api_exception_handler(exc, context):
    # If MySQL us unavailable, return a 503 error 
    if isinstance(exc, OperationalError):
        return Response(
            {"detail": "Database unavailable"},
            status = status.HTTP_503_SERVICE_UNAVAILABLE,
        )
    return exception_handler(exc, context)
    