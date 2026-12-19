from django.urls import path
from django.contrib.auth import views as auth_views

from . import views

urlpatterns = [
    # Main sahifa (127.0.0.1:8000/)
    path("", views.product_list, name="product_list"),
    path("home/", views.home_view, name="home"),

    # Mahsulotlar CRUD
    path("products/<int:pk>/", views.product_detail, name="product_detail"),
    path("products/create/", views.product_create, name="product_create"),
    path("products/<int:pk>/edit/", views.product_update, name="product_update"),
    path("products/<int:pk>/delete/", views.product_delete, name="product_delete"),

    # Autentifikatsiya
    path("register/", views.register_view, name="register"),
    path("dashboard/", views.dashboard_view, name="dashboard"),
    path("login/", auth_views.LoginView.as_view(), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
]
