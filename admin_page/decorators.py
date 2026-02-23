from django.shortcuts import redirect
from django.conf import settings
from functools import wraps


def admin_required(view_func):
    """
    Allow only staff users.
    Redirect to login if not authenticated or not staff.
    """

    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):

        # Not logged in
        if not request.user.is_authenticated:
            return redirect(settings.LOGIN_URL)

        # Not staff
        if not request.user.is_staff:
            return redirect(settings.LOGIN_URL)

        return view_func(request, *args, **kwargs)

    return _wrapped_view
