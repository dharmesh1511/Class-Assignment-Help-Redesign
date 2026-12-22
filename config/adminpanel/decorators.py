from functools import wraps
from urllib.parse import urlencode

from django.contrib import messages
from django.shortcuts import redirect
from django.urls import reverse


def is_admin_staff(user):
    """Return True only for active staff or superuser accounts."""
    return bool(user and user.is_authenticated and user.is_active and (user.is_staff or user.is_superuser))


def staff_required(view_func):
    """Protect admin views so only authenticated staff/superusers may access them."""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if is_admin_staff(request.user):
            return view_func(request, *args, **kwargs)

        login_url = reverse('adminpanel:login')
        if request.user.is_authenticated:
            messages.error(
                request,
                'Access denied. Only authorized staff accounts can access the Admin Panel.',
            )
            return redirect(login_url)

        query = urlencode({'next': request.get_full_path()})
        return redirect(f'{login_url}?{query}')

    return wrapper
