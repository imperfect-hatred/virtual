from django import forms
from django.contrib.auth import authenticate
from django.core.exceptions import ValidationError
from .models import User


class RegistrationForm(forms.ModelForm):
    password1 = forms.CharField(
        label="Пароль",
        strip=False,
        widget=forms.PasswordInput(attrs={"class": "form-control"}),
    )
    password2 = forms.CharField(
        label="Повторите пароль",
        strip=False,
        widget=forms.PasswordInput(attrs={"class": "form-control"}),
    )

    class Meta:
        model = User
        fields = ["username", "fio", "phone", "email"]
        widgets = {
            "username": forms.TextInput(attrs={"class": "form-control"}),
            "fio": forms.TextInput(attrs={"class": "form-control"}),
            "phone": forms.TextInput(attrs={"class": "form-control"}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
        }

    def clean_username(self):
        username = (self.cleaned_data.get("username") or "").strip()
        if not username:
            raise ValidationError("Введите логин.")
        # RegexValidator в модели тоже есть, но в форме выводим человекочитаемое сообщение.
        if not User.login_validator.regex.match(username):
            raise ValidationError("Логин должен содержать латинские буквы и цифры, длиной минимум 6 символов.")
        if User.objects.filter(username=username).exists():
            raise ValidationError("Логин уже занят.")
        return username

    def clean(self):
        cleaned = super().clean()
        pw1 = cleaned.get("password1") or ""
        pw2 = cleaned.get("password2") or ""

        # Требование ТЗ: минимум 8 символов.
        if len(pw1) < 8:
            self.add_error("password1", "Пароль должен быть длиной минимум 8 символов.")

        if pw1 and pw2 and pw1 != pw2:
            raise ValidationError("Пароли не совпадают.")

        return cleaned

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password1"])
        if commit:
            user.save()
        return user


class LoginForm(forms.Form):
    username = forms.CharField(
        label="Логин",
        widget=forms.TextInput(attrs={"class": "form-control"}),
    )
    password = forms.CharField(
        label="Пароль",
        strip=False,
        widget=forms.PasswordInput(attrs={"class": "form-control"}),
    )

    def __init__(self, *args, **kwargs):
        self.user_cache = None
        super().__init__(*args, **kwargs)

    def clean(self):
        cleaned = super().clean()
        username = (cleaned.get("username") or "").strip()
        password = cleaned.get("password") or ""

        user = authenticate(username=username, password=password)
        if not user:
            raise ValidationError("Неверный логин или пароль.")

        self.user_cache = user
        return cleaned

    def get_user(self):
        return self.user_cache

