from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import RegisterForm, LoginForm


from .forms import RegisterForm


def home_view(request):
    return render(request, "home.html")


def register_view(request):
    # Allaqachon kirgan bo'lsa, ro'yxatdan o'tish sahifasi kerak emas
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()          # parol avtomatik hash bo'ladi
            login(request, user)        # ro'yxatdan o'tgach darhol kiritib qo'yamiz
            messages.success(request, "Muvaffaqiyatli ro'yxatdan o'tdingiz!")
            return redirect("dashboard")
    else:
        form = RegisterForm()

    return render(request, "register.html", {"form": form})



def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = RegisterForm()
    return render(request, "register.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            user = form.cleaned_data["user"]
            login(request, user)  # Django autentifikatsiya sessiyasiga kiritadi
            return redirect("home")
    else:
        form = LoginForm()
    return render(request, "login.html", {"form": form})


@login_required
def dashboard_view(request):
    return render(request, "dashboard.html")

