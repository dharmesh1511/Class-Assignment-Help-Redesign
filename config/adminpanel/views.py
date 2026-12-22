from django.shortcuts import render

from contact.views import SAMPLE_MESSAGES, compute_message_counts
from orders.views import SAMPLE_ORDERS
from payments.views import SAMPLE_PAYMENTS, compute_payment_summary


SAMPLE_CUSTOMERS = [
    {
        'id': 'STU-2026-0418',
        'name': 'Alex Johnson',
        'initials': 'AJ',
        'email': 'alex.johnson@university.edu',
        'level': 'Undergraduate',
        'university': 'State University of Technology',
        'orders_count': 4,
        'joined': 'Jan 12, 2026',
        'status': 'Active',
        'status_key': 'active',
    },
    {
        'id': 'STU-2026-0392',
        'name': 'Maya Lin',
        'initials': 'ML',
        'email': 'maya.lin@statecollege.edu',
        'level': 'Undergraduate',
        'university': 'State College of Arts & Economics',
        'orders_count': 3,
        'joined': 'Feb 04, 2026',
        'status': 'Active',
        'status_key': 'active',
    },
    {
        'id': 'STU-2026-0311',
        'name': 'Ethan Brooks',
        'initials': 'EB',
        'email': 'ethan.brooks@techuni.edu',
        'level': 'Undergraduate',
        'university': 'Tech Institute of Science',
        'orders_count': 5,
        'joined': 'Nov 19, 2025',
        'status': 'Active',
        'status_key': 'active',
    },
    {
        'id': 'STU-2026-0405',
        'name': 'Sofia Alvarez',
        'initials': 'SA',
        'email': 'sofia.alvarez@metrouni.edu',
        'level': "Master's",
        'university': 'Metro University',
        'orders_count': 2,
        'joined': 'Mar 08, 2026',
        'status': 'Active',
        'status_key': 'active',
    },
    {
        'id': 'STU-2026-0441',
        'name': 'Liam Carter',
        'initials': 'LC',
        'email': 'liam.carter@northuni.edu',
        'level': 'Undergraduate',
        'university': 'Northridge University',
        'orders_count': 1,
        'joined': 'Apr 15, 2026',
        'status': 'Inactive',
        'status_key': 'inactive',
    },
    {
        'id': 'STU-2026-0287',
        'name': 'Noah Kim',
        'initials': 'NK',
        'email': 'noah.kim@university.edu',
        'level': 'PhD',
        'university': 'Central Research University',
        'orders_count': 6,
        'joined': 'Sep 22, 2025',
        'status': 'Active',
        'status_key': 'active',
    },
]

ORDER_CUSTOMER_MAP = {
    'ORD-101': 'Alex Johnson',
    'ORD-102': 'Maya Lin',
    'ORD-103': 'Ethan Brooks',
    'ORD-104': 'Sofia Alvarez',
    'ORD-105': 'Liam Carter',
}


def enrich_orders():
    enriched = []
    for order in SAMPLE_ORDERS:
        item = dict(order)
        item['customer_name'] = ORDER_CUSTOMER_MAP.get(order['id'], 'Student Account')
        enriched.append(item)
    return enriched


def dashboard(request):
    payment_summary = compute_payment_summary()
    message_counts = compute_message_counts()
    orders = enrich_orders()

    stats = [
        {
            'label': 'Total Customers',
            'value': len(SAMPLE_CUSTOMERS),
            'hint': f"{sum(1 for c in SAMPLE_CUSTOMERS if c['status_key'] == 'active')} active accounts",
            'icon': 'bi-people',
            'tone': 'primary',
        },
        {
            'label': 'Total Orders',
            'value': len(orders),
            'hint': f"{sum(1 for o in orders if o['status_key'] == 'in-progress')} in progress",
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
        'recent_orders': orders[:5],
        'customers': SAMPLE_CUSTOMERS[:4],
        'payment_summary': payment_summary,
        'recent_messages': SAMPLE_MESSAGES[:3],
    }
    return render(request, 'adminpanel/dashboard.html', context)


def manage_customers(request):
    counts = {
        'all': len(SAMPLE_CUSTOMERS),
        'active': sum(1 for c in SAMPLE_CUSTOMERS if c['status_key'] == 'active'),
        'inactive': sum(1 for c in SAMPLE_CUSTOMERS if c['status_key'] == 'inactive'),
    }
    context = {
        'customers': SAMPLE_CUSTOMERS,
        'counts': counts,
    }
    return render(request, 'adminpanel/customers.html', context)


def manage_orders(request):
    orders = enrich_orders()
    counts = {
        'all': len(orders),
        'in_progress': sum(1 for o in orders if o['status_key'] == 'in-progress'),
        'pending': sum(1 for o in orders if o['status_key'] == 'pending'),
        'revision': sum(1 for o in orders if o['status_key'] == 'revision'),
        'completed': sum(1 for o in orders if o['status_key'] == 'completed'),
    }
    context = {
        'orders': orders,
        'counts': counts,
    }
    return render(request, 'adminpanel/orders.html', context)


def manage_payments(request):
    context = {
        'payments': SAMPLE_PAYMENTS,
        'summary': compute_payment_summary(),
    }
    return render(request, 'adminpanel/payments.html', context)


def manage_messages(request):
    context = {
        'messages': SAMPLE_MESSAGES,
        'counts': compute_message_counts(),
    }
    return render(request, 'adminpanel/messages.html', context)
