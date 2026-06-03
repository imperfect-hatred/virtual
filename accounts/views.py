from django.contrib import messages
from django.contrib.auth import login as django_login
from django.urls import reverse_lazy
from django.views.generic import CreateView, FormView
from django.contrib.auth import logout
from django.shortcuts import redirect
from .forms import LoginForm, RegistrationForm
from .models import User


class RegisterView(CreateView):
    model = User
    form_class = RegistrationForm
    template_name = "accounts/register.html"
    success_url = reverse_lazy("login")

    def form_valid(self, form):
        messages.success(self.request, "Регистрация прошла успешно. Теперь войдите в систему.")
        return super().form_valid(form)


class LoginView(FormView):
    template_name = "accounts/login.html"
    form_class = LoginForm
    success_url = reverse_lazy("cabinet")

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return self.redirect_to_success()
        return super().dispatch(request, *args, **kwargs)

    def redirect_to_success(self):
        from django.shortcuts import redirect

        return redirect(self.get_success_url())

    def get_success_url(self):
        if getattr(self.request.user, "is_staff", False) or getattr(self.request.user, "is_superuser", False):
            return str(reverse_lazy("admin_requests"))
        return str(reverse_lazy("cabinet"))

    def form_valid(self, form):
        django_login(self.request, form.get_user())
        messages.success(self.request, "Вы успешно вошли в систему.")
        return self.redirect_to_success()

    def form_invalid(self, form):
        # Требование ТЗ: информативные уведомления при неверных попытках.
        messages.error(self.request, "Неверный логин или пароль. Проверьте данные и попробуйте снова.")
        return super().form_invalid(form)

def logout_view(request):
    logout(request)
    return redirect('login')
