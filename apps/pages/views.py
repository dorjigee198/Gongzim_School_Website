import os
from django.shortcuts import render
from django.conf import settings
from .models import ContactMessage, SiteSettings
from apps.news.models import NewsPost
from apps.clubs.models import Club
from apps.staff.models import StaffProfile
from apps.classes.models import ClassPage


def _get_school_photos():
    """Return a list of static URLs for photos in static/images/school/."""
    photo_dir = os.path.join(settings.STATICFILES_DIRS[0], 'images', 'school')
    if not os.path.isdir(photo_dir):
        return []
    exts = {'.jpg', '.jpeg', '.png', '.webp'}
    return [
        f'/static/images/school/{f}'
        for f in sorted(os.listdir(photo_dir))
        if os.path.splitext(f.lower())[1] in exts
    ]


def home(request):
    classes = [
        {'num': 9, 'label': 'Class 9', 'url': '/classes/class-9/'},
        {'num': 10, 'label': 'Class 10', 'url': '/classes/class-10/'},
        {'num': 11, 'label': 'Class 11', 'url': '/classes/class-11/'},
        {'num': 12, 'label': 'Class 12', 'url': '/classes/class-12/'},
    ]

    featured_news = NewsPost.objects.filter(is_featured=True).first()
    latest_news = NewsPost.objects.all()[:3]
    active_clubs = Club.objects.filter(is_active=True)[:6]

    stats = [
        {'value': ClassPage.objects.count() or 4, 'label': 'Class pages'},
        {'value': StaffProfile.objects.filter(role=StaffProfile.Role.TEACHER).count() or 50, 'label': 'Teachers'},
        {'value': NewsPost.objects.count() or 5, 'label': 'News posts'},
        {'value': Club.objects.filter(is_active=True).count() or 10, 'label': 'Clubs'},
    ]

    context = {
        'hero_title': 'Nurturing Excellence & National Identity',
        'hero_subtitle': 'Gongzin Ugyen Dorji Central School — shaping the future of Bhutan through quality education, values and leadership.',
        'hero_cta_text': 'Discover More',
        'hero_cta_url': '/about/',
        'classes': classes,
        'stats': stats,
        'featured_news': featured_news,
        'latest_news': latest_news,
        'active_clubs': active_clubs,
        'school_photos': _get_school_photos(),
        'about_photos': _get_school_photos()[:3],
    }
    return render(request, 'pages/home.html', context)


def about(request):
    settings = SiteSettings.get()
    principal = StaffProfile.objects.filter(role=StaffProfile.Role.PRINCIPAL).first()
    vp = StaffProfile.objects.filter(role=StaffProfile.Role.VP).first()
    teacher_count = StaffProfile.objects.filter(role=StaffProfile.Role.TEACHER, is_active=True).count()
    club_count = Club.objects.filter(is_active=True).count()
    recent_articles = NewsPost.objects.filter(category=NewsPost.Category.ANNOUNCEMENT)[:3]

    context = {
        'vision':             settings.vision,
        'mission':            settings.mission,
        'motto':              settings.motto,
        'history_paragraphs': settings.get_history_paragraphs(),
        'principal':          principal,
        'vp':                 vp,
        'values':             settings.get_core_values(),
        'stats': [
            {'value': 4,                        'label': 'Classes (9–12)'},
            {'value': teacher_count or 50,      'label': 'Teaching Staff'},
            {'value': settings.student_count,   'label': 'Students'},
            {'value': club_count or 10,         'label': 'Active Clubs'},
        ],
        'recent_articles': recent_articles,
    }
    return render(request, 'pages/about.html', context)


def contact(request):
    settings = SiteSettings.get()
    success_message = None
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        subject = request.POST.get('subject', '').strip()
        message = request.POST.get('message', '').strip()

        if name and email and subject and message:
            ContactMessage.objects.create(
                name=name, email=email, phone=phone, subject=subject, message=message,
            )
            success_message = 'Thank you! Your message has been submitted successfully. We will get back to you soon.'
        else:
            success_message = 'Please fill in all required fields before sending your message.'

    contact_info = [
        {'label': 'Address',      'value': settings.address,      'icon': 'bi-geo-alt-fill'},
        {'label': 'Phone',        'value': settings.phone,        'icon': 'bi-telephone-fill'},
        {'label': 'Email',        'value': settings.email,        'icon': 'bi-envelope-fill'},
        {'label': 'Office Hours', 'value': settings.office_hours, 'icon': 'bi-clock-fill'},
    ]

    social_links = []
    if settings.facebook_url:
        social_links.append({'name': 'Facebook', 'icon': 'bi-facebook', 'url': settings.facebook_url})
    if settings.youtube_url:
        social_links.append({'name': 'YouTube', 'icon': 'bi-youtube', 'url': settings.youtube_url})

    context = {
        'success_message': success_message,
        'contact_info':    contact_info,
        'social_links':    social_links,
    }
    return render(request, 'pages/contact.html', context)