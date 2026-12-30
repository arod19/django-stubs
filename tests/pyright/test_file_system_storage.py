from .base import run_pyright


def test_file_system_storage_allows_overwriting() -> None:
    """Django 5.1 added allow_overwrite, replacing overrides of OS_OPEN_FLAGS."""
    results = run_pyright(
        """\
from django.core.files.storage import FileSystemStorage

FileSystemStorage(allow_overwrite=True)
FileSystemStorage("/media", "/media/", None, None, True)
"""
    )
    assert [r for r in results if r.type == "error"] == []
