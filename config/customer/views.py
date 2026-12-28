from django.shortcuts import render


EMPTY_CUSTOMER = {
    'full_name': '',
    'initials': 'ST',
    'email': '',
    'phone': '',
    'student_id': '',
    'university': '',
    'program': '',
    'academic_level': 'Undergraduate',
    'member_since': '',
    'bio': '',
}

RECENT_ORDERS = []

DASHBOARD_STATS = [
    {'label': 'Total Orders', 'value': 0, 'hint': 'No orders yet', 'icon': 'bi-folder2-open', 'tone': 'primary'},
    {'label': 'In Progress', 'value': 0, 'hint': 'Active assignments', 'icon': 'bi-hourglass-split', 'tone': 'info'},
    {'label': 'Completed', 'value': 0, 'hint': 'Ready for download', 'icon': 'bi-check2-circle', 'tone': 'success'},
    {'label': 'Pending Review', 'value': 0, 'hint': 'Awaiting confirmation', 'icon': 'bi-clock-history', 'tone': 'warning'},
]

UPCOMING_DEADLINES = []


def dashboard(request):
    context = {
        'customer': EMPTY_CUSTOMER,
        'stats': DASHBOARD_STATS,
        'recent_orders': RECENT_ORDERS,
        'upcoming_deadlines': UPCOMING_DEADLINES,
    }
    return render(request, 'customer/dashboard.html', context)


def profile(request):
    preview_notice = None
    if request.method == 'POST':
        preview_notice = 'Profile updates will be enabled once database models are connected. No changes were made.'
    context = {
        'customer': EMPTY_CUSTOMER,
        'preview_notice': preview_notice,
    }
    return render(request, 'customer/profile.html', context)


def login_view(request):
    preview_notice = None
    if request.method == 'POST':
        preview_notice = 'Sign-in functionality will be connected in an upcoming milestone.'
    return render(request, 'customer/login.html', {'preview_notice': preview_notice})


def register_view(request):
    preview_notice = None
    if request.method == 'POST':
        preview_notice = 'Account registration will be connected in an upcoming milestone. No account was created.'
    return render(request, 'customer/register.html', {'preview_notice': preview_notice})
