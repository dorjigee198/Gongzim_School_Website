from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import ClassPage, ClassActivity, WeeklyTopper, ClassNotice

def class_list(request):
    # Group classes by class number
    class_data = {}
    class_pages = ClassPage.objects.all().select_related('teacher')

    for page in class_pages:
        class_num = page.class_number
        if class_num not in class_data:
            class_data[class_num] = {
                'num': class_num,
                'type': 'streams' if class_num >= 11 else 'sections',
                'sections': [],
                'desc': get_class_description(class_num),
                'subjects': get_class_subjects(class_num, 'streams' if class_num >= 11 else 'sections'),
                'url': f'/classes/class-{class_num}/'
            }
        class_data[class_num]['sections'].append({
            'name': page.section,
            'pill': get_section_pill(page.section),
            'icon': get_section_icon(page.section),
            'label': get_section_label(page.section, class_num)
        })

    # If no data exists, provide default structure
    if not class_data:
        class_data = get_default_class_data()

    classes = list(class_data.values())
    classes.sort(key=lambda x: x['num'])

    return render(request, 'classes/class_list.html', {'classes': classes})


def get_class_description(class_num):
    descriptions = {
        9: 'Foundation year of secondary education.',
        10: 'Board examination year with comprehensive coverage.',
        11: 'Higher secondary with specialised streams.',
        12: 'Final year with board examinations.'
    }
    return descriptions.get(class_num, 'Secondary education class.')


def get_class_subjects(class_num, type):
    stream_subjects = {
        'Science': ['Physics', 'Chemistry', 'Biology', 'Mathematics', 'English', 'Dzongkha'],
        'Arts': ['History', 'Geography', 'Economics', 'English', 'Dzongkha', 'Political Science'],
        'Commerce': ['Accountancy', 'Business Studies', 'Economics', 'English', 'Dzongkha', 'Mathematics'],
    }
    section_subjects = ['Mathematics', 'Science', 'English', 'Dzongkha', 'History', 'Geography', 'ICT']

    if type == 'streams':
        return ['Physics', 'Chemistry', 'Economics', 'History']  # Sample subjects
    return section_subjects


def get_section_pill(section):
    pills = {
        'A': 'section', 'B': 'section',
        'Science': 'science', 'Arts': 'arts', 'Commerce': 'commerce'
    }
    return pills.get(section, 'section')


def get_section_icon(section):
    icons = {
        'A': 'bi-people-fill', 'B': 'bi-people-fill',
        'Science': 'bi-flask', 'Arts': 'bi-palette', 'Commerce': 'bi-graph-up'
    }
    return icons.get(section, 'bi-people-fill')


def get_section_label(section, class_num):
    if section in ['A', 'B']:
        return f'Section {section}'
    return section


def get_default_class_data():
    return {
        9: {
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
        10: {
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
        11: {
            'num': 11,
            'type': 'streams',
            'sections': [
                {'name': 'Science', 'pill': 'science', 'icon': 'bi-flask', 'label': 'Science'},
                {'name': 'Arts', 'pill': 'arts', 'icon': 'bi-palette', 'label': 'Arts'},
                {'name': 'Commerce', 'pill': 'commerce', 'icon': 'bi-graph-up', 'label': 'Commerce'},
            ],
            'desc': 'Higher secondary with specialised streams.',
            'subjects': ['Physics', 'Chemistry', 'Economics', 'History'],
            'url': '/classes/class-11/'
        },
        12: {
            'num': 12,
            'type': 'streams',
            'sections': [
                {'name': 'Science', 'pill': 'science', 'icon': 'bi-flask', 'label': 'Science'},
                {'name': 'Arts', 'pill': 'arts', 'icon': 'bi-palette', 'label': 'Arts'},
                {'name': 'Commerce', 'pill': 'commerce', 'icon': 'bi-graph-up', 'label': 'Commerce'},
            ],
            'desc': 'Final year with board examinations.',
            'subjects': ['Physics', 'Chemistry', 'Economics', 'History'],
            'url': '/classes/class-12/'
        }
    }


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


# ── Class Teacher Management ──────────────────────────────────────────────────

def _get_teacher_class_page(user, class_page_id):
    """Return the class page only if it belongs to this teacher."""
    return get_object_or_404(ClassPage, pk=class_page_id, teacher=user)


@login_required
def manage_class(request, class_page_id):
    if request.user.role != 'class_teacher':
        return redirect('/accounts/dashboard/')
    class_page = _get_teacher_class_page(request.user, class_page_id)
    context = {
        'class_page': class_page,
        'notices':    class_page.notices.all(),
        'toppers':    class_page.toppers.all(),
        'activities': class_page.activities.all(),
    }
    return render(request, 'classes/manage.html', context)


@login_required
def notice_add(request, class_page_id):
    if request.user.role != 'class_teacher':
        return redirect('/accounts/dashboard/')
    class_page = _get_teacher_class_page(request.user, class_page_id)
    if request.method == 'POST':
        title   = request.POST.get('title', '').strip()
        content = request.POST.get('content', '').strip()
        if title:
            ClassNotice.objects.create(class_page=class_page, title=title, content=content)
            messages.success(request, 'Notice posted successfully.')
        else:
            messages.error(request, 'Title is required.')
    return redirect('classes:manage_class', class_page_id=class_page_id)


@login_required
def notice_delete(request, class_page_id, notice_id):
    if request.user.role != 'class_teacher':
        return redirect('/accounts/dashboard/')
    class_page = _get_teacher_class_page(request.user, class_page_id)
    notice = get_object_or_404(ClassNotice, pk=notice_id, class_page=class_page)
    if request.method == 'POST':
        notice.delete()
        messages.success(request, 'Notice deleted.')
    return redirect('classes:manage_class', class_page_id=class_page_id)


@login_required
def topper_add(request, class_page_id):
    if request.user.role != 'class_teacher':
        return redirect('/accounts/dashboard/')
    class_page = _get_teacher_class_page(request.user, class_page_id)
    if request.method == 'POST':
        student_name = request.POST.get('student_name', '').strip()
        subject      = request.POST.get('subject', '').strip()
        score        = request.POST.get('score', '').strip()
        rank         = request.POST.get('rank', '1').strip()
        week         = request.POST.get('week', '').strip()
        if student_name and subject and score and week:
            WeeklyTopper.objects.create(
                class_page=class_page,
                student_name=student_name,
                subject=subject,
                score=score,
                rank=int(rank) if rank.isdigit() else 1,
                week=week,
            )
            messages.success(request, 'Topper added successfully.')
        else:
            messages.error(request, 'All fields are required.')
    return redirect('classes:manage_class', class_page_id=class_page_id)


@login_required
def topper_delete(request, class_page_id, topper_id):
    if request.user.role != 'class_teacher':
        return redirect('/accounts/dashboard/')
    class_page = _get_teacher_class_page(request.user, class_page_id)
    topper = get_object_or_404(WeeklyTopper, pk=topper_id, class_page=class_page)
    if request.method == 'POST':
        topper.delete()
        messages.success(request, 'Topper removed.')
    return redirect('classes:manage_class', class_page_id=class_page_id)


@login_required
def activity_add(request, class_page_id):
    if request.user.role != 'class_teacher':
        return redirect('/accounts/dashboard/')
    class_page = _get_teacher_class_page(request.user, class_page_id)
    if request.method == 'POST':
        title   = request.POST.get('title', '').strip()
        content = request.POST.get('content', '').strip()
        image   = request.FILES.get('image')
        if title and content:
            ClassActivity.objects.create(
                class_page=class_page, title=title, content=content,
                image=image if image else None,
            )
            messages.success(request, 'Activity posted successfully.')
        else:
            messages.error(request, 'Title and description are required.')
    return redirect('classes:manage_class', class_page_id=class_page_id)


@login_required
def activity_delete(request, class_page_id, activity_id):
    if request.user.role != 'class_teacher':
        return redirect('/accounts/dashboard/')
    class_page = _get_teacher_class_page(request.user, class_page_id)
    activity = get_object_or_404(ClassActivity, pk=activity_id, class_page=class_page)
    if request.method == 'POST':
        activity.delete()
        messages.success(request, 'Activity deleted.')
    return redirect('classes:manage_class', class_page_id=class_page_id)