from django.shortcuts import render, get_object_or_404
from .models import ClassPage, ClassActivity, WeeklyTopper, ClassNotice

def class_list(request):
    classes = [
        {
            'num': 9,
            'type': 'sections',
            'sections': [
                {'name': 'A', 'pill': 'section', 'icon': 'bi-people-fill', 'label': 'Section A'},
                {'name': 'B', 'pill': 'section', 'icon': 'bi-people-fill', 'label': 'Section B'},
            ],
            'desc': 'Foundation year of secondary education.',
            'subjects': ['Mathematics', 'Science', 'English', 'Dzongkha'],
            'url': '/classes/class-9/'
        },
        {
            'num': 10,
            'type': 'sections',
            'sections': [
                {'name': 'A', 'pill': 'section', 'icon': 'bi-people-fill', 'label': 'Section A'},
                {'name': 'B', 'pill': 'section', 'icon': 'bi-people-fill', 'label': 'Section B'},
            ],
            'desc': 'Board examination year with comprehensive coverage.',
            'subjects': ['Mathematics', 'Science', 'English', 'Dzongkha'],
            'url': '/classes/class-10/'
        },
        {
            'num': 11,
            'type': 'streams',
            'sections': [
                {'name': 'Science',  'pill': 'science',  'icon': 'bi-flask',    'label': 'Science'},
                {'name': 'Arts',     'pill': 'arts',     'icon': 'bi-palette',  'label': 'Arts'},
                {'name': 'Commerce', 'pill': 'commerce', 'icon': 'bi-graph-up', 'label': 'Commerce'},
            ],
            'desc': 'Higher secondary with specialised streams.',
            'subjects': ['Physics', 'Chemistry', 'Economics', 'History'],
            'url': '/classes/class-11/'
        },
        {
            'num': 12,
            'type': 'streams',
            'sections': [
                {'name': 'Science',  'pill': 'science',  'icon': 'bi-flask',    'label': 'Science'},
                {'name': 'Arts',     'pill': 'arts',     'icon': 'bi-palette',  'label': 'Arts'},
                {'name': 'Commerce', 'pill': 'commerce', 'icon': 'bi-graph-up', 'label': 'Commerce'},
            ],
            'desc': 'Final year with board examinations.',
            'subjects': ['Physics', 'Chemistry', 'Economics', 'History'],
            'url': '/classes/class-12/'
        },
    ]
    return render(request, 'classes/class_list.html', {'classes': classes})


def class_detail(request, class_num, sections, type):
    stream_subjects = {
        'Science':  ['Physics', 'Chemistry', 'Biology', 'Mathematics', 'English', 'Dzongkha'],
        'Arts':     ['History', 'Geography', 'Economics', 'English', 'Dzongkha', 'Political Science'],
        'Commerce': ['Accountancy', 'Business Studies', 'Economics', 'English', 'Dzongkha', 'Mathematics'],
    }
    section_subjects = ['Mathematics', 'Science', 'English', 'Dzongkha', 'History', 'Geography', 'ICT']

    section_data = []
    for s in sections:
        class_page = ClassPage.objects.filter(
            class_number=class_num, section=s
        ).first()

        toppers = []
        notices = []
        activities = []

        if class_page:
            toppers    = WeeklyTopper.objects.filter(class_page=class_page)[:3]
            notices    = ClassNotice.objects.filter(class_page=class_page)[:5]
            activities = ClassActivity.objects.filter(class_page=class_page)[:3]

        section_data.append({
            'name':       s,
            'subjects':   stream_subjects.get(s, section_subjects),
            'label':      f'Class {class_num} – {s}' if type == 'streams' else f'Class {class_num}{s}',
            'class_page': class_page,
            'toppers':    toppers,
            'notices':    notices,
            'activities': activities,
        })

    context = {
        'class_num':    class_num,
        'type':         type,
        'sections':     section_data,
        'is_board_year': class_num in [10, 12],
    }
    return render(request, 'classes/class_detail.html', context)