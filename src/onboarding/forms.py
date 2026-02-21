"""
Client onboarding form.
"""

from django import forms
from .models import OnboardingSubmission


class OnboardingForm(forms.ModelForm):
    """Main client onboarding form - fields map to PDF template placeholders."""

    class Meta:
        model = OnboardingSubmission
        fields = ["client_email"]

    company_name = forms.CharField(max_length=255, required=True)
    contact_name = forms.CharField(max_length=255, required=True)
    address = forms.CharField(widget=forms.Textarea, required=False)
    phone = forms.CharField(max_length=64, required=False)
    additional_info = forms.CharField(widget=forms.Textarea, required=False)

    def save(self, commit=True):
        instance = super().save(commit=False)
        instance.form_data = {
            "company_name": self.cleaned_data.get("company_name"),
            "contact_name": self.cleaned_data.get("contact_name"),
            "address": self.cleaned_data.get("address"),
            "phone": self.cleaned_data.get("phone"),
            "additional_info": self.cleaned_data.get("additional_info"),
        }
        if commit:
            instance.save()
        return instance
