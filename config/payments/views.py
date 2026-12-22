from django.http import Http404
from django.shortcuts import render

from adminpanel.decorators import staff_required


SAMPLE_PAYMENTS = [
    {
        'id': 'PAY-301',
        'order_id': 'ORD-101',
        'customer_name': 'Alex Johnson',
        'customer_email': 'alex.johnson@university.edu',
        'customer_id': 'STU-2026-0418',
        'amount': '$120.00',
        'amount_value': 120.00,
        'method': 'Credit Card',
        'method_detail': 'Visa ending in 4242',
        'status': 'Paid',
        'status_key': 'paid',
        'transaction_date': 'Dec 18, 2026 · 10:24 AM',
        'date_short': 'Dec 18, 2026',
        'reference': 'TXN-DEMO-98412',
        'notes': 'Full payment received (static Week 1 preview record).',
    },
    {
        'id': 'PAY-302',
        'order_id': 'ORD-102',
        'customer_name': 'Maya Lin',
        'customer_email': 'maya.lin@statecollege.edu',
        'customer_id': 'STU-2026-0392',
        'amount': '$78.00',
        'amount_value': 78.00,
        'method': 'UPI',
        'method_detail': 'maya.lin@okbank (preview)',
        'status': 'Pending',
        'status_key': 'pending',
        'transaction_date': 'Dec 20, 2026 · 03:15 PM',
        'date_short': 'Dec 20, 2026',
        'reference': 'TXN-DEMO-98455',
        'notes': 'Awaiting confirmation (no live gateway connected).',
    },
    {
        'id': 'PAY-303',
        'order_id': 'ORD-103',
        'customer_name': 'Ethan Brooks',
        'customer_email': 'ethan.brooks@techuni.edu',
        'customer_id': 'STU-2026-0311',
        'amount': '$96.00',
        'amount_value': 96.00,
        'method': 'Debit Card',
        'method_detail': 'Mastercard ending in 1889',
        'status': 'Paid',
        'status_key': 'paid',
        'transaction_date': 'Dec 10, 2026 · 11:42 AM',
        'date_short': 'Dec 10, 2026',
        'reference': 'TXN-DEMO-98109',
        'notes': 'Transaction cleared and linked to completed order.',
    },
    {
        'id': 'PAY-304',
        'order_id': 'ORD-104',
        'customer_name': 'Sofia Alvarez',
        'customer_email': 'sofia.alvarez@metrouni.edu',
        'customer_id': 'STU-2026-0405',
        'amount': '$155.00',
        'amount_value': 155.00,
        'method': 'Bank Transfer',
        'method_detail': 'Wire Ref #BT-4410',
        'status': 'Paid',
        'status_key': 'paid',
        'transaction_date': 'Dec 14, 2026 · 09:05 AM',
        'date_short': 'Dec 14, 2026',
        'reference': 'TXN-DEMO-98264',
        'notes': 'Manual bank transfer verified in preview dataset.',
    },
    {
        'id': 'PAY-305',
        'order_id': 'ORD-105',
        'customer_name': 'Liam Carter',
        'customer_email': 'liam.carter@northuni.edu',
        'customer_id': 'STU-2026-0441',
        'amount': '$88.00',
        'amount_value': 88.00,
        'method': 'Credit Card',
        'method_detail': 'Visa ending in 8701',
        'status': 'Failed',
        'status_key': 'failed',
        'transaction_date': 'Dec 21, 2026 · 06:50 PM',
        'date_short': 'Dec 21, 2026',
        'reference': 'TXN-DEMO-98502',
        'notes': 'Simulated declined payment for Week 1 UI status testing.',
    },
    {
        'id': 'PAY-306',
        'order_id': 'ORD-103',
        'customer_name': 'Noah Kim',
        'customer_email': 'noah.kim@university.edu',
        'customer_id': 'STU-2026-0287',
        'amount': '$45.00',
        'amount_value': 45.00,
        'method': 'Debit Card',
        'method_detail': 'Visa ending in 3094',
        'status': 'Refunded',
        'status_key': 'refunded',
        'transaction_date': 'Dec 08, 2026 · 02:18 PM',
        'date_short': 'Dec 08, 2026',
        'reference': 'TXN-DEMO-97988',
        'notes': 'Duplicate deposit refunded in sample preview data.',
    },
]


def compute_payment_summary():
    paid_total = sum(p['amount_value'] for p in SAMPLE_PAYMENTS if p['status_key'] == 'paid')
    pending_total = sum(p['amount_value'] for p in SAMPLE_PAYMENTS if p['status_key'] == 'pending')
    failed_total = sum(p['amount_value'] for p in SAMPLE_PAYMENTS if p['status_key'] == 'failed')
    refunded_total = sum(p['amount_value'] for p in SAMPLE_PAYMENTS if p['status_key'] == 'refunded')
    total_count = len(SAMPLE_PAYMENTS) or 1

    counts = {
        'all': len(SAMPLE_PAYMENTS),
        'paid': sum(1 for p in SAMPLE_PAYMENTS if p['status_key'] == 'paid'),
        'pending': sum(1 for p in SAMPLE_PAYMENTS if p['status_key'] == 'pending'),
        'failed': sum(1 for p in SAMPLE_PAYMENTS if p['status_key'] == 'failed'),
        'refunded': sum(1 for p in SAMPLE_PAYMENTS if p['status_key'] == 'refunded'),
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
        'payments': SAMPLE_PAYMENTS,
        'summary': compute_payment_summary(),
    }
    return render(request, 'payments/payment_list.html', context)


@staff_required
def payment_detail(request, payment_id):
    normalized = payment_id.upper()
    payment = next((p for p in SAMPLE_PAYMENTS if p['id'].upper() == normalized), None)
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
        selected_payment = next((p for p in SAMPLE_PAYMENTS if p['id'].upper() == selected_id), None)
    else:
        selected_payment = SAMPLE_PAYMENTS[0]

    context = {
        'payments': SAMPLE_PAYMENTS,
        'summary': compute_payment_summary(),
        'selected_payment': selected_payment,
        'searched_id': selected_id,
    }
    return render(request, 'payments/payment_status.html', context)
