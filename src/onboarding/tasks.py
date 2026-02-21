"""
Celery tasks for onboarding: PDF generation, Adobe Sign, etc.
"""

from pathlib import Path

from celery import shared_task
from django.conf import settings

from .models import OnboardingSubmission


@shared_task(bind=True)
def generate_pdf_task(self, submission_id: int):
    """
    Generate PDF from onboarding form data using WeasyPrint.
    Populates a template with form_data.
    """
    submission = OnboardingSubmission.objects.get(pk=submission_id)
    submission.status = "generating"
    submission.save(update_fields=["status"])

    try:
        from weasyprint import HTML
        from weasyprint.text.fonts import FontConfiguration

        font_config = FontConfiguration()
        html_content = _build_html(submission.form_data)
        html = HTML(string=html_content)
        storage_root = Path(settings.PDF_STORAGE_ROOT)
        storage_root.mkdir(parents=True, exist_ok=True)
        out_path = storage_root / f"onboarding-{submission_id}.pdf"
        html.write_pdf(out_path, font_config=font_config)

        relative_path = str(out_path.relative_to(storage_root))
        submission.pdf_path = relative_path
        submission.status = "sent"  # Will transition to "sent" when Adobe Sign is integrated
        submission.save(update_fields=["pdf_path", "status"])
        return {"status": "ok", "path": relative_path}
    except Exception as exc:
        submission.status = "failed"
        submission.save(update_fields=["status"])
        raise self.retry(exc=exc, countdown=60, max_retries=3)


def _build_html(form_data: dict) -> str:
    """Build HTML for PDF from form data."""
    return f"""
    <!DOCTYPE html>
    <html>
    <head><meta charset="utf-8"><title>Client Onboarding</title></head>
    <body style="font-family: sans-serif; margin: 2em;">
        <h1>Client Onboarding Form</h1>
        <p><strong>Company:</strong> {form_data.get('company_name', '')}</p>
        <p><strong>Contact:</strong> {form_data.get('contact_name', '')}</p>
        <p><strong>Address:</strong> {form_data.get('address', '')}</p>
        <p><strong>Phone:</strong> {form_data.get('phone', '')}</p>
        <p><strong>Additional Info:</strong> {form_data.get('additional_info', '')}</p>
    </body>
    </html>
    """
