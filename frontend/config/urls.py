from django.contrib import admin
from django.http import HttpRequest, HttpResponse
from django.urls import path


def home(request: HttpRequest) -> HttpResponse:
    """Temporary landing endpoint; the product UI begins in Phase 2."""
    return HttpResponse(
        "<main><h1>RAGUP</h1><p>Your knowledge. Your AI. Your answers.</p>"
        "<p>Project foundation is running. Django application features arrive in Phase 2.</p></main>"
    )


urlpatterns = [
    path("", home, name="home"),
    path("admin/", admin.site.urls),
]
