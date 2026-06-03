from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, TemplateView, UpdateView

from .forms import AdminStatusForm, BookingRequestForm, ReviewForm
from .mixins import AdminOnlyMixin
from .models import BookingRequest, Review


class HomeView(TemplateView):
    template_name = "home.html"


class CabinetView(LoginRequiredMixin, TemplateView):
    template_name = "courses/cabinet.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["requests"] = (
            BookingRequest.objects.filter(user=self.request.user)
            .select_related("user")
            .prefetch_related("review")
            .order_by("-created_at")
        )
        return context


class ApplyBookingView(LoginRequiredMixin, CreateView):
    model = BookingRequest
    form_class = BookingRequestForm
    template_name = "courses/apply.html"
    success_url = reverse_lazy("cabinet")

    def form_valid(self, form):
        obj = form.save(commit=False)
        obj.user = self.request.user
        obj.status = BookingRequest.Status.NEW
        obj.save()
        messages.success(self.request, "Заявка отправлена администратору на согласование.")
        self.object = obj
        return redirect(self.get_success_url())


class ReviewCreateView(LoginRequiredMixin, CreateView):
    model = Review
    form_class = ReviewForm
    template_name = "courses/review.html"
    success_url = reverse_lazy("cabinet")

    def dispatch(self, request, *args, **kwargs):
        self.booking_request = get_object_or_404(BookingRequest, pk=kwargs["request_pk"])
        if self.booking_request.user_id != request.user.id:
            messages.error(request, "Нет доступа к этой заявке.")
            return redirect("cabinet")

        if not self.booking_request.reviewed_by_admin:
            messages.error(
                request,
                "Отзыв можно оставить только после проверки заявки администратором.",
            )
            return redirect("cabinet")

        if hasattr(self.booking_request, "review"):
            messages.info(request, "Отзыв по этой заявке уже оставлен.")
            return redirect("cabinet")

        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        review = form.save(commit=False)
        review.request = self.booking_request
        review.save()
        messages.success(self.request, "Спасибо! Ваш отзыв сохранён.")
        return redirect(self.success_url)


class AdminRequestsView(AdminOnlyMixin, ListView):
    model = BookingRequest
    template_name = "courses/admin_dashboard.html"
    context_object_name = "requests"
    paginate_by = 8

    def get_queryset(self):
        qs = BookingRequest.objects.select_related("user").all()

        status = self.request.GET.get("status", "").strip()
        room_type = self.request.GET.get("room_type", "").strip()
        q = self.request.GET.get("q", "").strip()
        sort = self.request.GET.get("sort", "-created_at").strip()

        allowed_statuses = {value for value, _label in BookingRequest.Status.choices}
        if status and status in allowed_statuses:
            qs = qs.filter(status=status)

        allowed_rooms = {value for value, _label in BookingRequest.RoomType.choices}
        if room_type and room_type in allowed_rooms:
            qs = qs.filter(room_type=room_type)

        if q:
            qs = qs.filter(
                Q(user__username__icontains=q) | Q(user__fio__icontains=q)
            )

        allowed_sorts = {
            "created_at",
            "-created_at",
            "banquet_date",
            "-banquet_date",
            "status",
            "-status",
        }
        if sort in allowed_sorts:
            qs = qs.order_by(sort)
        else:
            qs = qs.order_by("-created_at")

        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["status_choices"] = BookingRequest.Status.choices
        context["room_type_choices"] = BookingRequest.RoomType.choices
        return context


class AdminRequestStatusUpdateView(AdminOnlyMixin, UpdateView):
    model = BookingRequest
    form_class = AdminStatusForm
    template_name = "courses/admin_status_update.html"
    success_url = reverse_lazy("admin_requests")

    def form_valid(self, form):
        messages.success(self.request, "Статус заявки обновлён.")
        return super().form_valid(form)
