from django.urls import path
from Registration.views import UserRegistrationView

urlpatterns = [
    path("register/", UserRegistrationView.as_view(), name="register"),
]
