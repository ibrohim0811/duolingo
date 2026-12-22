from django import forms
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

from .models import Users
from .validation import is_valid_uz_phone


class RegisterForm(forms.ModelForm):
    username = forms.CharField(
        label="Telefon raqam",
        widget=forms.TextInput(attrs={"placeholder": "+998901234567", "autocomplete": "tel"}),
    )
    first_name = forms.CharField(
        label="Ism",
        widget=forms.TextInput(attrs={"placeholder": "Ismingiz", "autocomplete": "given-name"}),
    )
    last_name = forms.CharField(
        label="Familiya",
        widget=forms.TextInput(attrs={"placeholder": "Familiyangiz", "autocomplete": "family-name"}),
    )
    password = forms.CharField(
        label="Parol",
        widget=forms.PasswordInput(attrs={"placeholder": "Kamida 8 ta belgi", "autocomplete": "new-password"}),
    )
    password_confirm = forms.CharField(
        label="Parolni tasdiqlang",
        widget=forms.PasswordInput(attrs={"placeholder": "Parolni qayta kiriting", "autocomplete": "new-password"}),
    )

    class Meta:
        model = Users
        fields = ["first_name", "last_name", "username", "password"]

    def clean_username(self):
        phone = (self.cleaned_data.get("username") or "").strip()
        if not is_valid_uz_phone(phone):
            raise ValidationError("Telefon raqam +998XXXXXXXXX formatida bo'lishi kerak.")
        return phone

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        password_confirm = cleaned_data.get("password_confirm")

        if password and password_confirm and password != password_confirm:
            self.add_error("password_confirm", "Parollar bir-biriga mos kelmadi.")

        if password:
            temp_user = Users(
                username=cleaned_data.get("username", ""),
                first_name=cleaned_data.get("first_name", ""),
                last_name=cleaned_data.get("last_name", ""),
            )
            try:
                validate_password(password, user=temp_user)
            except ValidationError as exc:
                self.add_error("password", exc)

        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
        return user


class ProfileUpdateForm(forms.ModelForm):
    first_name = forms.CharField(
        label="Ism",
        max_length=120,
        widget=forms.TextInput(attrs={"placeholder": "Ismingiz"}),
    )
    last_name = forms.CharField(
        label="Familiya",
        max_length=120,
        widget=forms.TextInput(attrs={"placeholder": "Familiyangiz"}),
    )
    email = forms.EmailField(
        label="Email manzil",
        required=False,
        widget=forms.EmailInput(attrs={"placeholder": "example@mail.uz"}),
    )

    class Meta:
        model = Users
        fields = ["first_name", "last_name", "email"]



class AddToCartForm(forms.Form):
    product_id = forms.IntegerField(widget=forms.HiddenInput())
    count = forms.IntegerField(
        min_value=1,
        max_value=99,
        initial=1,
        widget=forms.NumberInput(attrs={
            "class": "form-control w-20 text-center",
            "min": 1,
        }),
    )