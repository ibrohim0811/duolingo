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


from django.db import transaction
from django.db.models import Prefetch
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ProductForm, ProductImageFormSet
from .models import Category, Product, ProductImage


def product_list(request):
    category_slug = request.GET.get("category")

    products = (
        Product.objects.filter(is_active=True)
        .select_related("category")
        .prefetch_related(
            Prefetch(
                "images",
                queryset=ProductImage.objects.order_by("sort_order", "id"),
            )
        )
    )

    if category_slug:
        products = products.filter(category__slug=category_slug)

    categories = Category.objects.all()
    return render(
        request,
        "shop/product_list.html",
        {
            "products": products,
            "categories": categories,
            "active_category": category_slug,
        },
    )


def product_detail(request, pk: int):
    product = get_object_or_404(
        Product.objects.select_related("category").prefetch_related("images"),
        pk=pk,
    )
    return render(request, "shop/product_detail.html", {"product": product})


@transaction.atomic
def product_create(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        formset = ProductImageFormSet(request.POST, request.FILES)

        if form.is_valid() and formset.is_valid():
            product = form.save()
            formset.instance = product
            formset.save()
            return redirect("product_detail", pk=product.pk)
    else:
        form = ProductForm()
        formset = ProductImageFormSet()

    return render(
        request,
        "shop/product_form.html",
        {
            "form": form,
            "formset": formset,
            "page_title": "Yangi mahsulot qo‘shish",
        },
    )


@transaction.atomic
def product_update(request, pk: int):
    product = get_object_or_404(Product, pk=pk)

    if request.method == "POST":
        form = ProductForm(request.POST, instance=product)
        formset = ProductImageFormSet(request.POST, request.FILES, instance=product)

        if form.is_valid() and formset.is_valid():
            form.save()
            formset.save()
            return redirect("product_detail", pk=product.pk)
    else:
        form = ProductForm(instance=product)
        formset = ProductImageFormSet(instance=product)

    return render(
        request,
        "shop/product_form.html",
        {
            "form": form,
            "formset": formset,
            "page_title": f"Tahrirlash: {product.title}",
        },
    )


def product_delete(request, pk: int):
    product = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        product.delete()
        return redirect("product_list")
    return render(request, "shop/product_confirm_delete.html", {"product": product})

