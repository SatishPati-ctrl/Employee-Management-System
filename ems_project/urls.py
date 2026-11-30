from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from employees import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("login/", auth_views.LoginView.as_view(template_name="registration/login.html"), name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("", views.dashboard, name="dashboard"),
    path("employees/", include("employees.urls")),
    path("api/", include("employees.api_urls")),
]
