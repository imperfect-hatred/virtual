from django.conf import settings
from django.db import models


class BookingRequest(models.Model):
    class RoomType(models.TextChoices):
        HALL = "hall", "Зал"
        RESTAURANT = "restaurant", "Ресторан"
        SUMMER_VERANDA = "summer_veranda", "Летняя веранда"
        CLOSED_VERANDA = "closed_veranda", "Закрытая веранда"

    class PaymentMethod(models.TextChoices):
        CARD = "card", "Банковская карта"
        CASH = "cash", "Наличный расчёт"
        TRANSFER = "transfer", "Банковский перевод"

    class Status(models.TextChoices):
        NEW = "new", "Новая"
        ASSIGNED = "assigned", "Банкет назначен"
        COMPLETED = "completed", "Банкет завершен"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="booking_requests",
    )
    room_type = models.CharField(
        max_length=32,
        choices=RoomType.choices,
        verbose_name="Помещение",
    )
    banquet_date = models.DateField(verbose_name="Дата начала банкета")
    payment_method = models.CharField(
        max_length=32,
        choices=PaymentMethod.choices,
        verbose_name="Способ оплаты",
    )
    status = models.CharField(
        max_length=24,
        choices=Status.choices,
        default=Status.NEW,
        verbose_name="Статус",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Заявка на бронирование"
        verbose_name_plural = "Заявки на бронирование"
        db_table = "courses_courserequest"

    def __str__(self) -> str:
        return f"{self.user.username}: {self.get_status_display()} ({self.get_room_type_display()})"

    @property
    def reviewed_by_admin(self) -> bool:
        return self.status != self.Status.NEW


class Review(models.Model):
    request = models.OneToOneField(
        BookingRequest,
        on_delete=models.CASCADE,
        related_name="review",
    )
    text = models.TextField(max_length=1000)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"Отзыв: {self.request_id}"
