from django import forms
from django.contrib.auth.hashers import make_password, check_password
from django.core.exceptions import ValidationError
from .models import Users

from .validation import is_valid_uz_phone


# 1. RO'YXATDAN O'TISH FORMASI (make_password)
class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput, label="Parol")
    username = forms.CharField(label="Telefon raqam")

    class Meta:
        model = Users
        fields = ["first_name", "last_name", "username", "password"]

    def clean(self):
        cleaned_data = super().clean()
        phone = cleaned_data.get("username")

        if phone and not is_valid_uz_phone(phone):
            self.add_error("username", "Telefon raqam formati xato")

        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        raw_password = self.cleaned_data.get("password")
        if raw_password:
            user.password = make_password(raw_password)
        if commit:
            user.save()
        return user


class LoginForm(forms.Form):
    phone_number = forms.CharField(max_length=20, label="Telefon raqam")
    password = forms.CharField(widget=forms.PasswordInput, label="Parol")

    def clean(self):
        cleaned_data = super().clean()
        phone_number = cleaned_data.get("phone_number")
        password = cleaned_data.get("password")

        if phone_number and password:
            try:
                user = Users.objects.get(phone_number=phone_number)
            except Users.DoesNotExist:
                raise ValidationError("Telefon raqam yoki parol noto‘g‘ri!")

            # Bazadagi xeshlangan parolni check_password bilan tekshiramiz
            if not check_password(password, user.password):
                raise ValidationError("Telefon raqam yoki parol noto‘g‘ri!")


            cleaned_data["user"] = user

        return cleaned_data



from django import forms
from django.forms import inlineformset_factory

from .models import Category, Product, ProductImage


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ["name", "slug"]


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ["category", "title", "price", "is_active"]


class ProductImageForm(forms.ModelForm):
    class Meta:
        model = ProductImage
        fields = ["image", "alt_text", "is_main", "sort_order"]


# Product -> ProductImage (ForeignKey) uchun inline formset
ProductImageFormSet = inlineformset_factory(
    parent_model=Product,
    model=ProductImage,
    form=ProductImageForm,
    extra=2,          # boshlang'ich bo'sh rasm formalari soni
    can_delete=True,  # mavjud rasmni o'chirish checkbox'i
)