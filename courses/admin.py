from django.contrib import admin

from .models import BookingRequest, Review


@admin.register(BookingRequest)
class BookingRequestAdmin(admin.ModelAdmin):
    list_display = ("user", "room_type", "banquet_date", "status", "created_at")
    list_filter = ("status", "room_type")
    search_fields = ("user__username", "user__fio")


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("request", "created_at")
