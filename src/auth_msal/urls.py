from django.urls import path
from . import views

urlpatterns = [
    path("login/", views.MSALLoginView.as_view(), name="msal_login"),
    path("callback/", views.MSALCallbackView.as_view(), name="msal_callback"),
    path("logout/", views.MSALLogoutView.as_view(), name="msal_logout"),
]
