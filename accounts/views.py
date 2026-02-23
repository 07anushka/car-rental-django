from django.shortcuts import render, redirect
from django.views.generic.edit import CreateView
from django.contrib.auth.views import LoginView
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages

from .models import User
from .forms import UserRegistrationForm


class UserRegistrationView(CreateView):
    model = User
    form_class = UserRegistrationForm
    template_name = "accounts/register.html"
    success_url = "/"


class UnifiedLoginView(LoginView):
    template_name = "accounts/login.html"

    def form_valid(self, form):
        user = form.get_user()
        login_type = self.request.POST.get("login_type")

        # ADMIN CHECK
        if login_type == "admin":
            if not user.is_staff:
                messages.error(self.request, "Admin access only.")
                return redirect("login")

        # USER CHECK
        if login_type == "user":
            if user.is_staff:
                messages.error(self.request, "Please use admin login.")
                return redirect("login")

        # ✉ SEND EMAIL AFTER LOGIN
        if user.email:
            send_mail(
                subject="Login Alert - CarRent",
                message=f"""
Hi {user.username},

You have successfully logged in to CarRent.

If this wasn't you, please change your password immediately.

Thank you,
CarRent Team
""",
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[user.email],
                fail_silently=True
            )

        return super().form_valid(form)

    def get_success_url(self):
        user = self.request.user
        if user.is_staff:
            return "/admin_page/cars/"
        return "/"
