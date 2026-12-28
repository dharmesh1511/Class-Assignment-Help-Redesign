from django.http import Http404
from django.shortcuts import render

from adminpanel.decorators import staff_required


PAYMENTS = []


def compute_payment_summary():
    paid_total = sum(p['amount_value'] for p in PAYMENTS if p['status_key'] == 'paid')
    pending_total = sum(p['amount_value'] for p in PAYMENTS if p['status_key'] == 'pending')
    failed_total = sum(p['amount_value'] for p in PAYMENTS if p['status_key'] == 'failed')
    refunded_total = sum(p['amount_value'] for p in PAYMENTS if p['status_key'] == 'refunded')
    total_count = len(PAYMENTS) or 1

    counts = {
        'all': len(PAYMENTS),
        'paid': sum(1 for p in PAYMENTS if p['status_key'] == 'paid'),
        'pending': sum(1 for p in PAYMENTS if p['status_key'] == 'pending'),
        'failed': sum(1 for p in PAYMENTS if p['status_key'] == 'failed'),
        'refunded': sum(1 for p in PAYMENTS if p['status_key'] == 'refunded'),
    }

    return {
        'counts': counts,
        'paid_total': f'${paid_total:,.2f}',
        'pending_total': f'${pending_total:,.2f}',
        'failed_total': f'${failed_total:,.2f}',
        'refunded_total': f'${refunded_total:,.2f}',
        'paid_pct': round((counts['paid'] / total_count) * 100),
        'pending_pct': round((counts['pending'] / total_count) * 100),
        'failed_pct': round((counts['failed'] / total_count) * 100),
        'refunded_pct': round((counts['refunded'] / total_count) * 100),
    }


@staff_required
def payment_list(request):
    context = {
        'payments': PAYMENTS,
        'summary': compute_payment_summary(),
    }
    return render(request, 'payments/payment_list.html', context)


@staff_required
def payment_detail(request, payment_id):
    normalized = payment_id.upper()
    payment = next((p for p in PAYMENTS if p['id'].upper() == normalized), None)
    if payment is None:
        raise Http404(f'Payment "{payment_id}" was not found.')
    context = {
        'payment': payment,
    }
    return render(request, 'payments/payment_detail.html', context)


@staff_required
def payment_status(request):
    selected_id = request.GET.get('payment_id', '').strip().upper()
    selected_payment = None
    if selected_id:
        selected_payment = next((p for p in PAYMENTS if p['id'].upper() == selected_id), None)

    context = {
        'payments': PAYMENTS,
        'summary': compute_payment_summary(),
        'selected_payment': selected_payment,
        'searched_id': selected_id,
    }
    return render(request, 'payments/payment_status.html', context)
