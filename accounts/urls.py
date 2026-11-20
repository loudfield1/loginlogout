from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="accounts/login.html",
            redirect_authenticated_user=True,
        ),
        name="login",
    ),
    # LogoutView only accepts POST (Django 5+), so the navbar uses a form.
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("signed-out/", views.logged_out, name="logged_out"),
    path("register/", views.register, name="register"),
]
