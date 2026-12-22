from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    # Asosiy katalog sahifasi
    path("", views.product_list, name="product_list"),
    path("home/", views.home_view, name="home"),

    # Mahsulot tafsilotlari (qo'shish/tahrirlash/o'chirish faqat admin paneldan)
    path("products/<int:pk>/", views.product_detail, name="product_detail"),

    # Profil va autentifikatsiya
    path("profile/", views.profile_view, name="profile"),
    path("profile/password/", views.SecurePasswordChangeView.as_view(), name="password_change"),
    path("dashboard/", views.dashboard_view, name="dashboard"),
    path("register/", views.register_view, name="register"),
    path("login/", views.SecureLoginView.as_view(), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
]
