from .base import run_pyright


def test_attachments_and_alternatives_are_named_tuples() -> None:
    results = run_pyright(
        """\
from django.core.mail import EmailAlternative, EmailAttachment, EmailMultiAlternatives
from typing_extensions import assert_type

message = EmailMultiAlternatives(
    "Report",
    "See the attached report.",
    attachments=[EmailAttachment("report.csv", "a,b", "text/csv"), ("notes.txt", "hi")],
    alternatives=[EmailAlternative("<p>See the attached report.</p>", "text/html"), ("<p>Hi</p>", "text/html")],
)
assert_type(message.alternatives[0], EmailAlternative)
assert_type(message.alternatives[0].mimetype, str)
message.alternatives[0].content
assert_type(message.body_contains("report"), bool)
"""
    )
    assert [r for r in results if r.type == "error"] == []
