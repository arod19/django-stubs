from .base import run_pyright


def test_login_required_middleware() -> None:
    """The docs describe subclassing it to change where users are redirected."""
    results = run_pyright(
        """\
from collections.abc import Callable
from typing import Any

from django.contrib.auth.middleware import LoginRequiredMiddleware
from django.http import HttpRequest, HttpResponse, HttpResponseBase

class ApiLoginRequiredMiddleware(LoginRequiredMiddleware):
    redirect_field_name = "return_to"

    def get_login_url(self, view_func: Callable[..., Any]) -> str:
        return "/api/login/"

    def handle_no_permission(self, request: HttpRequest, view_func: Callable[..., Any]) -> HttpResponseBase:
        if request.path.startswith("/api/"):
            return HttpResponse(status=401)
        return super().handle_no_permission(request, view_func)
"""
    )
    assert [r for r in results if r.type == "error"] == []
