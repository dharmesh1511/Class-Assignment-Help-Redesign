from django.shortcuts import render


SAMPLE_CUSTOMER = {
    'full_name': 'Alex Johnson',
    'initials': 'AJ',
    'email': 'alex.johnson@university.edu',
    'phone': '+1 (555) 234-5678',
    'student_id': 'STU-2026-0418',
    'university': 'State University of Technology',
    'program': 'B.Sc. Computer Science',
    'academic_level': 'Undergraduate',
    'member_since': 'January 2026',
    'bio': 'Final-year Computer Science student focusing on algorithms, database systems, and applied machine learning.',
}

RECENT_ORDERS = [
    {
        'id': 'ORD-101',
        'title': 'Machine Learning Literature Review',
        'subject': 'Computer Science',
        'deadline': 'Jan 05, 2027',
        'status': 'In Progress',
        'status_key': 'in-progress',
        'pages': 10,
    },
    {
        'id': 'ORD-102',
        'title': 'Macroeconomic Policy Impact Essay',
        'subject': 'Economics',
        'deadline': 'Jan 08, 2027',
        'status': 'Pending Review',
        'status_key': 'pending',
        'pages': 6,
    },
    {
        'id': 'ORD-103',
        'title': 'Database Normalization Case Study',
        'subject': 'Information Systems',
        'deadline': 'Dec 28, 2026',
        'status': 'Completed',
        'status_key': 'completed',
        'pages': 8,
    },
    {
        'id': 'ORD-104',
        'title': 'Renewable Energy Grid Analysis',
        'subject': 'Environmental Engineering',
        'deadline': 'Jan 12, 2027',
        'status': 'Revision',
        'status_key': 'revision',
        'pages': 12,
    },
]

DASHBOARD_STATS = [
    {'label': 'Total Orders', 'value': 12, 'hint': '+2 this month', 'icon': 'bi-folder2-open', 'tone': 'primary'},
    {'label': 'In Progress', 'value': 3, 'hint': 'Active assignments', 'icon': 'bi-hourglass-split', 'tone': 'info'},
    {'label': 'Completed', 'value': 8, 'hint': 'Ready for download', 'icon': 'bi-check2-circle', 'tone': 'success'},
    {'label': 'Pending Review', 'value': 1, 'hint': 'Awaiting confirmation', 'icon': 'bi-clock-history', 'tone': 'warning'},
]

UPCOMING_DEADLINES = [
    {'order_id': 'ORD-103', 'title': 'Database Normalization Case Study', 'date': 'Dec 28, 2026', 'tag': 'Completed', 'tone': 'success'},
    {'order_id': 'ORD-101', 'title': 'Machine Learning Literature Review', 'date': 'Jan 05, 2027', 'tag': 'Due in 14 days', 'tone': 'primary'},
    {'order_id': 'ORD-102', 'title': 'Macroeconomic Policy Impact Essay', 'date': 'Jan 08, 2027', 'tag': 'Due in 17 days', 'tone': 'warning'},
]


def dashboard(request):
    context = {
        'customer': SAMPLE_CUSTOMER,
        'stats': DASHBOARD_STATS,
        'recent_orders': RECENT_ORDERS,
        'upcoming_deadlines': UPCOMING_DEADLINES,
    }
    return render(request, 'customer/dashboard.html', context)


def profile(request):
    preview_notice = None
    if request.method == 'POST':
        preview_notice = 'Profile updates are disabled in this Week 1 UI preview. No database changes were made.'
    context = {
        'customer': SAMPLE_CUSTOMER,
        'preview_notice': preview_notice,
    }
    return render(request, 'customer/profile.html', context)


def login_view(request):
    preview_notice = None
    if request.method == 'POST':
        preview_notice = 'Sign-in functionality will be connected in an upcoming milestone. Use the Dashboard link to explore the Week 1 preview.'
    return render(request, 'customer/login.html', {'preview_notice': preview_notice})


def register_view(request):
    preview_notice = None
    if request.method == 'POST':
        preview_notice = 'Account registration will be connected in an upcoming milestone. No account was created.'
    return render(request, 'customer/register.html', {'preview_notice': preview_notice})
