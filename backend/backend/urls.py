from django.contrib import admin
from django.urls import path, include
from account.views import *
from django.http import HttpResponse
from django.urls import path

def healthz(request):
    return HttpResponse("ok", status=200)


urlpatterns = [
    path('admin/', admin.site.urls),
    path("healthz", healthz),

    path("programs/", include("program.urls")),
    path("account/", include("account.urls")),
    path("discussion/", include("discussionBoard.urls")),
]
