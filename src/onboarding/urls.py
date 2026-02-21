from django.urls import path

from . import views

app_name = "onboarding"

urlpatterns = [
    path("", views.HomeView.as_view(), name="home"),
    path("form/", views.OnboardingFormView.as_view(), name="form"),
    path("submissions/", views.SubmissionListView.as_view(), name="submissions"),
    path("pdf/<int:pk>/", views.PDFViewerView.as_view(), name="pdf_viewer"),
    path("pdf/<int:pk>/view/", views.pdf_view, name="pdf_view"),
    path("pdf/<int:pk>/download/", views.pdf_download, name="pdf_download"),
]
