from django.urls import path
from . import views  # Import the views

urlpatterns = [
    path("", views.home, name="home"),  # Home page
    path(
        "secure/", views.secure, name="secure"
    ),  # Secure page (only for logged-in users)
    path("register/", views.register, name="register"),  # Registration page
    path("login/", views.login, name="login"),  # Login page
    path("logout/", views.logout_request, name="logout"),  # Logout
]
