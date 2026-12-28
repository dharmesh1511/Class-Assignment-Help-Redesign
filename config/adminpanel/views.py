from django.contrib import messages
from django.contrib.auth import authenticate, get_user_model, login, logout
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from contact.views import MESSAGES, compute_message_counts
from orders.views import ORDERS
from payments.views import PAYMENTS, compute_payment_summary

from .decorators import is_admin_staff, staff_required

User = get_user_model()


CUSTOMERS = []


def _authenticate_by_username_or_email(request, identifier, password):
    """Authenticate using Django's built-in backend via username or email."""
    user = authenticate(request, username=identifier, password=password)
    if user is not None:
        return user

    candidates = User.objects.filter(email__iexact=identifier)
    for candidate in candidates:
        matched = authenticate(request, username=candidate.username, password=password)
        if matched is not None:
            return matched
    return None


def admin_login(request):
    next_url = request.POST.get('next') or request.GET.get('next') or ''
    if next_url and not url_has_allowed_host_and_scheme(
        next_url,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        next_url = ''

    if request.method == 'GET' and is_admin_staff(request.user):
        return redirect(next_url or reverse('adminpanel:dashboard'))

    errors = []
    field_errors = {}
    identifier = ''
    remember_me = False

    if request.method == 'POST':
        identifier = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        remember_me = request.POST.get('remember_me') == 'on'

        if not identifier:
            field_errors['username'] = 'Please enter your username or email address.'
        if not password:
            field_errors['password'] = 'Please enter your password.'

        if not field_errors:
            user = _authenticate_by_username_or_email(request, identifier, password)
            if user is None:
                errors.append('Invalid username/email or password. Please try again.')
            elif not (user.is_staff or user.is_superuser):
                errors.append(
                    'Access denied. Only authorized staff accounts can access the Admin Panel.'
                )
            else:
                login(request, user)
                if remember_me:
                    # Keep session active for 14 days
                    request.session.set_expiry(60 * 60 * 24 * 14)
                else:
                    # Expire session when the browser closes
                    request.session.set_expiry(0)
                return redirect(next_url or reverse('adminpanel:dashboard'))

    context = {
        'errors': errors,
        'field_errors': field_errors,
        'username_value': identifier,
        'remember_me': remember_me,
        'next': next_url,
    }
    return render(request, 'adminpanel/login.html', context)


@require_POST
def admin_logout(request):
    logout(request)
    messages.success(request, 'You have been logged out securely.')
    return redirect('adminpanel:login')


@staff_required
def dashboard(request):
    payment_summary = compute_payment_summary()
    message_counts = compute_message_counts()

    stats = [
        {
            'label': 'Total Customers',
            'value': len(CUSTOMERS),
            'hint': f"{sum(1 for c in CUSTOMERS if c['status_key'] == 'active')} active accounts",
            'icon': 'bi-people',
            'tone': 'primary',
        },
        {
            'label': 'Total Orders',
            'value': len(ORDERS),
            'hint': f"{sum(1 for o in ORDERS if o['status_key'] == 'in-progress')} in progress",
            'icon': 'bi-journal-text',
            'tone': 'info',
        },
        {
            'label': 'Collected Payments',
            'value': payment_summary['paid_total'],
            'hint': f"{payment_summary['counts']['paid']} paid transactions",
            'icon': 'bi-credit-card-2-front',
            'tone': 'success',
        },
        {
            'label': 'Unread Messages',
            'value': message_counts['new'],
            'hint': f"{message_counts['all']} total inquiries",
            'icon': 'bi-chat-left-dots',
            'tone': 'warning',
        },
    ]

    context = {
        'stats': stats,
        'recent_orders': ORDERS[:5],
        'customers': CUSTOMERS[:4],
        'payment_summary': payment_summary,
        'recent_messages': MESSAGES[:3],
    }
    return render(request, 'adminpanel/dashboard.html', context)


@staff_required
def manage_customers(request):
    counts = {
        'all': len(CUSTOMERS),
        'active': sum(1 for c in CUSTOMERS if c['status_key'] == 'active'),
        'inactive': sum(1 for c in CUSTOMERS if c['status_key'] == 'inactive'),
    }
    context = {
        'customers': CUSTOMERS,
        'counts': counts,
    }
    return render(request, 'adminpanel/customers.html', context)


@staff_required
def manage_orders(request):
    counts = {
        'all': len(ORDERS),
        'in_progress': sum(1 for o in ORDERS if o['status_key'] == 'in-progress'),
        'pending': sum(1 for o in ORDERS if o['status_key'] == 'pending'),
        'revision': sum(1 for o in ORDERS if o['status_key'] == 'revision'),
        'completed': sum(1 for o in ORDERS if o['status_key'] == 'completed'),
    }
    context = {
        'orders': ORDERS,
        'counts': counts,
    }
    return render(request, 'adminpanel/orders.html', context)


@staff_required
def manage_payments(request):
    context = {
        'payments': PAYMENTS,
        'summary': compute_payment_summary(),
    }
    return render(request, 'adminpanel/payments.html', context)


@staff_required
def manage_messages(request):
    context = {
        'messages': MESSAGES,
        'counts': compute_message_counts(),
    }
    return render(request, 'adminpanel/messages.html', context)
