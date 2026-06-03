from django.contrib import admin
from django.urls import path
from django.views.generic import RedirectView

from accounts.views import LoginView, RegisterView, logout_view
from courses.views import (
    AdminRequestStatusUpdateView,
    AdminRequestsView,
    ApplyBookingView,
    CabinetView,
    HomeView,
    ReviewCreateView,
)

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("register/", RegisterView.as_view(), name="register"),
    path("login/", LoginView.as_view(), name="login"),
    path("cabinet/", CabinetView.as_view(), name="cabinet"),
    path("apply/", ApplyBookingView.as_view(), name="apply_booking"),
    path("review/<int:request_pk>/", ReviewCreateView.as_view(), name="review_create"),
    path(
        "admin-panel/",
        RedirectView.as_view(pattern_name="admin_requests", permanent=False),
    ),
    path("admin-panel/requests/", AdminRequestsView.as_view(), name="admin_requests"),
    path(
        "admin-panel/requests/<int:pk>/status/",
        AdminRequestStatusUpdateView.as_view(),
        name="admin_request_status",
    ),
    path("logout/", logout_view, name="logout"),
    path("admin/", admin.site.urls),
]
