from django.http import Http404
from django.shortcuts import render

from adminpanel.decorators import staff_required


SAMPLE_MESSAGES = [
    {
        'id': 'MSG-401',
        'name': 'Alex Johnson',
        'email': 'alex.johnson@university.edu',
        'subject': 'Question about deadline extension for ORD-101',
        'message': (
            'Hello team, I wanted to check if it is possible to receive a draft outline '
            'two days before the final deadline for my Machine Learning Literature Review '
            '(ORD-101). Thank you for your help!'
        ),
        'submitted_date': 'Dec 21, 2026 · 09:14 AM',
        'date_short': 'Dec 21, 2026',
        'status': 'New',
        'status_key': 'new',
    },
    {
        'id': 'MSG-402',
        'name': 'Maya Lin',
        'email': 'maya.lin@statecollege.edu',
        'subject': 'Citation style clarification (APA 7th)',
        'message': (
            'Hi support, my professor confirmed we should use APA 7th edition including '
            'DOI links where available. Please pass this note along for my Economics essay.'
        ),
        'submitted_date': 'Dec 20, 2026 · 04:40 PM',
        'date_short': 'Dec 20, 2026',
        'status': 'Replied',
        'status_key': 'replied',
    },
    {
        'id': 'MSG-403',
        'name': 'David Okafor',
        'email': 'david.okafor@campusmail.edu',
        'subject': 'Inquiry about postgraduate thesis assistance',
        'message': (
            'Good afternoon, I am starting my final-semester Master’s dissertation in Data '
            'Analytics. Could you share information on turnaround times and supported tools '
            'like Python and SPSS?'
        ),
        'submitted_date': 'Dec 19, 2026 · 01:05 PM',
        'date_short': 'Dec 19, 2026',
        'status': 'New',
        'status_key': 'new',
    },
    {
        'id': 'MSG-404',
        'name': 'Sofia Alvarez',
        'email': 'sofia.alvarez@metrouni.edu',
        'subject': 'Uploaded revised dataset notes for ORD-104',
        'message': (
            'I reviewed the preliminary charts and sent over updated regional assumptions '
            'from our lab seminar. Let me know once the revision note is received.'
        ),
        'submitted_date': 'Dec 17, 2026 · 11:28 AM',
        'date_short': 'Dec 17, 2026',
        'status': 'Replied',
        'status_key': 'replied',
    },
    {
        'id': 'MSG-405',
        'name': 'Ethan Brooks',
        'email': 'ethan.brooks@techuni.edu',
        'subject': 'Thank you for completing ORD-103 on time',
        'message': (
            'Just wanted to let the team know that the Database Normalization case study '
            'was very well structured and easy to follow. Everything is clear!'
        ),
        'submitted_date': 'Dec 15, 2026 · 05:52 PM',
        'date_short': 'Dec 15, 2026',
        'status': 'Closed',
        'status_key': 'closed',
    },
]


def compute_message_counts():
    return {
        'all': len(SAMPLE_MESSAGES),
        'new': sum(1 for m in SAMPLE_MESSAGES if m['status_key'] == 'new'),
        'replied': sum(1 for m in SAMPLE_MESSAGES if m['status_key'] == 'replied'),
        'closed': sum(1 for m in SAMPLE_MESSAGES if m['status_key'] == 'closed'),
    }


def contact_us(request):
    preview_notice = None
    if request.method == 'POST':
        preview_notice = (
            'Thank you! Contact form submission is a Week 1 UI preview — no message '
            'was stored in the database or emailed.'
        )
    return render(request, 'contact/contact_us.html', {'preview_notice': preview_notice})


@staff_required
def message_list(request):
    context = {
        'messages': SAMPLE_MESSAGES,
        'counts': compute_message_counts(),
    }
    return render(request, 'contact/message_list.html', context)


@staff_required
def message_detail(request, message_id):
    normalized = message_id.upper()
    msg = next((m for m in SAMPLE_MESSAGES if m['id'].upper() == normalized), None)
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
