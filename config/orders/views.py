from django.http import Http404
from django.shortcuts import render


SAMPLE_ORDERS = [
    {
        'id': 'ORD-101',
        'title': 'Machine Learning Literature Review',
        'subject': 'Computer Science',
        'academic_level': 'Undergraduate',
        'deadline': 'Jan 05, 2027',
        'placed_on': 'Dec 18, 2026',
        'pages': 10,
        'words': 2500,
        'citation': 'IEEE',
        'estimate': '$120.00',
        'status': 'In Progress',
        'status_key': 'in-progress',
        'progress_step': 3,
        'expert_name': 'Dr. Priya Nair',
        'expert_role': 'Computer Science Specialist',
        'instructions': (
            'Prepare a structured literature review covering supervised and self-supervised learning '
            'approaches published between 2021 and 2026. Include at least 12 peer-reviewed sources, '
            'compare evaluation metrics, and highlight open research gaps.'
        ),
        'deliverables': [
            'Critical comparison table of recent model architectures',
            'Consistent IEEE in-text citations and reference list',
            'Concise executive summary and future research directions',
        ],
        'files': [
            {'name': 'Assignment_Rubric.pdf', 'size': '420 KB', 'type': 'pdf'},
            {'name': 'Reading_List_2026.docx', 'size': '185 KB', 'type': 'word'},
        ],
    },
    {
        'id': 'ORD-102',
        'title': 'Macroeconomic Policy Impact Essay',
        'subject': 'Economics',
        'academic_level': 'Undergraduate',
        'deadline': 'Jan 08, 2027',
        'placed_on': 'Dec 20, 2026',
        'pages': 6,
        'words': 1500,
        'citation': 'APA 7th',
        'estimate': '$78.00',
        'status': 'Pending Review',
        'status_key': 'pending',
        'progress_step': 4,
        'expert_name': 'Marcus Reid',
        'expert_role': 'Economics & Finance Tutor',
        'instructions': (
            'Analyze how central bank interest rate adjustments influence inflation and consumer '
            'spending across developing economies. Support claims with real-world case examples '
            'and clear charts or tables.'
        ),
        'deliverables': [
            'Structured argument with introduction, analysis, and conclusion',
            'APA 7th edition formatting and reference section',
            'Policy recommendations backed by macroeconomic indicators',
        ],
        'files': [
            {'name': 'Essay_Prompt.pdf', 'size': '310 KB', 'type': 'pdf'},
            {'name': 'Economic_Data_Notes.xlsx', 'size': '95 KB', 'type': 'excel'},
        ],
    },
    {
        'id': 'ORD-103',
        'title': 'Database Normalization Case Study',
        'subject': 'Information Systems',
        'academic_level': 'Undergraduate',
        'deadline': 'Dec 28, 2026',
        'placed_on': 'Dec 10, 2026',
        'pages': 8,
        'words': 2000,
        'citation': 'Harvard',
        'estimate': '$96.00',
        'status': 'Completed',
        'status_key': 'completed',
        'progress_step': 5,
        'expert_name': 'Hannah Brooks',
        'expert_role': 'Database Systems Mentor',
        'instructions': (
            'Normalize the provided retail order dataset from unnormalized form (UNF) through '
            'First, Second, and Third Normal Forms (1NF–3NF). Provide ER diagrams and explain '
            'how anomalies are eliminated at each step.'
        ),
        'deliverables': [
            'Step-by-step normalization tables from UNF to 3NF',
            'Clean relational schema with primary and foreign keys',
            'Final completed report ready for submission',
        ],
        'files': [
            {'name': 'Retail_Dataset.csv', 'size': '62 KB', 'type': 'sheet'},
            {'name': 'Schema_Requirements.pdf', 'size': '280 KB', 'type': 'pdf'},
        ],
    },
    {
        'id': 'ORD-104',
        'title': 'Renewable Energy Grid Analysis',
        'subject': 'Environmental Engineering',
        'academic_level': "Master's",
        'deadline': 'Jan 12, 2027',
        'placed_on': 'Dec 14, 2026',
        'pages': 12,
        'words': 3000,
        'citation': 'APA 7th',
        'estimate': '$155.00',
        'status': 'Revision',
        'status_key': 'revision',
        'progress_step': 4,
        'expert_name': 'Dr. Daniel Ortiz',
        'expert_role': 'Energy Systems Researcher',
        'instructions': (
            'Evaluate grid storage challenges for high-penetration solar and wind networks. '
            'Include a regional comparison and updated sensitivity assumptions requested in the '
            'latest revision note.'
        ),
        'deliverables': [
            'Updated battery storage cost-benefit comparison',
            'Revised section 4.2 addressing instructor feedback',
            'High-resolution summary figures in appendix',
        ],
        'files': [
            {'name': 'Grid_Feedback_Notes.docx', 'size': '140 KB', 'type': 'word'},
            {'name': 'Regional_Output_Data.xlsx', 'size': '215 KB', 'type': 'excel'},
        ],
    },
    {
        'id': 'ORD-105',
        'title': 'UX Research Usability Testing Report',
        'subject': 'Human-Computer Interaction',
        'academic_level': 'Undergraduate',
        'deadline': 'Jan 18, 2027',
        'placed_on': 'Dec 21, 2026',
        'pages': 7,
        'words': 1750,
        'citation': 'MLA 9th',
        'estimate': '$88.00',
        'status': 'In Progress',
        'status_key': 'in-progress',
        'progress_step': 2,
        'expert_name': 'Sofia Patel',
        'expert_role': 'UX & HCI Specialist',
        'instructions': (
            'Summarize findings from five moderated usability testing sessions for a student '
            'mobile scheduling app. Categorize severity levels and propose prioritized design fixes.'
        ),
        'deliverables': [
            'Participant task completion matrix',
            'Heuristic severity scoring breakdown',
            'Actionable wireframe improvement checklist',
        ],
        'files': [
            {'name': 'Usability_Script.pdf', 'size': '260 KB', 'type': 'pdf'},
        ],
    },
]

PROGRESS_STEPS = [
    {'step': 1, 'label': 'Order Placed'},
    {'step': 2, 'label': 'Expert Assigned'},
    {'step': 3, 'label': 'In Progress'},
    {'step': 4, 'label': 'Review'},
    {'step': 5, 'label': 'Completed'},
]


def order_list(request):
    status_counts = {
        'all': len(SAMPLE_ORDERS),
        'in_progress': sum(1 for o in SAMPLE_ORDERS if o['status_key'] == 'in-progress'),
        'pending': sum(1 for o in SAMPLE_ORDERS if o['status_key'] == 'pending'),
        'completed': sum(1 for o in SAMPLE_ORDERS if o['status_key'] == 'completed'),
        'revision': sum(1 for o in SAMPLE_ORDERS if o['status_key'] == 'revision'),
    }
    context = {
        'orders': SAMPLE_ORDERS,
        'status_counts': status_counts,
    }
    return render(request, 'orders/order_list.html', context)


def order_detail(request, order_id):
    normalized = order_id.upper()
    order = next((o for o in SAMPLE_ORDERS if o['id'].upper() == normalized), None)
    if order is None:
        raise Http404(f'Order "{order_id}" was not found.')
    context = {
        'order': order,
        'progress_steps': PROGRESS_STEPS,
    }
    return render(request, 'orders/order_detail.html', context)


def empty_orders(request):
    return render(request, 'orders/empty_orders.html')
