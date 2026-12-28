from django.http import Http404
from django.shortcuts import render


ORDERS = []

PROGRESS_STEPS = [
    {'step': 1, 'label': 'Order Placed'},
    {'step': 2, 'label': 'Expert Assigned'},
    {'step': 3, 'label': 'In Progress'},
    {'step': 4, 'label': 'Review'},
    {'step': 5, 'label': 'Completed'},
]


def order_list(request):
    status_counts = {
        'all': len(ORDERS),
        'in_progress': sum(1 for o in ORDERS if o['status_key'] == 'in-progress'),
        'pending': sum(1 for o in ORDERS if o['status_key'] == 'pending'),
        'completed': sum(1 for o in ORDERS if o['status_key'] == 'completed'),
        'revision': sum(1 for o in ORDERS if o['status_key'] == 'revision'),
    }
    context = {
        'orders': ORDERS,
        'status_counts': status_counts,
    }
    return render(request, 'orders/order_list.html', context)


def order_detail(request, order_id):
    normalized = order_id.upper()
    order = next((o for o in ORDERS if o['id'].upper() == normalized), None)
    if order is None:
        raise Http404(f'Order "{order_id}" was not found.')
    context = {
        'order': order,
        'progress_steps': PROGRESS_STEPS,
    }
    return render(request, 'orders/order_detail.html', context)


def empty_orders(request):
    return render(request, 'orders/empty_orders.html')
