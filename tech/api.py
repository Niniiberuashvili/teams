from django.conf import settings
from django.http import JsonResponse
from ninja import NinjaAPI
from ninja.errors import ValidationError

from tech.articles_api import router as article_router
from tech.math_api import router as math_router

api = NinjaAPI(
    docs_url="/docs" if settings.DEBUG else None
)

@api.exception_handler(ValidationError)
def validation_errors(request, exc: ValidationError):
    return JsonResponse(
        {"error": {"message": [e["msg"] for e in exc.errors]}},
        status=422
    )

api.add_router("/", article_router, tags=["Articles"])
api.add_router("/", math_router, tags=["Math"]) 
