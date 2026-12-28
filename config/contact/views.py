from django.http import Http404
from django.shortcuts import render

from adminpanel.decorators import staff_required


MESSAGES = []


def compute_message_counts():
    return {
        'all': len(MESSAGES),
        'new': sum(1 for m in MESSAGES if m['status_key'] == 'new'),
        'replied': sum(1 for m in MESSAGES if m['status_key'] == 'replied'),
        'closed': sum(1 for m in MESSAGES if m['status_key'] == 'closed'),
    }


def contact_us(request):
    preview_notice = None
    if request.method == 'POST':
        preview_notice = (
            'Thank you! Contact form submission is not yet connected to a database '
            'or email backend.'
        )
    return render(request, 'contact/contact_us.html', {'preview_notice': preview_notice})


@staff_required
def message_list(request):
    context = {
        'messages': MESSAGES,
        'counts': compute_message_counts(),
    }
    return render(request, 'contact/message_list.html', context)


@staff_required
def message_detail(request, message_id):
    normalized = message_id.upper()
    msg = next((m for m in MESSAGES if m['id'].upper() == normalized), None)
    if msg is None:
        raise Http404(f'Contact message "{message_id}" was not found.')

    preview_notice = None
    if request.method == 'POST':
        preview_notice = 'Reply sending will be enabled in a future milestone. No email or database change was made.'

    context = {
        'msg': msg,
        'preview_notice': preview_notice,
    }
    return render(request, 'contact/message_detail.html', context)
