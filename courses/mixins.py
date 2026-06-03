from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import redirect


class AdminOnlyMixin(LoginRequiredMixin, UserPassesTestMixin):
    """
    Ограничение админ-панели: только администратор (staff/superuser).
    """

    def test_func(self):
        user = self.request.user
        return bool(getattr(user, "is_staff", False) or getattr(user, "is_superuser", False))

    def handle_no_permission(self):
        if not self.request.user.is_authenticated:
            return super().handle_no_permission()
        messages.error(self.request, "У вас нет доступа к админ-панели.")
        return redirect("home")

