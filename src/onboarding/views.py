"""
Onboarding form view and PDF viewer.
"""

from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import FileResponse, Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.views.generic import FormView, TemplateView

from .forms import OnboardingForm
from .models import OnboardingSubmission
from .tasks import generate_pdf_task


class HomeView(LoginRequiredMixin, TemplateView):
    """Landing page after login."""

    template_name = "onboarding/home.html"


class OnboardingFormView(LoginRequiredMixin, FormView):
    """Client onboarding form submission."""

    template_name = "onboarding/form.html"
    form_class = OnboardingForm
    success_url = "/submissions/"

    def form_valid(self, form):
        obj = form.save(commit=False)
        obj.submitted_by = self.request.user
        obj.status = "submitted"
        obj.save()
        generate_pdf_task.delay(obj.pk)
        return redirect(self.success_url)


class SubmissionListView(LoginRequiredMixin, TemplateView):
    """List user's submissions."""

    template_name = "onboarding/submissions.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["submissions"] = OnboardingSubmission.objects.filter(
            submitted_by=self.request.user
        ).order_by("-created_at")[:50]
        return ctx


class PDFViewerView(LoginRequiredMixin, TemplateView):
    """PDF viewer page with iframe and download button."""

    template_name = "onboarding/pdf_viewer.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["submission"] = get_object_or_404(
            OnboardingSubmission,
            pk=self.kwargs["pk"],
            submitted_by=self.request.user,
        )
        return ctx


@login_required
def pdf_view(request, pk):
    """Serve PDF for viewing in iframe (inline)."""
    qs = OnboardingSubmission.objects.filter(pk=pk)
    if request.user.is_authenticated and not request.user.is_staff:
        qs = qs.filter(submitted_by=request.user)
    submission = get_object_or_404(qs)
    if not submission.pdf_path:
        raise Http404("PDF not yet generated")
    path = settings.PDF_STORAGE_ROOT / submission.pdf_path.lstrip("/")
    if not path.exists():
        raise Http404("PDF file not found")
    return FileResponse(open(path, "rb"), content_type="application/pdf", as_attachment=False)


@login_required
def pdf_download(request, pk):
    """Download PDF as attachment."""
    qs = OnboardingSubmission.objects.filter(pk=pk)
    if request.user.is_authenticated and not request.user.is_staff:
        qs = qs.filter(submitted_by=request.user)
    submission = get_object_or_404(qs)
    if not submission.pdf_path:
        raise Http404("PDF not yet generated")
    path = settings.PDF_STORAGE_ROOT / submission.pdf_path.lstrip("/")
    if not path.exists():
        raise Http404("PDF file not found")
    return FileResponse(
        open(path, "rb"),
        content_type="application/pdf",
        as_attachment=True,
        filename=f"onboarding-{pk}.pdf",
    )
