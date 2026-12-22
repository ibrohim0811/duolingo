from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Cart, Category, Product, ProductImage, Users


@admin.register(Users)
class CustomUserAdmin(UserAdmin):
    list_display = ("username", "first_name", "last_name", "email", "is_staff", "is_active")
    list_filter = ("is_staff", "is_superuser", "is_active")
    search_fields = ("username", "first_name", "last_name", "email")
    ordering = ("-date_joined",)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    search_fields = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 2
    fields = ("image", "alt_text", "is_main", "sort_order")


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "price", "stock", "is_active", "created_at")
    list_filter = ("is_active", "category", "created_at")
    search_fields = ("title", "category__name")
    list_editable = ("is_active", "price", "stock")
    inlines = [ProductImageInline]


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ("user", "product", "count")
    search_fields = ("user__username", "product__title")


@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ("product", "is_main", "sort_order")
    list_filter = ("is_main",)
    search_fields = ("product__title", "alt_text")
