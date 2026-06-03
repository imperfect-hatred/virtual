from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
from django.db import models


class User(AbstractUser):
    """
    Кастомный пользователь для требований ТЗ:
    - логин: латинские буквы/цифры, минимум 6 символов, уникален
    - пароль: минимум 8 символов (проверка в форме)
    """

    login_validator = RegexValidator(
        regex=r"^[A-Za-z0-9]{6,}$",
        message="Логин должен содержать только латинские буквы и цифры и быть не короче 6 символов.",
    )

    username = models.CharField(
        max_length=150,
        unique=True,
        validators=[login_validator],
        error_messages={"unique": "Пользователь с таким логином уже существует."},
    )

    fio = models.CharField(max_length=200)
    phone = models.CharField(max_length=20)
    email = models.EmailField(unique=True)

    REQUIRED_FIELDS = ["fio", "phone", "email"]

    def __str__(self) -> str:
        return self.username
