from django.urls import path
from Registration.views import (
    UserRegistrationView,
    UserLoginView,
    UserProfileView,
    UserPasswordChangeView,
    SendPasswordResetEmailView,
    UserPasswordResetView,
)

urlpatterns = [
    path("register/", UserRegistrationView.as_view(), name="register"),
    path("login/", UserLoginView.as_view(), name="login"),
    path(
        "profile/", UserProfileView.as_view(), name="profile"
    ),  # Added profile endpoint
    path("changepassword/", UserPasswordChangeView.as_view(), name="changepassword"),
    path(
        "send-reset-password-email/",
        SendPasswordResetEmailView.as_view(),
        name="send-reset-password-email",
    ),
    path(
        "reset-password/<user_id>/<token>/",
        UserPasswordResetView.as_view(),
        name="reset-password",
    ),
]
