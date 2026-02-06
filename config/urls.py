from django.contrib import admin
from django.urls import path
from django.http import HttpResponse

from tech.api import api

def home(request):
    return HttpResponse("Home page")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", api.urls),
    path("", home),
]