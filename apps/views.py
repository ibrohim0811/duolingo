from decimal import Decimal
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required
from django.core.cache import cache
from django.db.models import Prefetch, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy

from .forms import ProfileUpdateForm, RegisterForm, AddToCartForm
from .models import Category, Product, ProductImage, Cart

LOGIN_MAX_ATTEMPTS = 5
LOGIN_LOCKOUT_SECONDS = 300


def _get_client_ip(request) -> str:
    x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
    if x_forwarded_for:
        return x_forwarded_for.split(",")[0].strip()
    return request.META.get("REMOTE_ADDR", "unknown")


def _login_cache_key(request, username: str) -> str:
    ip = _get_client_ip(request)
    safe_user = (username or "").strip().lower()
    return f"login_attempts:{ip}:{safe_user}"


class SecureLoginView(auth_views.LoginView):
    template_name = "registration/login.html"
    redirect_authenticated_user = True

    def post(self, request, *args, **kwargs):
        username = request.POST.get("username", "")
        key = _login_cache_key(request, username)
        attempts = cache.get(key, 0)

        if attempts >= LOGIN_MAX_ATTEMPTS:
            form = self.get_form()
            form.add_error(
                None,
                "Juda ko'p muvaffaqiyatsiz urinish. Iltimos, 5 daqiqadan so'ng qayta urinib ko'ring.",
            )
            return self.form_invalid(form)

        return super().post(request, *args, **kwargs)

    def form_valid(self, form):
        key = _login_cache_key(self.request, form.cleaned_data.get("username", ""))
        cache.delete(key)
        messages.success(self.request, "Tizimga muvaffaqiyatli kirdingiz!")
        return super().form_valid(form)

    def form_invalid(self, form):
        username = self.request.POST.get("username", "")
        key = _login_cache_key(self.request, username)
        attempts = cache.get(key, 0)
        if attempts < LOGIN_MAX_ATTEMPTS:
            cache.set(key, attempts + 1, LOGIN_LOCKOUT_SECONDS)
        return super().form_invalid(form)


class SecurePasswordChangeView(auth_views.PasswordChangeView):
    template_name = "registration/password_change.html"
    success_url = reverse_lazy("profile")

    def form_valid(self, form):
        messages.success(self.request, "Parolingiz muvaffaqiyatli yangilandi!")
        return super().form_valid(form)


def home_view(request):
    return render(request, "home.html")


def register_view(request):
    if request.user.is_authenticated:
        return redirect("profile")

    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Muvaffaqiyatli ro'yxatdan o'tdingiz!")
            return redirect("profile")
    else:
        form = RegisterForm()

    return render(request, "register.html", {"form": form})


@login_required
def profile_view(request):
    if request.method == "POST":
        form = ProfileUpdateForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Profil ma'lumotlaringiz yangilandi.")
            return redirect("profile")
    else:
        form = ProfileUpdateForm(instance=request.user)

    return render(request, "profile.html", {"form": form})


@login_required
def dashboard_view(request):
    return redirect("profile")


def product_list(request):
    category_slug = (request.GET.get("category") or "").strip()
    search_query = (request.GET.get("q") or "").strip()

    products = (
        Product.objects.filter(is_active=True)
        .select_related("category")
        .prefetch_related(
            Prefetch(
                "images",
                queryset=ProductImage.objects.order_by("-is_main", "sort_order", "id"),
            )
        )
    )

    if category_slug:
        products = products.filter(category__slug=category_slug)

    if search_query:
        products = products.filter(
            Q(title__icontains=search_query) | Q(category__name__icontains=search_query)
        )

    categories = Category.objects.all()
    return render(
        request,
        "shop/product_list.html",
        {
            "products": products,
            "categories": categories,
            "active_category": category_slug,
            "search_query": search_query,
        },
    )


def product_detail(request, pk: int):
    queryset = Product.objects.select_related("category").prefetch_related(
        Prefetch(
            "images",
            queryset=ProductImage.objects.order_by("-is_main", "sort_order", "id"),
        )
    )
    if not request.user.is_staff:
        queryset = queryset.filter(is_active=True)

    product = get_object_or_404(queryset, pk=pk)
    monthly_installment = (product.price / Decimal("12")).quantize(Decimal("1"))
    return render(
        request,
        "shop/product_detail.html",
        {
            "product": product,
            "monthly_installment": monthly_installment,
        },
    )


from django.contrib.auth.decorators import login_required

@login_required
def add_to_cart(request):
    if request.method == "POST":
        form = AddToCartForm(request.POST)
        if form.is_valid():
            product = get_object_or_404(Product, id=form.cleaned_data["product_id"])
            count = form.cleaned_data["count"]

            # Mahsulot omborda yetarlimi (agar Product da stock bo'lsa)
            if hasattr(product, "stock") and count > product.stock:
                # messages.error(...)
                return redirect(request.META.get("HTTP_REFERER", "/"))

            cart_item, created = Cart.objects.get_or_create(
                user=request.user,
                product=product,
                defaults={"count": count},
            )
            if not created:
                cart_item.count += count
                cart_item.save()

    return redirect("cart_detail")